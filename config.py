import os

class Config:
    SECRET_KEY = os.urandom(24).hex()
    MAX_CONTENT_LENGTH = 10 * 1024 * 1024  # 10MB
    MAX_ENTRIES = 1000
    TIMEOUT = 15
    SMTP_TIMEOUT = 8
    BATCH_SIZE = 10  # Emails to process per batch
    THREADS = 3  # Concurrent SMTP tests