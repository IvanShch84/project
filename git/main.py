import argparse
import json
import sys
from lark import Lark, Transformer, exceptions

GRAMMAR = r"""
    start: statement*

    statement: var_decl

    var_decl: "var" NAME value

    value: NUMBER
         | STRING
         | array
         | const_eval

    array: "list" "(" [value ("," value)*] ")"

    const_eval: "!{" NAME "}"

    NAME: /[_a-zA-Z]+/
    NUMBER: /\d*\.\d+/
    STRING: ESCAPED_STRING

    COMMENT: /=begin(.|\n)*?=end/
    %ignore COMMENT
    %ignore /[ \t\f\r\n]+/

    %import common.ESCAPED_STRING
"""

class ConfigTransformer(Transformer):
    def __init__(self):
        self.constants = {}
        self.result = {}

    def var_decl(self, items):
        name = items[0]
        value = items[1]
        self.constants[name] = value
        self.result[name] = value

    def start(self, _):
        return self.result

    def value(self, items):
        return items[0]
    def NUMBER(self, token):
        return float(token)

    def STRING(self, token):
        return token[1:-1]

    def NAME(self, token):
        return str(token)

    def array(self, items):
        return list(items)

    def const_eval(self, items):
        name = items[0]
        if name not in self.constants:
            raise ValueError(f"Неизвестная константа: {name}")
        return self.constants[name]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    try:
        with open(args.input, encoding="utf-8") as f:
            text = f.read()

        parser_lark = Lark(GRAMMAR, parser="lalr")
        tree = parser_lark.parse(text)

        transformer = ConfigTransformer()
        result = transformer.transform(tree)

        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)

    except exceptions.LarkError as e:
        print("Синтаксическая ошибка:", e, file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print("Ошибка:", e, file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
