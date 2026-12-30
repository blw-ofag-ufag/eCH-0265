# AGENTS.md

Instructions for AI agents that work in this repository. Everything else is documented where it applies; the last section links to it. This repository is the template for eCH standards with linked data, or a project created from it; `git remote -v` shows which one you are in.

## Before a change

- Read the README of the folder you are going to change (see [Where to read more](#where-to-read-more)).
- Work on a branch. Never work on `main`.
- Run all commands from the repository root.

## Checking a change

- Run `make check` after every edit. It takes about a second and needs no network.
- Run `make test` before you finish. Do not run `pytest` alone: it reads the graph in `build/` and does not rebuild it.
- Run `make docs` as well if the change touches the shapes, the glossary or `docs/`.
- If a step fails, read its log in `build/log/`. For a failing SHACL test, the reason is in `build/rdf/04-shacl-report.ttl`.
- Some checks need the network: the link test, the comparison with the template repository, and `make docs`, which downloads files. If one of them fails on something the change did not touch, report it and do not work around it.
- `make test` runs without warnings. The crop lists and the cultivation types have their own namespaces without a version number (`dp:`, `nb:`, `pp:`, `cultivationtype:` in `src/rdf/prefixes.ttl`), outside the project namespace, so the naming test does not check them; their numeric names are deliberate.

## Rules

Never:

- Run `make publish` or `make delete`: they replace or delete the published graph on LINDAS.
- Read, print or commit `.env`: it holds the LINDAS credentials.
- Push to `main` or force-push: `main` is published automatically.
- Edit generated files: `build/`, `docs/_project.yml`, and `entities.md`, `namespaces.md`, `codelists.md` and `glossary.md` in the language folders of `docs/`. Change their source instead.
- Delete or weaken a link, a query or a test to make a failing test pass. A dead link may be replaced by a working one.
- Add a Python package or a tool: the template, the CI and every project depend on `src/python/requirements.txt` and the installed tools.
- Use an OWL construct in `src/rdf/ontology/` that the rules of `src/sparql/inference/` do not cover (see [README.md](README.md#inference)): the build runs no OWL reasoner, so nothing would be derived from it, without an error.
- Read a file in `build/rdf/` whole: they are large. Query them with `grep` or rdflib.

Ask first:

- Before renaming or removing classes, properties, individuals or namespaces, or changing `number` or `version` in `project.yml`: published data depends on these IRIs.
- In a project created from the template, before changing a template file. `PATTERNS` in `tests/test_template_sync.py` lists them. Propose the change for the template repository instead.

Always:

- Change all language versions together: the documents in `docs/` on the same lines, and every text in the RDF files with a tag for each language.
- Write German in Swiss spelling (ss, never ß).
- Keep Python code compatible with Python 3.10, which the CI runs.
- Write the description of a pull request with `.github/pull_request_template.md`. GitHub pre-fills it on the website only, not for `gh pr create --body`.

## Done

A change is done when:

- `make test` passes, with no warnings other than the expected ones.
- `make docs` passes, if the change touches the shapes, the glossary or `docs/`.
- All language versions are updated.

If only network checks fail, for reasons unrelated to the change, the change is done; report the failure.

## Where to read more

| Task | Read |
| --- | --- |
| Commands, configuration (`project.yml`), build steps, publication | [README.md](README.md) |
| Classes, properties, shapes, code lists, glossary, naming | [src/rdf/README.md](src/rdf/README.md) |
| Modelling and naming cultivation types (`src/rdf/ontology/cultivationtypes.owl.ttl`) | [Modelling cultivation types](https://github.com/blw-ofag-ufag/eCH-0265/wiki/Modelling-cultivation-types) in the wiki |
| Converting data from other sources to RDF | [src/python/README.md](src/python/README.md) |
| Inference rules and SPARQL updates on the graph | [src/sparql/README.md](src/sparql/README.md) |
| Example queries | [src/sparql/queries/README.md](src/sparql/queries/README.md) |
| Writing the documentation, languages | [docs/README.md](docs/README.md) |
| Diagrams, tables from SPARQL queries, figures, shortcodes, citations, changing the layout | [docs/_extensions/ech/README.md](docs/_extensions/ech/README.md) |
| Adding tests | [tests/README.md](tests/README.md) |
| Git workflow, conventions, releases | [.github/CONTRIBUTING.md](.github/CONTRIBUTING.md) |
| Describing a pull request | [.github/pull_request_template.md](.github/pull_request_template.md) |

If you learn something that the next agent would need, propose a line for this file, or for the README it belongs to, in the template repository.
