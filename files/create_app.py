from typing import Dict, Any

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from files.utils import get_logger
from files.routers.v1_router import router

from files.apps.auth.middleware import JWTMiddleware


logger = get_logger(app="USER", filename="MAIN")

# Security scheme for Swagger UI
security_scheme = HTTPBearer(
    scheme_name="Bearer",
    description="Enter your JWT access token",
    auto_error=False
)


def create_app():
    """
    App initialization
    """
    app = FastAPI(
        title="Test server",
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json",
    )

    # Store original openapi method
    original_openapi = app.openapi

    def custom_openapi() -> Dict[str, Any]:
        """Custom openapi method to add security scheme"""
        if app.openapi_schema:
            return app.openapi_schema
        
        openapi_schema = original_openapi()
        
        # Add security scheme to OpenAPI schema
        openapi_schema["components"] = openapi_schema.get("components", {})
        openapi_schema["components"]["securitySchemes"] = {
            "BearerAuth": {
                "type": "http",
                "scheme": "bearer",
                "description": "Enter your JWT access token. Example: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
            }
        }
        # Add security requirement to all endpoints
        openapi_schema["security"] = [{"BearerAuth": []}]
        
        app.openapi_schema = openapi_schema
        return openapi_schema

    # Override openapi method
    app.openapi = custom_openapi

    app.add_middleware(JWTMiddleware)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(router=router)

    return app
