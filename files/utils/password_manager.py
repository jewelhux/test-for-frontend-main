import bcrypt
from files.errors import PasswordError, ValidationError

from logging import basicConfig, INFO, getLogger

basicConfig(level=INFO)
logger = getLogger(__name__)


class PasswordManager:
    @staticmethod
    def hash_password(password: str) -> bytes:
        if not isinstance(password, str):
            raise ValidationError("Password must be a string")

        if not len(password.strip()):
            raise ValidationError("Password can't be empty")

        if password.startswith(" "):
            raise ValidationError("Password can't start with space")

        if password.endswith(" "):
            raise ValidationError("Password can't end with space")

        salt = bcrypt.gensalt()
        # error can be here
        password_bytes: bytes = password.encode("utf-8")
        return bcrypt.hashpw(password_bytes, salt)

    @staticmethod
    def validate_password(
        password: str,
        hashed_password: str | bytes,
    ) -> bool:
        if not isinstance(password, str):
            raise ValidationError("Provided password is not valid")

        if not isinstance(hashed_password, (str, bytes)):
            raise ValidationError("Hashed password is not valid")

        # Convert hashed_password to bytes if it's a string
        if isinstance(hashed_password, str):
            hashed_password = hashed_password.encode("utf-8")

        try:
            return bcrypt.checkpw(
                password=password.encode("utf-8"),
                hashed_password=hashed_password,
            )
        except Exception as error:
            logger.error(error)
            raise PasswordError()
