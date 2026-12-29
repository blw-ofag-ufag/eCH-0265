<!--
General guidelines:

- Write the Pull Request description in English only.
- Keep all descriptions short and clean: no icons, no badges, no lists of changed files.
- Delete the optional sections you do not need.
- Comments like this one are not shown in the pull request, delete them as well.
-->

## Summary

<!--
Optional: only for a big pull request. One to three sentences on what it does and why.
-->

## Context

<!--
Optional: what the reviewer has to know to understand the changes and the issue does not say: the problem, or the reason for the chosen solution.

Example:

Some R packages need system libraries. The install script did not install them, so the CI failed in projects that use these packages.
-->

## Changes

<!--
Required. What the pull request changes, as a short list. Not every edit: the diff shows those.
A big pull request may group the list under subheadings (### Tests, ### Documentation).

Example:

- `make clean` also removes the caches of Python, pytest, Quarto and R.
- The lists of figures and tables show only the first sentence of each caption.
- New test that compares all prefixes with `src/rdf/prefixes.ttl`.
-->

## Issues

<!--
Optional: delete it if the pull request belongs to no issue. One line per issue, with the number of the issue:

- Closes #
- Closes #
-->

## Known limitations

<!--
Optional: what the pull request leaves open or does not solve, so that the reviewer does not have to find it.

Example:

- The new test reads `.ttl` files only; prefixes in `.rq` files are not compared yet.
- The French and English texts of the new chapter are not reviewed by a native speaker.
-->

## To do after merging

<!--
Optional: what somebody has to do by hand once the pull request is merged.

Example:

- Rename the repository secrets to `LINDAS_USER` and `LINDAS_PASSWORD`.
- The website changes only with the next release tag.
-->

## Checklist

<!--
Tick every box before the pull request leaves the draft status.
-->

- [x] All tests pass locally.
- [ ] ...