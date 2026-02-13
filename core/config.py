from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from dotenv import load_dotenv
from pathlib import Path
import os

load_dotenv()

class Settings(BaseSettings):
    OLLAMA_API_KEY: str = Field(description='Ollama API-KEY to connect the models')
    OLLAMA_URL : str = Field(description='Ollama Connection URL')
    OLLAMA_MODEL: str = Field(description='The name of ollama model')
    MAX_ITERATIONS: int  = Field(description='Limit of iterations for prompt-generating')
    
    model_config = SettingsConfigDict(
        env_file=Path(__file__).parent / '.env',
        env_file_encoding='utf-8',
        extra='ignore'
    )

        
settings = Settings(
    OLLAMA_API_KEY=os.getenv('OLLAMA_API_KEY'),
    OLLAMA_URL=os.getenv('OLLAMA_URL'),
    OLLAMA_MODEL=os.getenv('OLLAMA_MODEL'),
    MAX_ITERATIONS=os.getenv('MAX_ITERATIONS')
    
)
