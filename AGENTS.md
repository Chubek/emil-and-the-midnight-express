# AGENTS.md — Emil and the Midnight Express

**Author/byline:** C. Bidpaa. **Status:** independent, unofficial unfinished manuscript.
**Goal:** complete an English-language children's historical detective novel of about 40,000 words, in 80 short chapters, with the supplied period-inspired typesetting.

## 1. Before editing

1. Read this file, `OUTLINE.md`, `STORY-BIBLE.md` and `CHAPTERS.md` in full. They contain spoilers.
2. Read all chapter openings; they are manuscript prose, not disposable placeholders. Each has a distinct continuation plan.
3. Run `texlua build.lua check` and `make`. Preserve the 80 chapter labels and part ordering.
4. Check whether a requested change contradicts a later chapter or an established clue; update related chapters and ledgers in the same change.
5. Do not claim that a historical detail is confirmed unless verified. Maintain a source log in `RESEARCH.md` when researching.

## 2. Completion workflow

- Target 450–550 words per chapter (500 nominal). Existing seeds are 96–113 words each; expand them to a complete scene, not five paraphrases of the same incident.
- Keep existing passages when they work; integrate them and revise transitions as necessary. A seed sometimes starts at the decisive moment: it may need material inserted earlier as well as a continuation.
- Treat every `\ChapterPlan{...}` as a contract for that chapter, not prose for the reader. Resolve all its obligations in the chapter or document an explicit continuity-preserving reassignment in `OUTLINE.md`.
- Remove a plan only when its chapter is complete. Update the word count and status in `CHAPTERS.md`; use Seed, Drafted, Continuity checked, Copyedited, Final.
- Retain 8 parts of 10 chapters. Do not create a chapter 81. Use `\SceneBreak` for a true change of scene or viewpoint, not as ornamental padding.
- Prefer one coherent scene per chapter. End with a fresh question, consequence, decision, observation, or emotional beat; do not make every ending a cliffhanger.
- Write in British English, close third-person primarily through Emil. Permit occasional clearly marked scenes elsewhere, especially Tuesday's call desk and adult interviews. Do not give Emil knowledge of a scene he did not witness unless it is relayed to him.
- Dialogue must carry personality, not simply recite plot facts. Give each child a distinct voice and purpose. Gustav is energetic, the Professor careful but fallible, Pony independent, Tuesday meticulous, Emil conscientious.
- Keep a humane, original narrative voice. Use gentle irony and concrete physical observations; avoid forced nostalgia, repeated verbal formulas and imitation of passages from Kästner's books.
- Strengthen tension and action through meaningful choices and setbacks, not reckless child endangerment. Avoid excessive procedural exposition or adult lectures. Let children notice things the adults have missed; adults corroborate and act where safety or law requires.
- Human stakes matter: stolen savings, family reputation, working lives, trust and responsibility. Keep the financial mystery understandable to a reader aged 10–16. Do not turn it into a textbook.
- Avoid modern phones, CCTV, online searches, instant forensic databases or present-day slang. No unsupported assertions about German institutions, specific train routes or legal procedure.
- Handle the social and political realities of 1932 thoughtfully; do not depict the era as uniformly cheerful or present later historical knowledge as available to the children. Research background details before adding them.

## 3. Continuity and fair play

- The story is set in summer 1932, between the first original book and the 1935 sequel, not after the sequel. Do not import sequel-exclusive plot or characters without rights review.
- Read `STORY-BIBLE.md` for the true solution, timeline, inventory, and each clue's payoff. Do not silently substitute a different culprit or make Voss's disappearance a kidnapping.
- The 12−9=3 note counts membership accounts. Nine minutes is independently a watch offset. Keep the two concepts distinct; no hidden arithmetic cipher is required.
- The archive reference K/3 and replacement dispatch reference D/12 refer to the same original document bundle. A blue label is a routine classification, not proof of wrongdoing.
- Preserve the original-versus-copy distinction. Inspector Berger holds evidence originals once handed over; children work from copies or notes. Never magically return an original before its release is documented.
- Seidel is the principal wrongdoer in the fictional fraud; Brehm is a compromised witness, not innocent merely because he cooperates. Riedel is a misleading but non-villainous figure. Voss left voluntarily. The victims are not promised immediate restitution.
- The recovery and eventual clearing of Kern's name are the emotional resolution. Do not resolve the entire legal proceeding in one night or treat suspicion as conviction.
- Check every scene for day, time, place, who is present, transport, knowledge, evidence custody, money and permissions. If a scene crosses midnight, update the date convention.

## 4. Typography and repository conventions

- Root main file: `emil-and-the-midnight-express.ltx`. Class: `emil-and-the-midnight-express.cls`.
- Use UTF-8. LuaLaTeX is required. Do not add a dependency on a proprietary font or a network service.
- All reusable presentation code belongs in `support/emil-*.sty`. Keep content in `chapters/chNN.ltx`.
- Use the supplied chapter macro, labels and opening drop-cap macro. `\Opening{E}{mil}` produces Emil; preserve the first letter exactly.
- Use curly English quotation marks or `\Speech{...}` consistently within a scene; do not nest them accidentally. Escape TeX special characters (`&`, `%`, `#`, `$`, `_`) when they are literal.
- Use `Letter`, `Telegram`, `Evidence`, `DetectiveNotes` and `Timetable` for authentic in-world material only. They are non-floating boxes/tables; keep each short enough to fit a page. Do not put plot-critical facts only in a decorative picture.
- `\SpotIllustration[width]{file}{caption}` accepts a local image; obtain or create authorized original artwork. Do not introduce missing image references. The provided cover is original generated artwork, not a scan of an old edition.
- In class option `editor` (default), continuation plans are printed. In `reader`, plans disappear, but the manuscript remains unfinished until the prose is complete. `monochrome` changes the interior palette; `nocover` omits cover in the PDF.
- Preserve C. Bidpaa's byline in title, PDF metadata and cover. Do not present the book as written, approved or commissioned by Erich Kästner or his estate.

## 5. Acceptance checklist

For each batch of chapters: read the preceding and following chapters; verify clues, dialogue and time; check word count; compile the full book; review warnings and visually inspect changed pages. Do not treat successful TeX compilation as literary completion.

For final delivery: all 80 chapters written and copyedited; all plans resolved; correct table of contents and PDF links; no missing images or unresolved references; no clipped or overlapping text; review facing-page layout and paragraph breaks; confirm the cover is legible; update ledgers; record research and rights status. Test both editor and reader variants (and monochrome/nocover if altered). Do not publish or distribute commercially until appropriate rights clearance has been obtained.

## 6. Rights and editorial independence

The existing Emil character and original cast are derived from Erich Kästner's work. The new plot, passages and generated artwork are for an independent manuscript project. Copyright and character/translation rights vary by jurisdiction; seek permission where needed, particularly for EU publication. Do not copy protected text, artwork or later adaptation material. Verify permission before any release, and obtain a professional editorial and historical review.

## 7. Sources of Truth

Three books by Kastner have been provided as sources of truth:
1. Emil and the Detectives
2. Emil and the Three Sisters
3. The Flying Classroom

They are inside `sources-of-truth` directory. Your job is to absorb them into your overall workflow when writing this book.
