# Contributing

To ensure a smooth collaboration and maintain code quality, please adhere to the following workflow.

## Collaboration via GitHub

### Open an issue

Before writing any code, **open a GitHub Issue** to discuss the proposed change.
Whether it is a bug fix, feature request, or architectural adjustment, establish the scope in an issue first.

### Create a branch

Create a new branch for your specific task. Let GitHub autogenerate the branch name based on an issue; that way it's clear what you're trying to do on said branch.

### Submit a pull request

Once your work is ready:

1. Run `make test`, and `make docs` if the change touches the shapes, the glossary or the documentation.
2. Open a draft PR against the `main` branch.
3. Fill in the description. GitHub pre-fills it with the [pull request template](pull_request_template.md): list what the PR changes under `Changes`, briefly and without naming every edit. The template explains each section and marks the optional ones (`Summary`, `Context`, `Known limitations`, `To do after merging`); delete those you do not need.
4. Link the issues the PR resolves under `Issues`, one per line (e.g. `- Closes #42`).
5. Ensure there are no merge conflicts, all tests are passed and every box of the `Checklist` is ticked before you change the status to a standard pull request.

### Merging and deployment

Once your pull request is reviewed and approved, it can be merged into the `main` branch.

> [!IMPORTANT]
> Merging to `main` triggers an automatic deployment workflow. The new version of the RDF graph will be published to LINDAS, replacing the previous version. Ensure your changes are final and have passed all tests before merging.

## Conventions

The rules of a folder are in its README. A few apply everywhere:

- **File names** are in lowercase `snake_case`.
- **RDF names**: classes in PascalCase, properties in camelCase, one namespace per major version. See [Naming](../src/rdf/README.md#naming).
- **Languages**: every text exists in every language of the documentation, in the RDF files as well as in `docs/`. Change all language versions together. See [Writing](../docs/README.md#writing).
- **German** is written in Swiss spelling (ss, never ß).
- **Template files** are changed in the template repository only, not in a project created from it. `PATTERNS` in `tests/test_template_sync.py` lists them.

## Alignment with eCH processes

To maintain consistency, the releases of this repository must strictly align with the official status of the corresponding document on [ech.ch](https://www.ech.ch/).

- **Official releases:** A GitHub release is *only* created when the document is officially published as an approved standard on the eCH website.
- **Pre-releases (QS/ÖK):** While the project is in intermediate stages such as quality control (QS) or public consultation (ÖK), we use pre-releases.

Every release and pre-release has a tag that starts with `v` (e.g. `v2.4.1`). Creating the tag publishes the documentation to GitHub Pages; between two releases, the website stays as it is. The graph on LINDAS follows the `main` branch.

For a comprehensive overview of the standardization phases, please refer to the [eCH-0003 guidelines](https://www.ech.ch/de/ech/ech-0003).

## Contact

Do you have questions? Please do not hesitate to contact us at [agridata.ch@blw.admin.ch](mailto:agridata.ch@blw.admin.ch), open an [issue in this repository](../../issues), or directly submit a [Request for Change (RFC) via the official eCH feedback form](https://ech.ch/de/ech-standards/standardisierungsprozess/request-change-rfc).
