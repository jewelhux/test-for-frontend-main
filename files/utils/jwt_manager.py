from typing import Any

from jwt import (
    encode,
    decode,
    InvalidTokenError,
    InvalidKeyError,
    InvalidAlgorithmError,
)

from files.errors import (
    ValidationError,
    InvalidJwtAlgorithmError,
    InvalidJwtKeyError,
)
from settings import settings
from files.utils.get_logger import get_logger


logger = get_logger("JWT_MANAGER", "USER")


class JwtManager:
    """
    Encodes and decodes JWT tokens according to provided data
    """

    private_key: str = settings.auth.PRIVATE_KEY_PATH.read_text()
    public_key: str = settings.auth.PUBLIC_KEY_PATH.read_text()
    algorithm: str = settings.auth.ALGORITHM

    @classmethod
    def encode_jwt(cls, payload: dict[str, Any]) -> str:
        logger.info("Encoding tokens...")

        if not isinstance(payload, dict):
            logger.error("Payload must be dict type")
            raise ValidationError("Payload must be dict type")

        if len(payload) == 0:
            logger.error("Payload must contain at least 1 item")
            raise ValidationError("Payload must contain at least 1 item")

        encoded = encode(payload, cls.private_key, algorithm=cls.algorithm)

        logger.info("Token has been encoded")
        return encoded

    @classmethod
    def decode_jwt(
        cls,
        token: str,
    ) -> dict[str, Any]:
        logger.info("Decoding tokens...")

        if not isinstance(token, str):
            logger.error("Token must be string")
            raise ValidationError("Token must be string")

        parts = token.split(".")
        if len(parts) != 3:
            logger.error("JWT token should have exactly three parts separated by dots")
            raise ValidationError(
                "JWT token should have exactly three parts separated by dots"
            )

        try:
            decoded = decode(
                token,
                cls.public_key,
                algorithms=[
                    cls.algorithm,
                ],
            )

        except InvalidKeyError as error:
            logger.error(error)
            raise InvalidJwtKeyError()

        except InvalidAlgorithmError as error:
            logger.error(error)
            raise InvalidJwtAlgorithmError()

        except InvalidTokenError as error:
            logger.error(error)
            raise ValidationError("Invalid JWT token")

        logger.info("Token has been decoded")
        return decoded
