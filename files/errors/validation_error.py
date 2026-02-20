from .base_error import BaseError


class ValidationError(BaseError):
    def __str__(self):
        message = self.message or "Not valid"
        return f"Error: {message}"
