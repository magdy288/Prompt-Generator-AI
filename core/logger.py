from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, DirectoryPath
from dotenv import load_dotenv
from loguru import logger
from pathlib import Path
import os, sys

load_dotenv()


class LoggerSettings(BaseSettings):
    
    model_config = SettingsConfigDict(
        env_file=Path(__file__).parent / '.env',
        env_file_encoding='utf-8',
        extra='ignore'
    )
    log_level: str = Field(description='For type of log-level in loguru settings')
    log_path: DirectoryPath = Field(..., description='Log file path for saving the logging for app')
    log_file_name: str = Field(description='Log file name')

logger_settings = LoggerSettings(
    log_level=os.getenv('LOG_LEVEL'),
    log_path=os.getenv('LOG_PATH'),
    log_file_name=os.getenv('LOG_FILE_NAME'))

LOG_DIR = Path(logger_settings.log_path)
LOG_DIR.mkdir(exist_ok=True)

def setup_logger():
    logger.remove() # Remove default logger
    
    # Console logger
    logger.add(
        sys.stdout,
        level=logger_settings.log_level,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
               "<level>{level}</level> | "
               "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
               "<level>{message}</level>"
    )
    
    # File logger — rotating daily, zipped, kept 7 days
    logger.add(
        LOG_DIR / logger_settings.log_file_name,
        level='DEBUG', # Change
        format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {name}:{function}:{line} - {message}",
        rotation='10 MB',
        retention='7 days',
        enqueue=True, # multiprocessing safe
        backtrace=True,
        diagnose=True
    )
    
    logger.info("✅ Logger initialized successfully")

setup_logger()