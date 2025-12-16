import pytest
from lark import Lark
from main import GRAMMAR, ConfigTransformer
from lark.exceptions import VisitError


def parse(text):
    parser = Lark(GRAMMAR, parser="lalr")
    tree = parser.parse(text)
    return ConfigTransformer().transform(tree)


def test_number():
    result = parse("var x 1.23")
    assert result["x"] == 1.23


def test_string():
    result = parse('var s "hello"')
    assert result["s"] == "hello"


def test_array():
    result = parse("var a list(1.0, 2.0)")
    assert result["a"] == [1.0, 2.0]


def test_nested_array():
    result = parse("var a list(1.0, list(2.0, 3.0))")
    assert result["a"] == [1.0, [2.0, 3.0]]


def test_const_eval():
    result = parse("""
        var g 9.81
        var x !{g}
    """)
    assert result["x"] == 9.81


def test_comment():
    result = parse("""
        =begin
        comment
        =end
        var x 2.0
    """)
    assert result["x"] == 2.0


def test_unknown_const():
    with pytest.raises(VisitError) as excinfo:
        parse("var x !{unknown}")

    assert isinstance(excinfo.value.orig_exc, ValueError)
    assert "Неизвестная константа" in str(excinfo.value.orig_exc)
