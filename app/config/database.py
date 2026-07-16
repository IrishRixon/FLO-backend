import asyncio
from urllib.parse import urlparse, urlunparse

from dotenv import load_dotenv
import asyncpg
import os

pool = None


def _masked_dsn(dsn: str) -> str:
    try:
        p = urlparse(dsn)
        if p.password:
            netloc = p.netloc.replace(p.password, "***")
            return urlunparse(p._replace(netloc=netloc))
    except Exception:
        pass
    return dsn


async def create_pool() -> asyncpg.Pool | None:
    global pool
    DATABASE_URL = os.getenv("SUPABASE_DB")
    if not DATABASE_URL:
        print("❌ SUPABASE_DB is not set; cannot create connection pool")
        return None

    print(f"ℹ️ Connecting to Supabase Postgres: {_masked_dsn(DATABASE_URL)}")

    last_err: Exception | None = None
    for attempt in range(1, 4):
        try:
            pool = await asyncpg.create_pool(DATABASE_URL, min_size=2, max_size=10, statement_cache_size=0)
            print("✅ Database connection pool created successfully")
            return pool
        except Exception as e:
            last_err = e
            print(
                f"❌ Error creating database pool (attempt {attempt}/3): {e.__class__.__name__}: {e}"
            )
            if attempt < 3:
                backoff = 2 * attempt
                print(f"⏳ Retrying in {backoff}s...")
                await asyncio.sleep(backoff)

    print("❌ Failed to create Supabase connection pool after 3 attempts")
    return None

async def close_pool():
    global pool
    if pool:
        try:
            await pool.close()
        except Exception as e:
            print(f"❌ Error closing pool: {e}")
        finally:
            pool = None
            print("✅ Database connection pool closed")


async def get_pool():
    if pool is None:
        raise RuntimeError("Database pool is not initialized")
    return pool
