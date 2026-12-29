# Python

This folder holds the Python code of the build.

- `pipeline/`: scripts that convert data from another source (a database, an API, CSV files) to RDF. They are the project's own.
- `utils/`: the tools of the build: project configuration, graph build, modification date and the generators of the documentation pages. They belong to the template; do not change them.
- `requirements.txt`: the Python packages of the build, the tests and the code chunks of the documentation. `make setup` installs them into `venv/`.

## Pipeline scripts

`make build` runs every script in `pipeline/` in alphabetical order; a number at the start of the file name sets the order. Each script is called with one argument:

``` sh
python 01_import_data.py --output build/rdf/00-integrated.ttl
```

The script writes its triples as Turtle to this file. The first script overwrites the file. Every further script must add to it, otherwise the triples of the scripts before it are lost.

A project without such data needs no script. The build then continues with an empty file.
