# Root Error Class
from typing import Optional
import sys


class BIToolBoxError(Exception):
    """Base Error Class for BIToolBox Class"""

    def __init__(self) -> None:    
        super().__init__(self.message)

    @property
    def message(self):
        return "Invalid action performed"


# Network Branch Error Classes


class NetworkError(BIToolBoxError):
    """Branch Error Class from BIToolBox that deals with errors from the Network Layer"""

    def __init__(self, timeout: Optional[float] = None, socket_error: Optional[int] = None):
        self.timeout_message = "" if timeout is None else f" Timeout of the Action: {timeout}." 
        self.socket_message = "" if socket_error is None else f" - Socket Error of the problem: {socket_error}"
        super().__init__()

    @property
    def message(self):
        return f"{super().message} - The Network Layer blocked the action's execution. {self.timeout_message} {self.socket_message}"


class ConnectionResetBIError(NetworkError):
    """SubClass from NetworkError that deals with Connection Reset Socket Error"""
    def __init__(self, timeout: float, socket_error: int = 10054 if sys.platform == "win32" else 104):
        super().__init__(timeout, socket_error)

    @property
    def message(self):
        return f"{super().message} - The connection was active but the remote server abruptly close the socket without warning."
        

class BrokenPipeBIError(NetworkError):
    """SubClass from NetworkError that deals with writing attempt to a closed service or connection"""
    def __init__(self, timeout: float, socket_error: int = 10058 if sys.platform == "win32" else 32):
        super().__init__(timeout, socket_error)        

    @property
    def message(self):
        return f"{super().message} - Your local socket tried to write data to a connection that has been closed or abandoned."


# HTTP Branch Error Class


class HTTPError(BIToolBoxError):
    """Branch Error Class from BIToolBox that deals with Http Errors"""
    def __init__(self, status_code: int):
        self.status_code = status_code
        super().__init__()

    @property
    def message(self):
        return f"{super().message} - The action performed resulted in a server response. The response's status code is: {self.status_code}"


class AuthError(HTTPError):
    "SubClass from HTTPError Class that deals with Authentication Errors"
    # Maybe should pass the headers in (for later)
    def __init__(self, status_code:int = 401):
        super().__init__(status_code)
        
    @property
    def message(self):
        return f"{super().message} - User could not be authenticated."


class RateLimitError(HTTPError):
    "SubClass from HTTPError Class that deals with too many requests Errors"
    def __init__(self, retry_after: float, status_code: int = 429):
        self.retry_after = retry_after 
        super().__init__(status_code)

    @property
    def message(self):
        return f"{super().message} Too many requests. It is safe to retry after {self.retry_after}."


# Data Branch Error Class (Sub Class for HTTP)


class DataError(HTTPError):
    """Branch Error Class from BIToolBox that deals with Organization/Data Errors"""
    def __init__(self, entity: str, status_code: int):
        self.entity = entity
        super().__init__(status_code)

    @property
    def message(self):
        return f"{super().message} - The entity {self.entity} which this action was applied to was not found or is invalid."


class DashboardNotFoundError(DataError):
    """SubClass from DataError Class that deals with failed attempts to access a dashboard."""
    # This class may be able to see which dashboards are available if any
    pass


if __name__ == "__main__":
    raise AuthError()

    