# gunicorn_config.py

# The socket to bind to.
# '0.0.0.0:5000' makes the application accessible from outside the container.
bind = "0.0.0.0:5000"

# The number of worker processes.
# A common recommendation is (2 x $num_cores) + 1.
# Adjust this based on your server's specifications.
workers = 5

# The type of worker to use.
# 'eventlet' is required for Flask-SocketIO.
worker_class = "eventlet"

# The log level.
# Options include 'debug', 'info', 'warning', 'error', 'critical'.
loglevel = "info"

# Where to log access log records.
# '-' means stdout.
accesslog = "-"

# Where to log error log records.
# '-' means stderr.
errorlog = "-"

# The maximum number of simultaneous clients.
# This is a per-worker setting.
worker_connections = 1000

# The number of threads for handling connections.
threads = 2

# Timeout for workers in seconds.
timeout = 120