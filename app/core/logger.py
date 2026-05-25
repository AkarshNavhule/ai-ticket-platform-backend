import logging
import os

# Create logs folder if not exists
os.makedirs("logs", exist_ok=True)

# Configure logging
logging.basicConfig(
    level=logging.INFO,

    format="""
%(asctime)s
%(levelname)s
%(message)s
""",

    handlers=[
        logging.FileHandler("logs/app.log"),
        logging.StreamHandler()
    ]
)

# Create logger instance
logger = logging.getLogger(__name__)