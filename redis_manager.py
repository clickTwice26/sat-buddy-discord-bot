import redis
import json
from config import REDIS_HOST, REDIS_PORT
from logger import logger

redis_client = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=0)

def store_message(channel_id, message):
    """Store a message in Redis for a specific channel, keeping only the last 4 messages."""
    try:
        message_data = {
            'author': message.author.name,
            'content': message.content,
            'timestamp': str(message.created_at)
        }
        redis_client.lpush(f"channel:{channel_id}", json.dumps(message_data))
        redis_client.ltrim(f"channel:{channel_id}", 0, 3)  # Keep only the last 4 messages
        logger.info(f"Stored message in channel {channel_id}")
    except Exception as e:
        logger.error(f"Failed to store message in Redis: {e}")

def get_message_history(channel_id):
    """Retrieve the last 4 messages from Redis for a specific channel."""
    try:
        messages = redis_client.lrange(f"channel:{channel_id}", 0, 3)
        logger.info(f"Retrieved history for channel {channel_id}")
        return [json.loads(msg) for msg in messages]
    except Exception as e:
        logger.error(f"Failed to retrieve message history: {e}")
        return []