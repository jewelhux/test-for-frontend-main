from .base_error import BaseError


class UserDisabledError(BaseError):
    def __str__(self):
        message = self.message or "User has been disabled"
        return f"Error: {message}"
