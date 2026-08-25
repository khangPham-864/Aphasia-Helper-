from fastapi import status
from openai import (
    APIConnectionError,
    APIError,
    APIStatusError,
    APITimeoutError,
)


class TransformationError(Exception):
    def __init__(self, status_code: int, detail: str):
        super().__init__(detail)
        self.status_code = status_code
        self.detail = detail


def require(condition: bool, status_code: int, detail: str):
    if not condition:
        raise TransformationError(status_code, detail)


def map_exception(e: Exception):
    if isinstance(e, TransformationError):
        return e.status_code, e.detail

    if isinstance(e, APIStatusError):
        return e.status_code, str(e)

    if isinstance(e, APITimeoutError):
        return status.HTTP_504_GATEWAY_TIMEOUT, "The transformation provider timed out."

    if isinstance(e, APIConnectionError):
        return status.HTTP_503_SERVICE_UNAVAILABLE, "The transformation provider could not be reached."

    if isinstance(e, APIError):
        return status.HTTP_502_BAD_GATEWAY, "The transformation provider returned an unusable response."

    return status.HTTP_500_INTERNAL_SERVER_ERROR, "An unexpected error occurred while reshaping the text."
