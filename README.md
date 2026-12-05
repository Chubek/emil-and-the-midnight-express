# Emil and the Midnight Express

**C. Bidpaa** — an unofficial historical children's mystery manuscript, set in summer 1932. 80 seeded chapters in eight parts, with editor-only continuation plans. Target ~40,000 words; 8,361 words of opening prose (~20.9%), individual seeds 96–113 words each. All new prose is unfinished. Story bible and outline contain full spoilers.

## Build

Use a current TeX Live installation with LuaLaTeX, latexmk and the standard LaTeX extra/pictures/fonts packages; no bundled font files are needed. On Debian/Ubuntu the usual packages include `texlive-luatex texlive-latex-extra texlive-pictures texlive-fonts-recommended latexmk`.

```sh
make                    # builds build/emil-and-the-midnight-express.pdf
make check              # build + file structure check
texlua build.lua build  # equivalent
make watch              # continuous recompilation
make clean              # remove auxiliary files
make distclean          # remove build output
```

Run from the root directory. `editor` is the default class option in the master file. Change it to `reader` to hide editorial plans; add `monochrome` for black-and-white interior or `nocover` to omit the illustrated cover. The cover retains its colours even in monochrome interior mode. Page size 140 × 210 mm (2:3), not a commercial print-ready bleed specification.

## Typesetting toolkit

| Package (prefix `emil-`) | Purpose / commands |
|---|---|
| palette | Period-inspired ink, red, ochre, ivory; mono option |
| typography | Serif body, sans labels, quotation and emphasis helpers |
| layout | Compact two-sided book dimensions |
| ornaments | `\RailOrnament`, `\ClockVignette`, `\EndMark` |
| chapter | `\EmilChapter`, `\EmilPart` |
| headers | Running heads and folios |
| dropcaps | `\Opening{E}{mil}` |
| scenes | `\SceneBreak`, `\TimePlace{time}{place}` |
| correspondence | `Letter` environment, `\LetterSign` |
| telegram | `Telegram` environment, `\Stop` |
| evidence | `Evidence` environment, `\ClueText` |
| railway | `Timetable` environment (Place, Arr., Dep.), `\TrainTicket` |
| notebook | `DetectiveNotes` numbered list, `\NotebookLine` |
| illustrations | `\SpotIllustration[width]{file}{caption}`, `\ClockSpot` |
| dialogue | `\Speech`, `\Interrupted`, `\Quietly` |
| epigraphs | `\ChapterEpigraph{quote}{attribution}` |
| contents | Styled contents with dot leaders |
| frontmatter | Full-page cover, title page, rights notice |
| draft | `\ChapterPlan`, `\DraftNote` |
| names | Character-name, currency and German-word macros |

## Example

```latex
\EmilChapter{An Unexpected Message}
\Opening{E}{mil} turned the envelope over.
\begin{Telegram}{Berlin}
ARRIVING SATURDAY \Stop WAIT AT HOME
\end{Telegram}
\SceneBreak
\begin{DetectiveNotes}{Questions}
\item Who sent it?
\item What did they know?
\end{DetectiveNotes}
\ChapterPlan{Develop the consequences of the message.}
```

Read `AGENTS.md` before continuing; `CHAPTERS.md` tracks each opening and `STORY-BIBLE.md` records chronology and solution. The generated cover is a new image and not a reproduction of a Kästner edition. Rights clearance and historical fact-checking remain necessary before release.
