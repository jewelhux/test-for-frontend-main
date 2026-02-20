from .base_error import BaseError


class AuthError(BaseError):
    def __str__(self):
        message = self.message or "Not authorized"
        return f"Error: {message}"
