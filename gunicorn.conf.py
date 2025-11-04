import multiprocessing

# Gunicorn configuration
workers = 2
worker_class = "sync"
worker_connections = 1000
timeout = 300  # 5 minutes timeout for long-running SMTP operations
keepalive = 5
max_requests = 1000
max_requests_jitter = 50