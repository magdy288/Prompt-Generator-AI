from fastapi.middleware.cors import CORSMiddleware  
from fastapi import FastAPI, Request
from loguru import logger
import uvicorn

from core.lifespan import lifespan
from api.routes import ai_router
import core.logger

app = FastAPI(lifespan=lifespan)
app.include_router(ai_router)

# Enable CORS for FastHTML frontend  
app.add_middleware(  
    CORSMiddleware,  
    allow_origins=["*"],  
    allow_credentials=True,  
    allow_methods=["*"],  
    allow_headers=["*"],  
) 

@app.middleware('http')
async def log_requests(request: Request, call_next):
    logger.info(f"{request.method} {request.url}")
    response = await call_next(request)
    logger.info(f"Completed {response.status_code}")
    return response

if __name__ == '__main__':
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level='info')