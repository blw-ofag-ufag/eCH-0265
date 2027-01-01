# RDF sources

This folder holds the RDF that is written by hand, as Turtle files (`.ttl`). `make build` merges it into the graph.

- `prefixes.ttl`: every prefix of the project, declared once. All other files of the repository use these prefixes with the same namespaces; `make check` verifies this. The file has three blocks: the namespaces of the project, those of LINDAS, and those of W3C and other standards.
- `ontology/model.owl.ttl`: the OWL ontology, i.e. the classes and properties of the data model.
- `ontology/cultivationtypes.owl.ttl`: the reference taxonomy of cultivation types, an OWL class hierarchy. Some cultivation types are defined as intersections or unions of others, written as `owl:equivalentClass` with an anonymous class (never as `owl:intersectionOf` or `owl:unionOf` directly on the type; see the wiki page [Class definitions with OWL](https://github.com/blw-ofag-ufag/eCH-0265/wiki/Class-definitions-with-OWL)); what follows from these definitions is derived by the rules in `src/sparql/inference/` (see [the README there](../sparql/README.md#inference)). The rules for modelling and naming cultivation types are in the wiki page [Modelling cultivation types](https://github.com/blw-ofag-ufag/eCH-0265/wiki/Modelling-cultivation-types).
- `shapes/model.shacl.ttl`: the SHACL shapes of the data model. The graph is validated against them, and the data model pages of the documentation are generated from them. `codelist.shacl.ttl` and `glossary.shacl.ttl` belong to the template; do not change them.
- `data/`: manually curated data: the crop lists of the three source systems (one file per system) and the glossary. Every `.ttl` file in this folder is merged into the graph.

Data that comes from another source (a database, an API, CSV files) does not belong here. It is converted to RDF by the scripts in `src/python/pipeline/`.

Every text (label, name, description, message) needs a language tag for each language of the documentation, e.g. `@de`, `@fr` and `@en`.

## Naming

> This project deviates from the convention below for the crop lists and the cultivation types. Their identifiers are permanent, so they are published in namespaces of their own, without the eCH number and without a version number:
>
> | Prefix | Namespace | Holds |
> | --- | --- | --- |
> | `dp:` | `https://agriculture.ld.admin.ch/direct-payments/crop/` | direct payment crops and area categories |
> | `nb:` | `https://agriculture.ld.admin.ch/nutrient-balance/crop/` | nutrient balance crops, cultivation categories and sub-categories |
> | `pp:` | `https://agriculture.ld.admin.ch/plant-protection/crop/` | plant protection crops and their groups |
> | `cultivationtype:` | `https://agriculture.ld.admin.ch/cultivationtype/` | cultivation types of the reference taxonomy |
> | `intensity:` | `https://agriculture.ld.admin.ch/cultivationtype/intensity/` | management intensities |
>
> The namespace of a crop list is also the IRI of its concept scheme (`dp:`, `nb:`, `pp:`). Crops and cultivation types carry numeric names. All of this is deliberate; the naming test checks the project namespace only.

The project namespace contains the eCH number and the major version of the standard:

```
https://agriculture.ld.admin.ch/{number}/{major version}/
```

A property `eppoCode` of version 3.4.1 of eCH-1234 is therefore `https://agriculture.ld.admin.ch/eCH-1234/3/eppoCode`. The namespace is on LINDAS, so that every resource can be dereferenced. Only the major version is part of it: a release with breaking changes gets a new namespace, data in the old one stays valid, and users of the data migrate when they are ready.

- **Classes** are named in PascalCase, e.g. `MediaType`.
- **Properties** are named in camelCase, without a verb at the start: `eppoCode`, not `hasEppoCode`.
- **Individuals** get a sub-namespace per class, with one lowercase segment:

``` ttl
@prefix eCH-1234: <https://agriculture.ld.admin.ch/eCH-1234/2/> .
@prefix person:   <https://agriculture.ld.admin.ch/eCH-1234/2/person/> .

person:1 a eCH-1234:Person .
person:2 a eCH-1234:Person .
```

`make test` reports names that do not follow these rules as warnings.

## Shapes

- Declare every class and property of the project namespace in the ontology, and describe it with a shape.
- A property shape needs `sh:name` (and `sh:message`, if it has one) in every language of the documentation, and `sh:order` for its position in the documentation.
- A closed shape (`sh:closed true`) rejects every property that has no property shape.

## Code lists

A code list is a file in `data/`. The list is a `schema:CategoryCodeSet`; its values are `schema:CategoryCode`s with a code value, a name and a description in every language, and at least one alternate name. `shapes/codelist.shacl.ttl` prescribes this structure and `make check` verifies it.

A property shape restricts its values to a code list as follows. The documentation then links the property to the list, and the chapter "Code lists" shows the values of all lists.

``` ttl
sh:node [ sh:property [ sh:path schema:inCodeSet ; sh:hasValue <list> ] ]
```

## Glossary

`data/glossary.skos.ttl` holds the terms of the standard as SKOS concepts, with a label and a definition in every language. The glossary of the documentation is generated from it, so the file must not be deleted.
