from .base_error import BaseError


class NoJwtTokenError(BaseError):
    def __str__(self):
        message = self.message or "JWT token hasn't been provided"
        return f"Error: {message}"


class InvalidJwtTokenError(BaseError):
    def __str__(self):
        message = self.message or "JWT token is not valid"
        return f"Error: {message}"


class InvalidJwtAlgorithmError(BaseError):
    def __str__(self):
        message = self.message or "Invalid jwt algorithm"
        return f"Error: {message}"


class InvalidJwtKeyError(BaseError):
    def __str__(self):
        message = self.message or "Invalid jwt key error"
        return f"Error: {message}"


class ExpiredTokenError(BaseError):
    def __str__(self):
        message = self.message or "Token has been expired"
        return f"Error: {message}"
