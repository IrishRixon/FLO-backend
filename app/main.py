
from dotenv import load_dotenv
load_dotenv()
from app.config.database import create_pool, close_pool
from contextlib import asynccontextmanager
from app.api import routing
from fastapi import FastAPI


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        pool = await create_pool()
        if pool:
            app.state.pool = pool
            print("✅ Supabase connection pool ready")
        else:
            print("❌ Failed to create Supabase connection pool on startup")
        yield
    except Exception as e:
        print(f"❌ Error during startup: {e}")
    finally:
        await close_pool()

app = routing(FastAPI(lifespan=lifespan))

