import logging
from traceback import format_exc
import inspect
from logging import Logger, getLogger


class LocationAwareLogger:
    """
    Logger wrapper that automatically captures and includes caller location
    (filename, function, line) in log messages.
    """

    def __init__(self, logger: Logger):
        self._logger = logger

    def _get_caller_info(self):
        """Get caller information from the stack."""
        try:
            # Get the call stack
            stack = inspect.stack()

            # Find the actual caller (skip LocationAwareLogger methods)
            for frame_info in stack[2:]:  # Skip current method and wrapper method
                filename = frame_info.filename
                function = frame_info.function
                lineno = frame_info.lineno

                # Skip internal logging and this class methods
                if not filename.endswith("get_logger.py") and not filename.endswith(
                    "<frozen"
                ):
                    return filename, function, lineno

            return "unknown", "unknown", 0
        except Exception:
            return "unknown", "unknown", 0

    def _format_message(
        self,
        msg: str,
        # exception: Exception | None = None,
        *args,
        **kwargs,
    ):
        """Format message with caller location."""

        filename, function, lineno = self._get_caller_info()

        # Extract just the filename without path
        caller_filename = filename.split("/")[-1] if "/" in filename else filename

        # Create location prefix
        location_info = f"{caller_filename}:{function}:{lineno}"

        # Format the original message with args
        if args:
            formatted_msg = msg % args
        else:
            formatted_msg = msg

        if kwargs:
            # Add kwargs to message if provided
            formatted_msg = f"{formatted_msg} | Extra: {kwargs}"

        error_tb = format_exc()
        formatted_tb = "" if "NoneType: None" in error_tb else f"\n{error_tb}"

        return f"{location_info} {formatted_msg}{formatted_tb}"

    def debug(self, msg, *args, **kwargs):
        """Log debug message with caller location."""
        formatted_msg = self._format_message(msg, *args, **kwargs)
        self._logger.debug(formatted_msg)

    def info(self, msg, *args, **kwargs):
        """Log info message with caller location."""
        formatted_msg = self._format_message(msg, *args, **kwargs)
        self._logger.info(formatted_msg)

    def warning(self, msg, *args, **kwargs):
        """Log warning message with caller location."""
        formatted_msg = self._format_message(msg, *args, **kwargs)
        self._logger.warning(formatted_msg)

    def warn(self, msg, *args, **kwargs):
        """Log warn message with caller location."""
        formatted_msg = self._format_message(msg, *args, **kwargs)
        self._logger.warning(formatted_msg)

    def error(self, msg, *args, **kwargs):
        """Log error message with caller location."""
        formatted_msg = self._format_message(msg, *args, **kwargs)
        # self._logger.error(f"\n{DIVIDER}\n{formatted_msg}\n{DIVIDER}")
        self._logger.error(formatted_msg)

    def exception(self, msg, *args, **kwargs):
        """Log exception with caller location."""
        formatted_msg = self._format_message(msg, *args, **kwargs)
        self._logger.exception(formatted_msg)

    def critical(self, msg, *args, **kwargs):
        """Log critical message with caller location."""
        formatted_msg = self._format_message(msg, *args, **kwargs)
        self._logger.critical(formatted_msg)

    def fatal(self, msg, *args, **kwargs):
        """Log fatal message with caller location."""
        formatted_msg = self._format_message(msg, *args, **kwargs)
        self._logger.critical(formatted_msg)

    def log(self, level, msg, *args, **kwargs):
        """Log message at specified level with caller location."""
        formatted_msg = self._format_message(msg, *args, **kwargs)
        self._logger.log(level, formatted_msg)

    def setLevel(self, level):
        """Set logging level."""
        self._logger.setLevel(level)

    def getEffectiveLevel(self):
        """Get effective logging level."""
        return self._logger.getEffectiveLevel()

    def isEnabledFor(self, level):
        """Check if logging is enabled for specified level."""
        return self._logger.isEnabledFor(level)

    def getName(self):
        """Get logger name."""
        return self._logger.name


def get_logger(filename: str, app: str) -> LocationAwareLogger:
    """
    Get a location-aware logger that automatically includes caller location
    in log messages.

    Args:
        filename: The filename this logger is associated with
        app: The application name prefix (default: "AUTH")

    Returns:
        LocationAwareLogger: Logger wrapper that shows where log methods are called
    """
    logger_name = f"{app}"
    base_logger = getLogger(logger_name)

    return LocationAwareLogger(base_logger)
