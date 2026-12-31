import asyncio
import logging
from contextlib import asynccontextmanager

import chromadb
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.api import api_router
from app.config import settings
from app.database import Base, engine

load_dotenv()
logger = logging.getLogger("prepify")


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    retries = 5
    for i in range(retries):
        try:
            client = await chromadb.AsyncHttpClient(
                host=settings.chroma_host,
                port=settings.chroma_port,
                ssl=settings.chroma_ssl,
            )
            collection = await client.get_or_create_collection(settings.chroma_collection)
            app.state.chroma_client = client
            app.state.chroma_collection = collection
            count = await collection.count()
            logger.info("Loaded Chroma collection '%s' (%d documents).", settings.chroma_collection, count)
            break
        except Exception as e:
            if i < retries - 1:
                wait_time = (i + 1) * 3
                logger.warning(
                    "ChromaDB connection failed (attempt %d/%d); retrying in %ds: %s",
                    i + 1,
                    retries,
                    wait_time,
                    e,
                )
                await asyncio.sleep(wait_time)
            else:
                logger.error("Failed to connect to ChromaDB after %d attempts: %s", retries, e)

    yield


app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION,
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials="*" not in settings.CORS_ORIGINS,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api/v1")


@app.get("/", tags=["Health"])
async def root():
    return {
        "status": "healthy",
        "message": f"{settings.APP_NAME} is running",
        "version": settings.APP_VERSION,
    }
