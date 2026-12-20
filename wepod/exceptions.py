from __future__ import annotations


class WepodError(Exception):
    pass


class WepodAuthError(WepodError):
    pass


class WepodAPIError(WepodError):

    def __init__(self, status: int, message: str, payload=None):
        super().__init__(f'[{status}] {message}')
        self.status = status
        self.message = message
        self.payload = payload


class WepodRateLimitError(WepodAPIError):
    pass
