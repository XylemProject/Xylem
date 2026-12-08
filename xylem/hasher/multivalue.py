"""Multi-value (tuple) results for non-Python backends.

A job that returns several values is written in each language's native shape
(a JS array, a Go multi-return, a Lua multi-return, a Kotlin Pair, a Dart
record, ...). Each harness flattens that shape into an ordered sequence on
the wire, and the Python side decodes it into a list. A cases file writes the
expectation as a JSON list, the same as Python's tester.values_match.

compare() applies a backend's own scalar rule item by item, so every backend
keeps its existing tolerance and strictness for each element. A sequence
never equals a scalar, and lengths must match.
"""


MULTI_TAG = "m:"


def decode_tagged(value: str, decode_one):
    """Decode a reply of the tab-separated tagged protocols (Java, Kotlin, C#,
    Dart, Lua, Ruby, Julia, Elixir, Nim, Perl, PHP, F#).

    A scalar reply is one tagged field (`f:1.5`) and goes to decode_one as
    before. A multi-value reply is `m:<count>` followed by <count> tagged
    fields, all tab-separated: `m:2<TAB>f:2.0<TAB>f:1.5`. No scalar tag is
    `m`, and tagged string bodies escape tabs, so splitting on tab is safe.
    """
    if not value.startswith(MULTI_TAG):
        return decode_one(value)
    fields = value.split("\t")
    try:
        count = int(fields[0][len(MULTI_TAG):])
    except ValueError:
        raise RuntimeError(f"bad multi-value header: {fields[0]!r}")
    items = fields[1:]
    if len(items) != count:
        raise RuntimeError(f"multi-value reply announced {count} items, sent {len(items)}")
    return [decode_one(item) for item in items]


def is_sequence(value) -> bool:
    return isinstance(value, (list, tuple))


def compare(result, expected, scalar_equal) -> bool:
    if is_sequence(result) or is_sequence(expected):
        if not (is_sequence(result) and is_sequence(expected)):
            return False
        if len(result) != len(expected):
            return False
        return all(compare(a, e, scalar_equal) for a, e in zip(result, expected))
    return scalar_equal(result, expected)
