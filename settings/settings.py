from pathlib import Path
from pydantic_settings import BaseSettings
from pydantic import BaseModel


BASE_DIR = Path(__file__).parent.parent


class AuthJWT(BaseModel):
    PRIVATE_KEY_PATH: Path = BASE_DIR / "certs" / "jwt-private.pem"
    PUBLIC_KEY_PATH: Path = BASE_DIR / "certs" / "jwt-public.pem"

    ALGORITHM: str = "RS256"
    ACCESS_TOKEN_EXPIRE_TIME: int = 3000
    REFRESH_TOKEN_EXPIRE_TIME: int = 86400

    ACCESS_TOKEN_TYPE: str = "access"
    REFRESH_TOKEN_TYPE: str = "refresh"

    ACCESS_HEADER: str = "authorization"

    DO_NOT_NEED_JWT_AUTHORIZATION_ROUTES: list[str] = (
        "/api/auth/login",
        "/api/auth/refresh",
        "/api/healthcheck",
        "/docs",
        "/favicon.ico",
        "/openapi.json",
        "/api/v1/openapi.json",
    )


class Settings(BaseSettings):
    BASE_URL: str = "http://localhost:8000"

    DB_HOST: str | None = "localhost"
    DB_PORT: int | None = 5432
    DB_USER: str | None = "postgres"
    DB_PASS: int | None = 5432
    DB_NAME: str | None = "test_task_db"

    auth: AuthJWT = AuthJWT()

    @property
    def database_url(self):
        return f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASS}@{self.DB_HOST}/{self.DB_NAME}"


settings = Settings()
