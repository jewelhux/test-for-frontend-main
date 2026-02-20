from .base_error import BaseError


class AlreadyExistsError(BaseError):
    def __str__(self):
        message = self.message or "Credential already exists"
        return f"Error: {message}"
