# eCH layout for Quarto

This Quarto extension renders a document in the layout of eCH. It provides the formats `ech-html` (website), `ech-typst` (PDF), `ech-docx` (Word) and `ech-gfm` (Markdown), which `docs/_quarto.yml` uses.

The extension belongs to the template. Change it there, so that all projects keep the same look.

## Title page

The title page is filled from the section `ech` of `project.yml`. Its values are codes; `ech_vocabulary.yml` lists the allowed codes and translates them into the labels of each language. An unknown code stops the render. The eCH number is put in front of the title automatically.

## Shortcodes

| Shortcode | Result |
| --- | --- |
| `{{< ech status >}}` | The status of the document with its definition from eCH-0003, in the language of the page. |
| `{{< ech title >}}` | The full title, "eCH-0000 – Name", e.g. for captions. |
| `{{< ech figures >}}` | The list of figures, linked (website and PDF). |
| `{{< ech tables >}}` | The list of tables, linked (website and PDF). |

## Citations

Every entry of `docs/references.yaml` has a `citation-label`, which is printed in the text and in the bibliography. Other eCH standards are cited by number and version: `[@eCH-0265:1.0.0]` gives "[eCH-0265 1.0.0]", and `@eCH-0265:1.0.0` gives "eCH-0265 1.0.0" without the brackets.

## Diagrams

UML diagrams are written as [PlantUML](https://plantuml.com/) code in the document and drawn when it is rendered. The website, the PDF and the Word file show the drawing; the Markdown version keeps the code, because it is meant to be read as text:

````markdown
```{.plantuml #fig-model fig-cap="The data model."}
class Album
class Track
Album "1" *-- "1..*" Track : contains
```
````

With an identifier that starts with `fig-`, the diagram is a numbered figure that is listed and can be referenced with `@fig-model`. `@startuml` and `@enduml` may be left out. Keep the code of a diagram identical in all language versions and translate only its caption.

The diagrams are drawn without Java. The first render downloads the PlantUML engine (about 9 MB) into `plantuml/vendor/` and checks it against a fixed checksum. Sprites and embedded images are not supported.

## Tables from SPARQL queries

A table can be the result of a SPARQL `SELECT` query. The query is run when the document is rendered, on the `endpoint` that the block names: an RDF file such as the built graph, or a SPARQL endpoint on the web.

````markdown
```{.sparql}
#| label: tbl-genres
#| endpoint: ../../build/rdf/03-processed.ttl
#| tbl-cap: "Tracks per genre."
#| header: "Genre|Tracks"
#| align: lr
PREFIX schema: <http://schema.org/>
SELECT ?name (COUNT(?track) AS ?tracks)
WHERE { ?track schema:genre/schema:name ?name }
GROUP BY ?name ORDER BY DESC(?tracks) LIMIT 10
```
````

A `sparql` block is rendered as a table if its label starts with `tbl-` or if it has the class `.table`; every other `sparql` block stays a listing of code. Only `endpoint` is required:

| Option | Meaning | Default |
| --- | --- | --- |
| `endpoint` | What to query: an RDF file (`.ttl`, `.nt`; path relative to the document) or the URL of a SPARQL endpoint (`https://...`). | Required |
| `label` | With `tbl-...`: a numbered table that is listed and can be referenced with `@tbl-...`. | |
| `tbl-cap` | Caption. | |
| `header` | Column headers, separated by vertical bars (`\|`). | The variable names |
| `align` | One letter per column: `l`, `r` or `c`. | Numbers right, others left |
| `widths` | Relative column widths, separated by commas. | Automatic |
| `digits` | Decimal places of decimal numbers. | As in the data |
| `max-rows` | Upper limit of rows; more rows are an error, to catch a missing `LIMIT`. | 200 |
| `echo` | `true` shows the query above the table. | |

The options can also be written as attributes of the block, with `#tbl-genres` for the label: `{.sparql #tbl-genres endpoint="..." align="lr"}`. Where both forms set the same option, the `#|` line applies.

- Values are shown according to their datatype and the language of the document: integers with a thousands separator, decimals with the decimal mark, dates and booleans in the usual notation, IRIs as links.
- A query declares its prefixes itself. An IRI of the result is abbreviated with them (`genre:1`) if the query declares a matching prefix.
- Write `{{lang}}` in the query for the language of the document, e.g. `FILTER(lang(?label) = "{{lang}}")`. Keep the query identical in all language versions; translate only the caption and the headers.
- Always sort the result (`ORDER BY`), so that the table does not change from one build to the next.
- A table from an endpoint on the web shows the data of the moment of rendering, and the render fails if the endpoint cannot be reached. Its result is kept for the current hour, so that the formats and languages of one render ask only once.

## Figures

Figures are drawn with Matplotlib in a Python code chunk. All figures share one plot style, `ech.mplstyle`: a white background, no axis lines or ticks, a light grey grid behind the data, grey tick labels and the eCH red `#D00D28` as the first colour.

````markdown
```{python}
#| label: fig-example
#| fig-cap: "Caption of the figure."
import matplotlib.pyplot as plt

plt.style.use("../_extensions/ech/ech.mplstyle")
fig, ax = plt.subplots(figsize=(6, 2.5))
ax.barh(["A", "B"], [1, 2], height=0.9)
plt.show()
```
````

- Load the style at the beginning of every chunk that draws a figure, and take the colours from it.
- Give the chunk a label and a caption, so that the figure is numbered and listed.
- Set the size in inches with `figsize`; the chunk options `fig-width` and `fig-height` have no effect on Python chunks.
- Write axis labels in the language of the page.

## Changing the extension

- The eCH colours are defined three times: in `ech.mplstyle` (figures), `ech.scss` (website; `ech_dark.scss` overrides them for the dark theme) and `typst-template.typ` (PDF). Change them in all three.
- The PDF needs the font Nimbus Sans (package `fonts-urw-base35` on Debian and Ubuntu).
- Quarto turns metadata values that match a folder into paths: `de` arrives in a Lua filter as `../de`, because `docs/de/` exists.
- Pandoc turns an empty Lua table into `true`; use `pandoc.MetaList({})`.
