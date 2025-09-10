#!/bin/sh

# Exit immediately if a command exits with a non-zero status.
set -e

# Start the Gunicorn server with the specified configuration.
# The format is 'gunicorn <module_name>:<flask_app_variable>'.
# We point it to our python config file for detailed settings.
exec gunicorn --config /app/gunicorn_config.py app:app
