from uvicorn import run
from files.create_app import create_app

from files.utils import get_logger

logger = get_logger(app="[MAIN]", filename="[MAIN]")

app = create_app

if __name__ == "__main__":
    try:
        run(
            app="main:app",
            reload=True,
            log_level="debug",
            host="0.0.0.0",
            port=8000,
        )
    except KeyboardInterrupt:
        logger.info("Server interrupted by user")
    except Exception as e:
        logger.error(f"Failed to start server: {e}")
    finally:
        logger.info("Server process ended")
