from .base_error import BaseError


class InternalServerError(BaseError):
    def __str__(self):
        message = self.message or "Internal server error"
        return f"Error: {message}"
