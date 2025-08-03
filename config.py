import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Load environment variables
DISCORD_BOT_TOKEN = os.getenv('DISCORD_BOT_TOKEN')
REDIS_HOST = os.getenv('REDIS_HOST', 'localhost')
REDIS_PORT = int(os.getenv('REDIS_PORT', 6379))
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
ACTIVE_CHANNELS = [1356512767900651630, 1389217602206826556]  # Replace with actual channel IDs

# Path to the knowledge base JSON file
KNOWLEDGE_FILE = 'knowledge.json'

# Logging configuration
LOG_FILE = 'bot.log'