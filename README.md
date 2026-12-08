# Discrete Structures for Computing

Lecture notes on discrete structures for CSCI 201 at Western Washington University, as a [Quarto](https://quarto.org/) website:
<https://morrison-lab.github.io/dsc/>.

The chapters moved here, with their git history, from [`Morrison-Lab/mcs`](https://github.com/Morrison-Lab/mcs),
which keeps the course's core math notes.
Course logistics are in [`Morrison-Lab/csci201`](https://github.com/Morrison-Lab/csci201).

## Building

```bash
git submodule update --init --recursive
quarto render
```

Rendering needs R (with knitr and rmarkdown) and [Racket](https://racket-lang.org/) on `PATH`, for the `{racket}` chunks.

## License

The notes are under CC BY 4.0 and the code under the MIT License; see [`LICENSE.md`](LICENSE.md).
