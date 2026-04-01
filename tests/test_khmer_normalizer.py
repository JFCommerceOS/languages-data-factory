from core.text.khmer_normalizer import khmer_ratio, normalize_khmer_text


def test_normalize_khmer_text() -> None:
    assert normalize_khmer_text("  សួស្តី   សួស្តី  ") == "សួស្តី សួស្តី"


def test_khmer_ratio() -> None:
    assert khmer_ratio("សួស្តី") > 0.5
    assert khmer_ratio("hello") == 0.0
