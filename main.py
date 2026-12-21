from pydantic import HttpUrl, ValidationError

from models import checkerconfig, checkResult, urlhealthchecker


def main():
    url_data = urlhealthchecker(url=HttpUrl("https://example.com"))

    result = checkResult(
        url=HttpUrl("https://example.com"), status_code=200, is_online=True
    )
    timeout = checkerconfig(timeout_seconds=15, maximum_concurrency=10)

    print(url_data, result, timeout)

    try:
        url = urlhealthchecker(url=HttpUrl("http--a@123"))
        timeout = checkerconfig(timeout_seconds=150, maximum_concurrency=110)
        print(url, timeout)
    except ValidationError as error:
        print(ValidationError)
        print(error)


if __name__ == "__main__":
    main()
