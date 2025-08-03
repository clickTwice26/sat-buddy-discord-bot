from discord_events import bot
from config import DISCORD_BOT_TOKEN
from logger import logger
import sys

def print_startup_info():
    """Print startup information to terminal"""
    print("=" * 60)
    print("🤖 SAT Buddy Discord Bot Starting Up")
    print("=" * 60)
    print(f"📋 Bot Status: Initializing...")
    print(f"🔑 Token Status: {'✅ Loaded' if DISCORD_BOT_TOKEN else '❌ Missing'}")
    print(f"📁 Working Directory: {sys.path[0]}")
    print("=" * 60)

if __name__ == "__main__":
    print_startup_info()
    
    if not DISCORD_BOT_TOKEN:
        print("❌ ERROR: DISCORD_BOT_TOKEN is not set!")
        print("📝 Please check your .env file and ensure DISCORD_BOT_TOKEN is configured.")
        logger.error("DISCORD_BOT_TOKEN missing")
        exit(1)
    
    try:
        print("🚀 Starting bot connection...")
        logger.info("Bot starting")
        bot.run(DISCORD_BOT_TOKEN)
    except KeyboardInterrupt:
        print("\n⏹️  Bot stopped by user (Ctrl+C)")
        logger.info("Bot stopped by user")
    except Exception as e:
        print(f"💥 CRITICAL ERROR: Bot failed to start - {str(e)}")
        logger.error(f"Bot startup failed: {str(e)}")
        sys.exit(1)