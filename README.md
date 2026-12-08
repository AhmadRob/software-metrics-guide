# Metrics.guide: a free study guide to software metrics

A plain-language guide for anyone who is meeting software metrics for the first time, revising the topic, or preparing for a comprehensive exam. It is one page per topic, with formulas, worked examples, interactive tools, common mistakes, practice problems with answers, a glossary and flashcards. There is also a printable book, **An Introduction to Software Metrics** (`An-Introduction-to-Software-Metrics.pdf`), and a 4-page cheat sheet (`Software-Metrics-Cheat-Sheet.pdf`).

Based on the course **SWE 539 Software Metrics** taught by **Dr. Mohammad Alshayeb** at King Fahd University of Petroleum and Minerals (KFUPM). Prepared by Ahmed Abu Alrob.

## What is inside

| Part | Topics |
|---|---|
| 1 · Foundations | What measurement is · Representation and models · Scales and meaningfulness · Classifying measures and GQM · Empirical studies |
| 2 · Measuring code and design | Size and LOC · Function points · Structure · Cyclomatic complexity · Halstead, information flow and MI |
| 3 · Object-oriented metrics | WMC and inheritance · Coupling · Cohesion · Package metrics · Class stability |
| 4 · Quality | Quality models and ISO 25010 · Defects, usability and maintainability · Test metrics |
| 5 · Using metrics | Code smells and refactoring · Refactoring catalogue · Detecting smells with metrics · Validating a metric · Proposing a metric · Data collection · Metrics and LLMs |

Shared pages: Home, Glossary (132 terms), Formulas, Practice (62 worked problems and a random quiz), Flashcards (80 cards), About.

Every topic page has the same shape: one-sentence summary, why it matters, the rule, worked examples, a *Try it* tool where useful, common mistakes, practice, a short quiz and sources. A **Quick revision** switch hides the background.

## Publish on GitHub Pages

1. Upload everything in this folder to the repository (keep `.nojekyll`).
2. Settings → Pages → *Deploy from a branch* → `main` / `(root)`.

## Change or add content

The site is generated. Edit the files in `source/`, then rebuild:

```bash
python3 source/build.py      # writes the HTML pages into this folder
python3 source/book.py       # rebuilds the PDF book (needs Node.js + Playwright, pypdf)
python3 source/cheatsheet.py # rebuilds the cheat sheet from source/cheatsheet.html
```

- `source/config.py`: site name, credit line, parts and topic order.
- `source/content/en/<topic>.html`: one file per topic. A JSON header (`<!--meta … -->`) holds the summary, reading time, difficulty and source; each `<section data-title="…">` becomes a numbered section.
- `source/content/en/_*.html`: shared pages (home, formulas, practice, flashcards, about).
- `source/data/en/glossary.json` and `cards.json`: glossary entries and flashcards. Glossary terms are linked automatically on first use in each page.
- `source/assets/`: the stylesheet and the script (theme, search, tooltips, quizzes and all interactive tools).

### Adding Arabic later

Uncomment the `"ar"` line in `LANGS` and add `STRINGS["ar"]` in `config.py`, then add `source/content/ar/` and `source/data/ar/` with the same file names. The Arabic edition is built under `/ar/`. The stylesheet already uses logical (right-to-left-safe) properties.

### Reusing the design for another course

Copy `source/`, change `SITE` and `PARTS` in `config.py`, and write new topic files. The template, styles and tools stay the same.
