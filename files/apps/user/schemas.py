from typing import Optional
from typing_extensions import Annotated
from pydantic import BaseModel, AfterValidator, Field

from files.utils import validate_string_is_not_empty


class UserSchema(BaseModel):
    username: Annotated[str, AfterValidator(validate_string_is_not_empty)]
    password: Annotated[Optional[str], AfterValidator(validate_string_is_not_empty)] = (
        Field(default=None)
    )


class UpdatePasswordSchema(BaseModel):
    old_password: Annotated[
        Optional[str], AfterValidator(validate_string_is_not_empty)
    ] = Field(default=None)
    new_password: Annotated[
        Optional[str], AfterValidator(validate_string_is_not_empty)
    ] = Field(default=None)


class RefreshTokenFieldSchema(BaseModel):
    refresh_token: Annotated[str, AfterValidator(validate_string_is_not_empty)]


class TokenDataSchema(RefreshTokenFieldSchema):
    access_token: Annotated[str, AfterValidator(validate_string_is_not_empty)]
    refresh_token: Annotated[str, AfterValidator(validate_string_is_not_empty)]


class UserLoginResponseSchema(BaseModel):
    token_data: TokenDataSchema
    user_data: UserSchema
