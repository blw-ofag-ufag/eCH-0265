"""
The reference taxonomy of cultivation types
(src/rdf/ontology/cultivationtypes.owl.ttl) is an OWL class hierarchy. The
build does not run an OWL reasoner; the rules of
src/sparql/inference/owl_class_expressions.rq derive what follows from the
intersections, unions and disjointness statements of the taxonomy. A
definition is an anonymous class linked with owl:equivalentClass; a class can
also be a sub-class of an anonymous union ("is one of these").

The first tests show, on a small example, what the rules are expected to
derive. The last test checks the built graph: no cultivation type may be a
sub-class of two disjoint classes, which an OWL reasoner would report as an
unsatisfiable class.
"""
import subprocess
import sys
from pathlib import Path

import pytest
from rdflib import Graph, Namespace
from rdflib.namespace import RDFS

SCRIPT = Path("src/python/utils/build_graph.py")
RULES = sorted(Path("src/sparql/inference").glob("*.rq"))
DIRECT_SUBCLASSES = Path("src/sparql/processing/01_direct_subclasses.rq")
EX = Namespace("http://example.org/")

EXAMPLE = """
@prefix ex: <http://example.org/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

# A small hierarchy, with one redundant statement (Carrot is a Crop)
ex:Vegetable rdfs:subClassOf ex:Crop .
ex:Carrot rdfs:subClassOf ex:Vegetable , ex:Crop .
ex:Protected rdfs:subClassOf ex:Crop .
ex:Field rdfs:subClassOf ex:Crop .

# An intersection, and a class that is a sub-class of both operands
ex:ProtectedVegetable owl:equivalentClass [ a owl:Class ; owl:intersectionOf ( ex:Vegetable ex:Protected ) ] .
ex:GreenhouseTomato rdfs:subClassOf ex:Vegetable , ex:Protected .

# A complete union whose operands share a super-class, and a sub-class of an
# anonymous union with the same operands
ex:Berry owl:equivalentClass [ a owl:Class ; owl:unionOf ( ex:Strawberry ex:Raspberry ) ] .
ex:Strawberry rdfs:subClassOf ex:Fruit .
ex:Raspberry rdfs:subClassOf ex:Fruit .
ex:Fruit rdfs:subClassOf ex:Crop .
ex:WoodlandStrawberry rdfs:subClassOf [ a owl:Class ; owl:unionOf ( ex:Strawberry ex:Raspberry ) ] .

# A union with disjoint operands: asparagus is a vegetable crop, but neither
# protected (owl:disjointWith on a super-class) nor a pulse (owl:AllDisjointClasses)
ex:VegetableCrop owl:equivalentClass [ a owl:Class ; owl:unionOf ( ex:ProtectedCrop ex:FieldCrop ex:Pulse ) ] .
ex:ProtectedCrop rdfs:subClassOf ex:Protected .
ex:Pulse rdfs:subClassOf ex:Arable .
ex:Perennial owl:disjointWith ex:Protected .
[] a owl:AllDisjointClasses ; owl:members ( ex:Arable ex:Perennial ex:Meadow ) .
ex:Asparagus rdfs:subClassOf ex:VegetableCrop , ex:Perennial .
ex:GreenAsparagus rdfs:subClassOf ex:Asparagus .

# Two operands are left for rhubarb: nothing follows
ex:Rhubarb rdfs:subClassOf ex:VegetableCrop .
ex:Rhubarb owl:disjointWith ex:Pulse .

# An incomplete union: a garden strawberry is a protected crop or a field crop,
# but these two are wider than garden strawberries. The alpine strawberry is
# perennial, so it cannot be a protected crop.
ex:GardenStrawberry rdfs:subClassOf [ a owl:Class ; owl:unionOf ( ex:ProtectedCrop ex:FieldCrop ) ] .
ex:AlpineStrawberry rdfs:subClassOf ex:GardenStrawberry , ex:Perennial .

# The short form of OWL 1, without owl:equivalentClass, is not read
ex:FieldVegetable owl:intersectionOf ( ex:Vegetable ex:Field ) .
ex:FieldCarrot rdfs:subClassOf ex:Vegetable , ex:Field .
"""


@pytest.fixture(scope="module")
def graphs(tmp_path_factory):
    """The example after inference and after the removal of indirect sub-class relations."""
    folder = tmp_path_factory.mktemp("taxonomy")
    source, inferred, final = folder / "example.ttl", folder / "inferred.ttl", folder / "final.ttl"
    source.write_text(EXAMPLE, encoding="utf-8")
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--input", str(source), "--rules", *map(str, RULES),
         "--update", str(DIRECT_SUBCLASSES), "--inferred", str(inferred), "--output", str(final)],
        capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    return [Graph().parse(path, format="turtle") for path in (inferred, final)]


def sub_class(sub, super_):
    return (EX[sub], RDFS.subClassOf, EX[super_])


@pytest.mark.parametrize("sub, super_, reason", [
    ("GreenhouseTomato", "Crop", "the sub-class relation is transitive"),
    ("ProtectedVegetable", "Vegetable", "an intersection is a sub-class of its operands"),
    ("ProtectedVegetable", "Protected", "an intersection is a sub-class of its operands"),
    ("GreenhouseTomato", "ProtectedVegetable", "a sub-class of all operands is a sub-class of the intersection"),
    ("Strawberry", "Berry", "an operand is a sub-class of the union"),
    ("Berry", "Fruit", "a union is a sub-class of the common super-class of its operands"),
    ("WoodlandStrawberry", "Fruit", "a sub-class of a union is a sub-class of the common super-class of its operands"),
    ("WoodlandStrawberry", "Berry", "a sub-class of a union is a sub-class of a named union with the same operands"),
    ("Asparagus", "FieldCrop", "the only operand of the union that the class is not disjoint with"),
    ("GreenAsparagus", "FieldCrop", "disjointness is inherited by sub-classes"),
    ("AlpineStrawberry", "FieldCrop", "the exclusion reaches the sub-classes of a class below an incomplete union"),
])
def test_rules_derive(graphs, sub, super_, reason):
    assert sub_class(sub, super_) in graphs[0], f"not inferred ({reason})"


@pytest.mark.parametrize("sub, super_, reason", [
    ("Vegetable", "ProtectedVegetable", "an operand is not a sub-class of the intersection"),
    ("Carrot", "ProtectedVegetable", "a sub-class of one operand only is not a sub-class of the intersection"),
    ("Rhubarb", "FieldCrop", "two operands of the union are left"),
    ("Rhubarb", "ProtectedCrop", "two operands of the union are left"),
    ("GardenStrawberry", "FieldCrop", "two operands of the incomplete union are left"),
    ("FieldCrop", "GardenStrawberry", "the operands of an incomplete union are not sub-classes of the class"),
    ("FieldCarrot", "FieldVegetable", "the short form without owl:equivalentClass is not read"),
])
def test_rules_do_not_derive(graphs, sub, super_, reason):
    assert sub_class(sub, super_) not in graphs[0], f"wrongly inferred ({reason})"


def test_only_direct_sub_class_relations_are_kept(graphs):
    """src/sparql/processing/01_direct_subclasses.rq removes what follows from other relations."""
    final = graphs[1]
    for sub, super_ in [("Carrot", "Crop"), ("GreenhouseTomato", "Vegetable"), ("GreenhouseTomato", "Crop"), ("GreenAsparagus", "FieldCrop")]:
        assert sub_class(sub, super_) not in final, f"ex:{sub} is not a direct sub-class of ex:{super_}"
    for sub, super_ in [("Carrot", "Vegetable"), ("GreenhouseTomato", "ProtectedVegetable"), ("Asparagus", "FieldCrop"), ("GreenAsparagus", "Asparagus")]:
        assert sub_class(sub, super_) in final, f"the direct relation of ex:{sub} to ex:{super_} was removed"
    reachable = set(final.transitive_objects(EX.GreenhouseTomato, RDFS.subClassOf))
    assert {EX.Vegetable, EX.Protected, EX.Crop} <= reachable, "a super-class can no longer be reached"


def test_no_class_is_a_sub_class_of_two_disjoint_classes(final_store):
    """A class below two disjoint classes can have no members: a modelling error in the taxonomy."""
    rows = final_store.query("""
        PREFIX owl:  <http://www.w3.org/2002/07/owl#>
        PREFIX rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
        PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
        SELECT DISTINCT ?class ?a ?b
        WHERE {
          {
            SELECT DISTINCT ?a ?b
            WHERE {
              { ?a owl:disjointWith ?b }
              UNION
              { ?group owl:members ?members .
                ?members rdf:rest*/rdf:first ?a ; rdf:rest*/rdf:first ?b .
                FILTER(STR(?a) < STR(?b)) }
            }
          }
          ?class rdfs:subClassOf* ?a , ?b .
        }
        ORDER BY ?class
    """, use_default_graph_as_union=True)
    found = [f"{row['class'].value} is a sub-class of the disjoint classes {row['a'].value} and {row['b'].value}" for row in rows]
    assert not found, "\n".join(found)
