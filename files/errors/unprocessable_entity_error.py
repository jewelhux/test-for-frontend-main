from .base_error import BaseError


class UnprocessableEntityError(BaseError):
    def __str__(self):
        message = self.message or "Unprocessable entity"
        return f"Error: {message}"
