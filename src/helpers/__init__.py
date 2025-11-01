from loguru import logger
import os

# Ensure logs folder exists
os.makedirs("logs", exist_ok=True)

# Remove default logger and set up new ones
logger.remove()

# Console logging
# logger.add(
#     sys.stdout,
#     format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
#     "<level>{level: <8}</level> | "
#     "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
#     "<level>{message}</level>",
#     level="INFO",
# )

# File logging with rotation & compression
logger.add(
    "logs/app.log",
    rotation="1 MB",
    retention="5 days",
    compression="zip",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
    level="INFO",
)
logger.info("Logger has started")
