import discord
from logger import logger

async def set_thinking(channel):
    """Set the bot's 'typing' status to indicate it's processing."""
    try:
        async with channel.typing():
            pass  # This will show typing indicator briefly
        logger.info(f"Set thinking status in channel {channel.id}")
    except Exception as e:
        logger.error(f"Failed to set thinking status: {e}")