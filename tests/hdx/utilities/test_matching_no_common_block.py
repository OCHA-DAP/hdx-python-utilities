"""AI-assisted regression for text loss when no matching block qualifies."""

import pytest

from hdx.utilities.matching import get_matching_then_nonmatching_text


@pytest.mark.parametrize("separator", ["", "\n\n"])
def test_preserves_both_texts_without_qualifying_match(separator: str) -> None:
    texts = [
        "Apples grow in the northern orchard.",
        "Buses depart every evening from town.",
    ]

    result = get_matching_then_nonmatching_text(texts, separator=separator)

    assert result == texts[0] + separator + texts[1]
