
"""
config.py — Vigilant Video — App Configuration
Render UI Deployment Configuration
"""

import os


class Config:

    # ── Security ──────────────────────────────────────────────────────

    SECRET_KEY = os.environ.get(
        'SECRET_KEY',
        'dev-secret-key-change-in-production'
    )

    WEBHOOK_SECRET = os.environ.get(
        'WEBHOOK_SECRET',
        'super-secret-webhook-key'
    )

    WEBHOOK_BASE_URL = os.environ.get('WEBHOOK_BASE_URL', '')

    # ── Database ──────────────────────────────────────────────────────
    # Supports SQLite by default and PostgreSQL when DATABASE_URL is set.

    _db_url = os.environ.get(
        'DATABASE_URL',
        'sqlite:///vigilant.db'
    )

    # Convert older Heroku/Neon PostgreSQL URL format.
    if _db_url.startswith('postgres://'):
        _db_url = _db_url.replace(
            'postgres://',
            'postgresql+psycopg2://',
            1
        )

    SQLALCHEMY_DATABASE_URI = _db_url
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Apply PostgreSQL-specific settings only when using PostgreSQL.
    if _db_url.startswith(('postgresql://', 'postgresql+psycopg2://')):

        SQLALCHEMY_ENGINE_OPTIONS = {
            'pool_pre_ping': True,
            'pool_recycle': 300,
            'pool_size': 5,
            'max_overflow': 2,
            'connect_args': {
                'sslmode': 'require'
            }
        }

    else:
        SQLALCHEMY_ENGINE_OPTIONS = {
            'pool_pre_ping': True
        }

    # ── Cloudflare R2 ─────────────────────────────────────────────────

    R2_ACCOUNT_ID = os.environ.get('R2_ACCOUNT_ID')
    R2_ACCESS_KEY = os.environ.get('R2_ACCESS_KEY')
    R2_SECRET_KEY = os.environ.get('R2_SECRET_KEY')

    R2_BUCKET_NAME = os.environ.get(
        'R2_BUCKET_NAME',
        'vigilant-video-bucket'
    )

    # ── Redis ─────────────────────────────────────────────────────────

    REDIS_URL = os.environ.get(
        'REDIS_URL',
        'redis://localhost:6379'
    )

    # ── File Uploads ──────────────────────────────────────────────────

    MAX_CONTENT_LENGTH = 1 * 1024 * 1024  # 1 MB

    MAX_UPLOAD_BYTES = int(
        os.environ.get(
            'MAX_UPLOAD_BYTES',
            5 * 1024 ** 3
        )
    )

    ALLOWED_EXTENSIONS = {
        'mp4',
        'mov',
        'avi',
        'mkv'
    }

    # ── Razorpay Payment Gateway ──────────────────────────────────────

    RAZORPAY_KEY_ID = os.environ.get(
        'RAZORPAY_KEY_ID',
        ''
    )

    RAZORPAY_KEY_SECRET = os.environ.get(
        'RAZORPAY_KEY_SECRET',
        ''
    )

    # ── Session ───────────────────────────────────────────────────────

    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    PERMANENT_SESSION_LIFETIME = 86400


class DevelopmentConfig(Config):

    DEBUG = True

    MAX_CONTENT_LENGTH = 210 * 1024 * 1024  # 210 MB

    WEBHOOK_BASE_URL = os.environ.get(
        'WEBHOOK_BASE_URL',
        'http://127.0.0.1:5000'
    )


class ProductionConfig(Config):

    DEBUG = False

    SESSION_COOKIE_SECURE = True


config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
