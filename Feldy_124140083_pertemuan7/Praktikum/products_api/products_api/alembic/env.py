import os

from alembic import context
from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config

from products_api.models import get_database_url
from products_api.models.meta import Base

config = context.config
setup_logging(config.config_file_name)
target_metadata = Base.metadata


def is_testing():
    """Bernilai True jika Alembic dijalankan memakai testing.ini (oleh pytest)."""
    return os.path.basename(config.config_file_name or '') == 'testing.ini'


def run_migrations_offline():
    """Menjalankan migrasi tanpa koneksi langsung ke database."""
    url = get_database_url()
    context.configure(url=url, target_metadata=target_metadata, literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """Menjalankan migrasi dengan koneksi langsung ke database."""
    settings = get_appsettings(config.config_file_name)
    # Saat pengujian, pakai URL SQLite dari testing.ini agar database
    # PostgreSQL yang asli tidak tersentuh. Selain itu, pakai URL dari .env.
    if not is_testing():
        settings['sqlalchemy.url'] = get_database_url()
    connectable = engine_from_config(settings, prefix='sqlalchemy.')

    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()