from discord.ext import commands
from config import ACTIVE_CHANNELS
from gemini_handler import process_text, process_image
from redis_manager import store_message, get_message_history
from chat_handler import is_question
from bot_status import set_thinking
from logger import logger
import discord

intents = discord.Intents.default()
intents.message_content = True  # Enable access to message content

bot = commands.Bot(command_prefix=None, intents=intents)  # No prefix

@bot.event
async def on_ready():
    """Log when the bot is ready."""
    print(f"✅ Bot successfully logged in as: {bot.user}")
    print(f"🆔 Bot ID: {bot.user.id}")
    print(f"🔗 Bot is connected to {len(bot.guilds)} guild(s)")
    print(f"📺 Active channels: {ACTIVE_CHANNELS}")
    print("🎯 Bot is ready to respond to messages!")
    print("=" * 60)
    logger.info(f"Bot ready: {bot.user}")

@bot.event
async def on_message(message):
    """Handle incoming messages in active channels."""
    try:
        # Skip if not in active channels or is bot message
        if message.channel.id not in ACTIVE_CHANNELS:
            return
        
        if message.author.bot:
            return
            
        print(f"\n📨 NEW MESSAGE in #{message.channel.name} ({message.channel.id})")
        print(f"👤 From: {message.author.display_name} (@{message.author.name})")
        print(f"💬 Content: {message.content[:100]}{'...' if len(message.content) > 100 else ''}")
        
        if message.attachments:
            print(f"📎 Attachments: {len(message.attachments)} file(s)")
            for i, attachment in enumerate(message.attachments):
                print(f"   {i+1}. {attachment.filename} ({attachment.content_type})")
        
        logger.info(f"Message from {message.author.name} in {message.channel.id}")
        
        # Set thinking animation
        print("💭 Setting typing indicator...")
        await set_thinking(message.channel)
        
        # Store the message in Redis
        print("💾 Storing message in Redis...")
        try:
            store_message(message.channel.id, message)
            print("✅ Message stored successfully")
        except Exception as e:
            print(f"❌ Redis storage failed: {str(e)}")
        
        # Get message history
        print("📜 Retrieving message history...")
        try:
            history = get_message_history(message.channel.id)
            print(f"📋 Retrieved {len(history) if history else 0} previous messages")
        except Exception as e:
            print(f"❌ History retrieval failed: {str(e)}")
            history = []
        
        # Process message based on content type
        if message.attachments:
            print("🖼️  Processing image message...")
            try:
                image_url = message.attachments[0].url
                print(f"🔗 Image URL: {image_url}")
                response = process_image(image_url, message.content, history)
                print(f"✅ Image processed successfully")
            except Exception as e:
                print(f"❌ Image processing failed: {str(e)}")
                response = "Sorry, I couldn't process that image. Please try again."
        else:
            print("📝 Processing text message...")
            # Check if the message is a question or SAT-related query
            if is_question(message.content):
                print("❓ Detected as question/SAT-related content")
                try:
                    response = process_text(message.content, history)
                    print(f"✅ Text processed successfully")
                except Exception as e:
                    print(f"❌ Text processing failed: {str(e)}")
                    response = "Sorry, I encountered an error processing your question. Please try again."
            else:
                print("🚫 Message ignored - not a question or SAT-related")
                return
        
        # Send the response
        print(f"📤 Sending response ({len(response)} characters)...")
        
        # Handle long responses - prefer concise single messages
        if len(response) > 2000:
            print(f"⚠️  Response too long ({len(response)} chars)")
            print("🎯 Requesting shorter, more focused response...")
            
            # Request a more concise response from the AI instead of splitting
            try:
                # This would need to be implemented in your AI processing functions
                # For now, we'll send a message asking for clarification
                await message.reply("That's a complex topic! Could you ask a more specific question so I can give you a focused, helpful answer?")
                print(f"✅ Sent clarification request to {message.author.display_name}")
                logger.info(f"Requested more specific question from {message.author.name}")
            except Exception as e:
                print(f"❌ Failed to send clarification request: {str(e)}")
                logger.error(f"Clarification request failed: {str(e)}")
        else:
            # Response is appropriately sized, send normally
            try:
                await message.reply(response)
                print(f"✅ Response sent successfully to {message.author.display_name}")
                print(f"📝 Response preview: {response[:100]}{'...' if len(response) > 100 else ''}")
                logger.info(f"Replied to {message.author.name}")
            except Exception as e:
                print(f"❌ Failed to send response: {str(e)}")
                logger.error(f"Reply failed: {str(e)}")
                
                # Try to send a simplified error message
                try:
                    await message.reply("Sorry, I encountered an error. Please try asking your question again.")
                except:
                    print("❌ Could not send error message either")
        
        print("-" * 60)
        
    except Exception as e:
        print(f"💥 CRITICAL ERROR in message handler: {str(e)}")
        print(f"📍 Error occurred while processing message from {message.author.name}")
        logger.error(f"Message handler error: {str(e)}")
        
        # Try to send error message to user
        try:
            await message.reply("Sorry, I encountered an unexpected error. Please try again later.")
        except:
            print("❌ Could not even send error message to user")

@bot.event
async def on_error(event, *args, **kwargs):
    """Handle bot errors"""
    import traceback
    print(f"💥 BOT ERROR in event '{event}':")
    print(f"📍 Error details: {traceback.format_exc()}")
    logger.error(f"Bot error in {event}: {traceback.format_exc()}")

@bot.event
async def on_command_error(ctx, error):
    """Handle command errors"""
    print(f"💥 COMMAND ERROR: {str(error)}")
    print(f"📍 Command: {ctx.command}")
    print(f"👤 User: {ctx.author}")
    logger.error(f"Command error: {str(error)}")

@bot.event
async def on_disconnect():
    """Handle bot disconnect"""
    print("🔌 Bot disconnected from Discord")
    logger.info("Bot disconnected")

@bot.event
async def on_resumed():
    """Handle bot reconnection"""
    print("🔄 Bot reconnected to Discord")
    logger.info("Bot reconnected")