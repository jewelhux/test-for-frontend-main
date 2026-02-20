#!/bin/sh
set -e

BACKEND_URL="${BACKEND_URL:-http://localhost:8000}"
export BACKEND_URL

envsubst '${BACKEND_URL}' < /usr/share/nginx/html/env-config.template.js > /usr/share/nginx/html/env-config.js

exec nginx -g 'daemon off;'
