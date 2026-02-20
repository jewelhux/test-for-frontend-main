from typing_extensions import Annotated

from pydantic import BaseModel, AfterValidator

from files.utils import validate_string_is_not_empty


class LoginRequestSchema(BaseModel):
    username: Annotated[str, AfterValidator(validate_string_is_not_empty)]
    password: Annotated[str, AfterValidator(validate_string_is_not_empty)]


class RefreshTokenSchema(BaseModel):
    refresh: Annotated[str, AfterValidator(validate_string_is_not_empty)]


class AccessTokenSchema(BaseModel):
    access: Annotated[str, AfterValidator(validate_string_is_not_empty)]


class TokensSchema(RefreshTokenSchema, AccessTokenSchema):
    pass
