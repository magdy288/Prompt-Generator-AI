from contextlib import asynccontextmanager
from fastapi import FastAPI
from loguru import logger

import core.logger

@asynccontextmanager
async def lifespan(app: FastAPI):
    # logger.info("🚀 Starting system...")
    logger.info("🚀 FastAPI startup: Initializing system...")
    logger.info("Graph + Session Controller loaded successfully")
    
    # Initialize DB
    # Connect Redis
    # Load ML models
    # Warmup graph

    yield

    logger.info("🛑 Shutting down system...")

    # Close DB
    # Save states
    # Flush logs
