-- PDF only: converts each local SVG image to a PDF with rsvg-convert, writes the
-- PDF to .quarto/svg-to-pdf/ in the project, and points the image at that file.
--
-- Quarto (1.11.9) converts an SVG for the PDF itself, but it hands LaTeX a path
-- inside <page>_files/mediabag/, built from the image's own relative path. A
-- subfile's figure is at ../images/<name>.svg, so the LaTeX file asks for
-- <page>_files/mediabag/../images/<name>.pdf. In a full site render that
-- mediabag folder is not written to disk at all, so LaTeX cannot open the file,
-- which stopped every publish of the Relations handout (Morrison-Lab/dsc#38).
-- A file of our own outside the media bag avoids both problems, and Quarto's own
-- conversion then has nothing to do, since the image is no longer an SVG.

local function is_local(src)
  return not src:match("^%a[%w+.-]*:")
end

-- "../images/relations-less-than" -> "images-relations-less-than.pdf"
local function pdf_name(stem)
  local name = stem:gsub("^[./]+", ""):gsub("%.%./", ""):gsub("/", "-")
  return name .. ".pdf"
end

local function out_dir()
  local root = (quarto and quarto.project and quarto.project.directory)
    or pandoc.system.get_working_directory()
  local dir = pandoc.path.join({ root, ".quarto", "svg-to-pdf" })
  pandoc.system.make_directory(dir, true)
  return dir
end

function Image(img)
  local stem, ext = pandoc.path.split_extension(img.src)
  if ext:lower() ~= ".svg" or not is_local(img.src) then
    return nil
  end
  local file = io.open(img.src, "rb")
  if file == nil then
    -- Not a file on disk (a URL or a media bag entry): Quarto handles it.
    return nil
  end
  file:close()
  local target = pandoc.path.join({ out_dir(), pdf_name(stem) })
  local ok, err = pcall(pandoc.pipe, "rsvg-convert",
    { "-f", "pdf", "-a", "-o", target, img.src }, "")
  if not ok then
    error("svg-to-pdf.lua: rsvg-convert could not convert " .. img.src
      .. " (is librsvg2-bin installed?): " .. tostring(err))
  end
  -- Relative to the page, like the SVG's own path: Quarto prefixes an absolute
  -- path with "../" when it resolves resources for a page in a subfolder.
  img.src = pandoc.path.make_relative(target, pandoc.system.get_working_directory(), true)
  return img
end
