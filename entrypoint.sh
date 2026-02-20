#!/bin/sh
source .venv/bin/activate

# Create certs directory if it doesn't exist
mkdir -p /app/certs

# Generate JWT keys in the certs directory
openssl genrsa -out /app/certs/jwt-private.pem 2048
openssl rsa -in /app/certs/jwt-private.pem -outform PEM -pubout -out /app/certs/jwt-public.pem

# Run migrations
/app/.venv/bin/python -m alembic upgrade head

# Create superuser
python -m files.scripts.create_root

# Start the application
exec python main.py
