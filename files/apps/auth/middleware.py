from logging import getLogger

# from jwt import InvalidSignatureError, ExpiredSignatureError, DecodeError

from fastapi import Request, status
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from files.errors.jwt_token_errors import ExpiredTokenError
from sqlalchemy.exc import IntegrityError, NoResultFound

from files.apps.auth.services import VerifyUserService
from settings import settings
from files.errors import (
    NoJwtTokenError,
    ValidationError,
    UnprocessableEntityError,
    PasswordError,
)

logger = getLogger("common.base_logger")


class JWTMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, dispatch=None):
        super().__init__(app, dispatch)

    async def dispatch(self, request: Request, call_next):
        try:
            path = request.scope.get("path")
            if (
                path and path in settings.auth.DO_NOT_NEED_JWT_AUTHORIZATION_ROUTES
            ) or request.method == "OPTIONS":
                response = await call_next(request)

                return response

            user = await VerifyUserService.verify_user_access_token(request)
            request.state.username = user.username

            response = await call_next(request)

            return response
        except NoJwtTokenError as error:
            logger.error(str(error))

            return JSONResponse(
                status_code=status.HTTP_401_UNAUTHORIZED,
                content={
                    "error": "'Authorization' header has not been provided or not valid"
                },
            )
        except ValidationError as error:
            str_error = str(error)
            logger.error(str_error)

            return JSONResponse(
                content={"error": str_error},
                status_code=status.HTTP_400_BAD_REQUEST,
            )

        except ExpiredTokenError as error:
            # print(5)
            logger.error(str(error))

            return JSONResponse(
                content={"error": "Token has been expired."},
                status_code=status.HTTP_403_FORBIDDEN,
            )

        # Handling db errors
        except NoResultFound as error:
            # If required data does ton exist(override to custom exception to avoid layers bounding
            logger.error(str(error))
            return JSONResponse(
                content={"error": "Data does not exist"},
                status_code=status.HTTP_404_NOT_FOUND,
            )

        except IntegrityError as error:
            # print(8)
            logger.error(str(error))
            if "UniqueViolationError" in str(error.orig):
                return JSONResponse(
                    content={"error": "Inserted data must be unique"},
                    status_code=status.HTTP_409_CONFLICT,
                )
            if "ForeignKeyViolationError" in str(error.orig):
                return JSONResponse(
                    content={
                        "error": "Row with foreign key you trying to insert does not exist"
                    },
                    status_code=status.HTTP_409_CONFLICT,
                )

            return JSONResponse(
                content={"error": "Internal server error"},
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

        except PasswordError as error:
            # print(10)
            str_error = str(error)
            logger.error(str_error)
            return JSONResponse(
                content={"error": str_error}, status_code=status.HTTP_401_UNAUTHORIZED
            )

        except UnprocessableEntityError as error:
            # print(11)
            str_error = str(error)
            logger.error(str_error)
            return JSONResponse(
                content={"error": "Incoming data is not valid"},
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            )

        except Exception as error:
            str_error = str(error)
            logger.error(str_error)
            return JSONResponse(
                content={"error": str_error},
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
