-- PDF only: converts each local SVG image to a PDF with rsvg-convert and puts
-- the PDF in the media bag under a name with no "../" in it.
--
-- Quarto (1.11.9) converts an SVG for the PDF itself, but it stores the PDF in
-- the media bag under the image's own relative path. A subfile's figure is at
-- ../images/<name>.svg, so the LaTeX file then asks for
-- <page>_files/mediabag/../images/<name>.pdf, and that path does not open when
-- the mediabag folder does not exist, which stopped every publish of the
-- Relations handout (Morrison-Lab/dsc#38). Converting here first leaves
-- Quarto's own conversion nothing to do, since the image is no longer an SVG.

local function is_local(src)
  return not src:match("^%a[%w+.-]*:")
end

-- "../images/relations-less-than.svg" -> "svg-to-pdf/images-relations-less-than.pdf"
local function media_name(stem)
  local name = stem:gsub("^[./]+", ""):gsub("%.%./", ""):gsub("/", "-")
  return "svg-to-pdf/" .. name .. ".pdf"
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
  local ok, pdf = pcall(pandoc.pipe, "rsvg-convert", { "-f", "pdf", "-a", img.src }, "")
  if not ok then
    error("svg-to-pdf.lua: rsvg-convert could not convert " .. img.src
      .. " (is librsvg2-bin installed?): " .. tostring(pdf))
  end
  local name = media_name(stem)
  pandoc.mediabag.insert(name, "application/pdf", pdf)
  img.src = name
  return img
end
