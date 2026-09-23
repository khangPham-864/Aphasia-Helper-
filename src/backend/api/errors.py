from fastapi import status


class TransformationError(Exception):
    def __init__(self, status_code: int, detail: str):
        super().__init__(detail)
        self.status_code = status_code
        self.detail = detail


def require(condition: bool, status_code: int, detail: str):
    if not condition:
        raise TransformationError(status_code, detail)


def _is_timeout(e: Exception) -> bool:
    name = type(e).__name__
    if name in {"APITimeoutError", "TimeoutException", "ReadTimeout", "ConnectTimeout", "TimeoutError"}:
        return True
    message = str(e).lower()
    return "timeout" in message or "timed out" in message


def _is_connection_failure(e: Exception) -> bool:
    name = type(e).__name__
    if name in {"APIConnectionError", "ConnectError", "ConnectTimeout"}:
        return True
    message = str(e).lower()
    return "connect" in message or "unreachable" in message


def _genai_api_error_type():
    try:
        from google.genai import errors as genai_errors
    except ImportError:
        return None
    return getattr(genai_errors, "APIError", None)


def map_exception(e: Exception):
    if isinstance(e, TransformationError):
        return e.status_code, e.detail

    if _is_timeout(e):
        return status.HTTP_504_GATEWAY_TIMEOUT, "The transformation provider timed out."

    if _is_connection_failure(e):
        return status.HTTP_503_SERVICE_UNAVAILABLE, "The transformation provider could not be reached."

    api_error_type = _genai_api_error_type()
    if api_error_type is not None and isinstance(e, api_error_type):
        return status.HTTP_503_SERVICE_UNAVAILABLE, "The transformation provider returned an unusable response."

    return status.HTTP_500_INTERNAL_SERVER_ERROR, "An unexpected error occurred while reshaping the text."
