import pytest
import yaml


def test_dump():
    assert yaml.dump(['foo'])


def test_load_no_loader():
    with pytest.raises(TypeError):
        yaml.load("- foo\n")


def test_load_safeloader():
    assert yaml.load("- foo\n", Loader=yaml.SafeLoader)


@pytest.mark.parametrize(
    "raw",
    [
        r'"\U00110000"',
        r'"\U55555555"',
        r'"\U88088800"',
        r'"\U88088800root"',
    ],
)
def test_invalid_unicode_escape_raises_scanner_error(raw):
    with pytest.raises(yaml.scanner.ScannerError, match="invalid Unicode character escape code"):
        yaml.safe_load(raw)


def test_valid_max_unicode_escape():
    assert yaml.safe_load(r'"\U0010FFFF"') == "\U0010FFFF"
