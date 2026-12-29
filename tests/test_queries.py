"""
The example queries of src/sparql/queries/: each one is documented and returns
a result on the built graph. The queries run locally, on the graph of
`make build` and not on LINDAS, so that they are tested before the graph is
published.
"""
from pathlib import Path

import pyoxigraph as ox
import pytest


def get_queries():
    """Fetches all SPARQL files inside the queries directory."""
    return sorted(Path("src/sparql/queries").rglob("*.rq"))


@pytest.mark.parametrize("query_file", get_queries(), ids=lambda p: p.name)
def test_example_queries(query_file, final_store):
    """
    Checks that the query has a descriptive comment and returns records
    when executed against the built graph.
    """
    content = query_file.read_text(encoding="utf-8").strip()
    lines = content.splitlines()

    # Check for first line documentation formatting
    assert lines, f"Query file {query_file.name} is empty"
    assert lines[0].strip().startswith("#"), f"First line of {query_file.name} must be a comment starting with #"
    assert len(lines[0].strip()) > 2, f"Comment in {query_file.name} must contain a description"

    # As on LINDAS, a query without GRAPH or FROM sees the triples of all named graphs.
    try:
        result = final_store.query(content, use_default_graph_as_union=True)
    except (SyntaxError, ValueError) as e:
        pytest.fail(f"Failed to execute query {query_file.name}: {e}")

    if isinstance(result, ox.QueryBoolean):
        assert bool(result), "ASK query returned false."
    elif isinstance(result, ox.QuerySolutions):
        assert next(iter(result), None) is not None, "SELECT query returned no results."
    else:
        assert next(iter(result), None) is not None, "Graph query returned empty results."
