import re

from querybuilder import QueryBuilder

TOKEN_PATTERN = re.compile(r"\s*(>=|<|=|[^\s<>=]+)")


def tokenize(text):
    tokens = []
    pos = 0
    text = text.rstrip()

    while pos < len(text):
        match = TOKEN_PATTERN.match(text, pos)
        if match is None:
            raise ValueError(f"Unexpected input at position {pos}: {text[pos:]!r}")
        tokens.append(match.group(1))
        pos = match.end()

    return tokens


def parse_condition(tokens, builder):
    if len(tokens) != 3:
        raise ValueError(f"Invalid condition: {' '.join(tokens)!r}")

    attr, operator, operand = tokens

    if operator == "=":
        if attr != "team":
            raise ValueError(f"'=' is only supported for team, got {attr!r}")
        return builder.plays_in(operand)

    if operator not in (">=", "<"):
        raise ValueError(f"Unknown operator: {operator!r}")

    try:
        number = int(operand)
    except ValueError:
        raise ValueError(f"Expected a number, got {operand!r}") from None

    if operator == ">=":
        return builder.has_at_least(number, attr)
    return builder.has_fewer_than(number, attr)


def split_tokens(tokens, keyword):
    parts = [[]]
    for token in tokens:
        if token == keyword:
            parts.append([])
        else:
            parts[-1].append(token)
    return parts


def parse_and_group(tokens):
    builder = QueryBuilder()
    for condition in split_tokens(tokens, "and"):
        builder = parse_condition(condition, builder)
    return builder


def parse(query):
    tokens = tokenize(query)
    if not tokens:
        raise ValueError("Empty query")

    groups = [parse_and_group(group) for group in split_tokens(tokens, "or")]
    if len(groups) == 1:
        return groups[0].build()

    return QueryBuilder().one_of(*groups).build()
