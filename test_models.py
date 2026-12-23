import pytest
from pydantic import ValidationError

from models import checkerconfig, urlhealthchecker


def test_url(valid_url):
    url_data = urlhealthchecker(url=valid_url)

    assert str(url_data.url).startswith("https://")


def test_invalid_url(invalid_url):
    try:
        urlhealthchecker(url=invalid_url)
        assert False, "Expected a Validation error"
    except ValidationError:
        assert True


def test_checkerconfig():
    config = checkerconfig()
    assert config.timeout_seconds == 10
    assert config.maximum_concurrency == 5


@pytest.mark.parametrize(
    "timeout",
    [0, 61, -1, 100],
)
def test_timeout(timeout):
    with pytest.raises(ValidationError):
        checkerconfig(timeout_seconds=timeout)


@pytest.mark.parametrize("concurrency", [-50, 0, -2, 99])
def test_concurrency(concurrency):
    with pytest.raises(ValidationError):
        checkerconfig(maximum_concurrency=concurrency)
