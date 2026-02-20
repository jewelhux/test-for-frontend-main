from .base_error import BaseError


class DoesNotExistError(BaseError):
    def __str__(self):
        message = self.message or "Does not exist"
        return f"Error: {message}"
