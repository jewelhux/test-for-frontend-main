from .base_error import BaseError


class PasswordError(BaseError):
    def __str__(self):
        message = self.message or "Password is not valid"
        return f"Error: {message}"
