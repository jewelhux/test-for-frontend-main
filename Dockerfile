# Stage 1: Build Environment
FROM python:3.12-alpine3.19 AS builder

WORKDIR /app

# Install build dependencies required for packages like aiokafka (C extensions)
RUN apk add --no-cache \
    gcc \
    musl-dev \
    python3-dev \
    libc6-compat \
    zlib-dev \
    openssl

# Copy requirements and install dependencies into a virtual environment
COPY requirements.txt .
RUN python -m venv .venv && \
    . .venv/bin/activate && \
    pip install --no-cache-dir -r requirements.txt

# Copy application code (after dependencies to leverage Docker layer caching)
COPY . .

# Stage 2: Runtime Environment
FROM python:3.12-alpine3.19 AS runtime

WORKDIR /app

# Install openssl for JWT key generation in entrypoint
RUN apk add --no-cache openssl

# Set environment variables
ENV PATH="/app/.venv/bin:$PATH" \
    PYTHONUNBUFFERED=1

# Copy the virtual environment and application code from the builder stage
COPY --from=builder /app .

# Ensure entrypoint.sh is executable (in case it wasn't set in the source)
RUN chmod +x entrypoint.sh

# Expose the application port
EXPOSE 8000

# Set the entrypoint
ENTRYPOINT ["./entrypoint.sh"]