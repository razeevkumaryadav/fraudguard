#!/bin/bash

# Exit on error
set -e

echo "Starting FraudGuard on Render..."

# Get port from environment (Render provides this)
export PORT=${PORT:-10000}

echo "Port: $PORT"

# Run migrations
echo "Running database migrations..."
python manage.py migrate --noinput

# Collect static files
echo "Collecting static files..."
python manage.py collectstatic --noinput

# Start Gunicorn
echo "Starting Gunicorn server on port $PORT..."
exec gunicorn fraudguard.wsgi:application \
    --bind 0.0.0.0:$PORT \
    --workers 2 \
    --threads 4 \
    --timeout 300 \
    --access-logfile - \
    --error-logfile - \
    --log-level info
