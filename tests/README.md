# Tests

This folder holds the test suite (Pytest).

| Kind | What the tests check | Run by |
| --- | --- | --- |
| Offline | The sources: Turtle syntax, consistent prefixes, the project configuration, aligned translations, the structure of code lists and glossary. | `make check`, `make test` |
| Graph | The built graph: one test per SHACL shape, the naming conventions, and the example queries of `src/sparql/queries/`. | `make test` |
| Network | Every link in the Markdown files, and the differences to the template repository. | `make test` |

- `make check` needs neither the built graph nor the network and takes about a second.
- `make test` builds the graph first. Pytest alone does not: it reads the graph in `build/`. After `make test`, a single file can be repeated with `venv/bin/pytest tests/test_naming.py -v`.
- A network test can fail for reasons outside the repository, for example when a linked website is unavailable.
- A failing SHACL test names the shape and the nodes. The reason is in `build/rdf/04-shacl-report.ttl`. Tests that produce a report write it to `build/test/`.
- Two tests only warn: names that do not follow the naming conventions, and files that differ from the template repository.

## Adding tests

The existing test files belong to the template; do not change them. Put the tests of the project into new files named `test_*.py`.

- A test that needs the built graph takes the fixture `final_graph` (rdflib) or `final_store` (pyoxigraph, for SPARQL) as an argument. `make check` then leaves it out automatically.
- A test that needs the network is marked with `pytestmark = pytest.mark.network`.
- The project configuration is read with `import project_config`.
