# eCH-0265 Agricultural Crops (Working Draft v2.0)

[![CI/CD](https://github.com/blw-ofag-ufag/eCH-0265/actions/workflows/ci.yml/badge.svg)](https://github.com/blw-ofag-ufag/eCH-0265/actions/workflows/ci.yml)
[![GitHub last commit](https://img.shields.io/github/last-commit/blw-ofag-ufag/eCH-0265.svg)](https://github.com/blw-ofag-ufag/eCH-0265/commits)
[![GitHub issues](https://img.shields.io/github/issues/blw-ofag-ufag/eCH-0265.svg)](https://github.com/blw-ofag-ufag/eCH-0265/issues)

This repository contains a data model for agricultural crops in Switzerland as well as associated reference objects, which can be retrieved in a machine-readable format as Linked Data. This aims to enable the domain-validated exchange and reuse of data between the fields of direct payments, nutrient balancing, and plant protection.

For detailed (but work-in-progress) documentation, visit <https://blw-ofag-ufag.github.io/eCH-0265>.

The repository builds an RDF graph, validates it, uploads it to [LINDAS](https://lindas.admin.ch/) and renders the documentation as a website and a PDF in the eCH layout. It was created from the [semantic web project template](https://github.com/blw-ofag-ufag/semantic-web-template) and follows its structure.

## Getting started

The following tools must be installed:

- Python 3.10 or newer
- [Quarto](https://quarto.org/) (for the documentation)
- [R](https://www.r-project.org/) (for the figures of the documentation)
- curl (for the upload to LINDAS)
- the font Nimbus Sans (for the PDF; package `fonts-urw-base35` on Debian and Ubuntu)

Then run:

``` sh
make setup   # create venv/ and install the Python and R packages
make check   # check the sources, in about a second
make         # build the graph, test it and render the documentation
```

The R packages of the documentation are listed in `src/r/DESCRIPTION`. `make setup` installs them with [pak](https://pak.r-lib.org/), together with the system libraries they need.

## Configuration

[`project.yml`](project.yml) is the single place that states what the project is:

| Section | Content |
| --- | --- |
| `date`, `ech` | The eCH document: number, version, status, category, languages and the other entries of the title page. The values are codes; the file lists the allowed ones. |
| `project` | The GitHub repository (`owner/name`) and the contact. Both appear on the website and in the description of the dataset. |
| `lindas` | `graph` is the IRI of the named graph and of the dataset, `graph-store` the endpoint the graph is uploaded to, `sparql` the public SPARQL endpoint of the graph, and `yasgui` the query editor that the documentation links to. |
| `dataset` | The description of the graph as a dataset, so that it can be found on LINDAS and opendata.swiss: titles, descriptions and keywords per language, publisher, themes, terms of use and update frequency. Title and description are required in every language of the documentation. |

Everything else is derived from this file, and `make check` validates it:

- `make build` generates the description of the dataset (`build/rdf/metadata.ttl`).
- `make docs` generates the metadata for Quarto (`docs/_project.yml`): the title page, the languages to render, the title of the website and its navigation.
- As long as the status is `in-progress`, `draft` or `proposal`, the website shows a banner and the dataset is marked as a draft.

Only the credentials for LINDAS are kept elsewhere, see [Publication](#publication).

## Make targets

`make` is the single entry point of the project. `make help` lists all targets.

| Target | What it does | Needs |
| --- | --- | --- |
| `make setup` | Creates the virtual environment `venv/` and installs the Python and R packages. | Python, R, network |
| `make check` | Checks the sources: Turtle syntax, prefixes, the project configuration, translations, glossary and the inference rules of the taxonomy. Takes a few seconds. | |
| `make build` | Builds the graph into `build/rdf/03-processed.ttl`. Takes about ten seconds. | network |
| `make test` | Builds the graph, validates it with SHACL and runs the whole test suite. Takes about a minute. | network |
| `make docs` | Generates the data model and glossary pages and renders the website and the PDF into `build/docs/`. | Quarto, R |
| `make` | Runs `make test` and `make docs`. | |
| `make publish` | Runs `make test`, then replaces the graph on LINDAS. | `.env` |
| `make delete` | Deletes the graph on LINDAS. | `.env` |
| `make clean` | Removes `build/`, `venv/`, caches and generated pages. | |

`make` reruns only the steps whose inputs changed. The Makefile hides the output of the tools; if a step fails, its log is in `build/log/`.

## Repository layout

Each folder has a README that says what belongs into it and which rules apply there.

| Path | Content |
| --- | --- |
| `project.yml` | The configuration of the project, see [Configuration](#configuration). |
| [`src/rdf/`](src/rdf/README.md) | The RDF written by hand: prefixes, the ontology and the reference taxonomy of cultivation types (`ontology/`), SHACL shapes, the crop lists of the three source systems (`data/`, one file per system) and the glossary. |
| [`src/python/`](src/python/README.md) | The tools of the build (`utils/`). Scripts that convert data from other sources to RDF would go to `pipeline/`; currently all data is curated by hand. |
| `src/r/` | The list of R packages that the figures of the documentation need (`DESCRIPTION`). |
| [`src/sparql/`](src/sparql/README.md) | Inference rules, SPARQL updates applied to the graph (e.g. the derivation of the SKOS mappings between the crop lists), and [example queries](src/sparql/queries/README.md). |
| [`docs/`](docs/README.md) | The documentation: one folder per language and the Quarto configuration. |
| [`docs/_extensions/ech/`](docs/_extensions/ech/README.md) | The eCH layout as a Quarto extension, with diagrams, tables from SPARQL queries, shortcodes and citations. |
| [`tests/`](tests/README.md) | The Pytest suite. |
| `build/` | Everything generated: graphs, logs, test reports and the rendered documentation. Not in Git. |

## How the graph is built

Each step writes one file to `build/rdf/`, so that the result of every step can be inspected:

| File | Step |
| --- | --- |
| `00-integrated.ttl` | The scripts in `src/python/pipeline/` convert the source data to RDF (currently none, the file is empty). |
| `metadata.ttl` | The description of the graph as a dataset is generated from `project.yml`. |
| `01-merged.ttl` | Both are merged with the ontology, the shapes and the files in `src/rdf/data/`. |
| `02-inferred.ttl` | The rules in `src/sparql/inference/` derive new statements from the ontology and the taxonomy. |
| `03-processed.ttl` | The SPARQL updates in `src/sparql/processing/` are applied: the class hierarchy is reduced to its direct relations and the SKOS mappings between the crop lists are derived. Then the modification date of the dataset is set. This is the graph that is tested and published. |
| `04-shacl-report.ttl` | pyshacl validates the graph against `model.shacl.ttl`. |

The graph is merged, inferred and updated in a single run, in memory (`src/python/utils/build_graph.py`). `01-merged.ttl` and `02-inferred.ttl` are written with one statement per line; only `03-processed.ttl` is formatted for readers.

The modification date is today's date if the graph differs from the one on LINDAS or if LINDAS cannot be reached, otherwise the date found there.

### Inference

The build does not run an OWL reasoner. Two rule files, written as SPARQL updates, are applied until nothing new is derived:

- `rdfs.rq` (from the template): sub-classes, sub-properties, domains and ranges.
- `owl_class_expressions.rq` (of this project): the reference taxonomy defines some cultivation types as intersections or unions of others and states which ones are disjoint. The rules derive the sub-class relations that follow from these definitions; the mappings between the crop lists depend on them.

The rules cover the constructs that the taxonomy uses today. A new kind of class expression in `src/rdf/ontology/cultivationtypes.owl.ttl` needs a new rule; `tests/test_taxonomy.py` shows on a small example what the rules derive, and checks that no cultivation type is a sub-class of two disjoint classes.

## Publication

The graph is uploaded to [LINDAS](https://lindas.admin.ch/), the linked data service of the Swiss Federal Archives. The upload replaces the content of the named graph in a single request; if it fails, the published graph stays as it was.

The named graph and the endpoint come from the section `lindas` of `project.yml`. Only the credentials are kept outside the repository:

``` dotenv
LINDAS_USER=********
LINDAS_PASSWORD=********
```

**Automatic deployment.** GitHub Actions tests every pull request. On every push or merge to the `main` branch, it also publishes the graph to LINDAS. The documentation is published to GitHub Pages when a release tag is created (a tag that starts with `v`, e.g. `v2.4.1`); on `main` it is only rendered, to show that it still builds. For the publication of the graph, add the two variables as repository secrets (`Settings > Secrets and variables > Actions > New repository secret`).

**Manual deployment.** Write the two variables to a file `.env` in the root directory, without quotes. The file is ignored by Git. Then run:

``` sh
make publish   # run the tests and replace the graph on LINDAS
make delete    # only delete the graph on LINDAS
```

## Tools and standards

| Tool | Use |
| --- | --- |
| [Oxigraph](https://pyoxigraph.readthedocs.io/) | Merges the graph and runs the inference rules, the SPARQL updates and the queries of the documentation and the tests. |
| [RDFLib](https://rdflib.readthedocs.io/) | Parses, serialises and manipulates RDF in Python. |
| [PySHACL](https://github.com/RDFLib/pySHACL) | Validates the graph against the SHACL shapes. |
| [Pytest](https://docs.pytest.org/) | Runs the test suite. |
| [Quarto](https://quarto.org/) | Renders the documentation. |
| [PlantUML](https://plantuml.com/) | Draws the UML diagrams of the documentation. Its JavaScript build runs on the Deno runtime that ships with Quarto, so Java is not needed. |
| [R](https://www.r-project.org/) with [ggplot2](https://ggplot2.tidyverse.org/) | Computes the key figures and draws the figures of the documentation. |

The project relies on the W3C standards [RDF](https://www.w3.org/RDF/) (data model), [Turtle](https://www.w3.org/TR/turtle/) (serialisation of all RDF files), [OWL](https://www.w3.org/OWL/) (ontology), [SHACL](https://www.w3.org/TR/shacl/) (validation) and [SPARQL](https://www.w3.org/TR/sparql11-overview/) (queries and updates).

## Further documentation

- The READMEs of the folders, see [Repository layout](#repository-layout).
- [CONTRIBUTING.md](.github/CONTRIBUTING.md): Git workflow, conventions and releases.
- [AGENTS.md](AGENTS.md): instructions for AI agents.

## Contact

Do you have questions? Please do not hesitate to contact us at [agridata.ch@blw.admin.ch](mailto:agridata.ch@blw.admin.ch), open an [issue in this repository](../../issues), or directly submit a [Request for Change (RFC) via the official eCH feedback form](https://ech.ch/de/ech-standards/standardisierungsprozess/request-change-rfc).
