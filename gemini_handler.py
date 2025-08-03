import google.generativeai as genai
import requests
from PIL import Image
import io
from config import GEMINI_API_KEY, KNOWLEDGE_FILE
from logger import logger
import json

# Configure the Gemini API
genai.configure(api_key=GEMINI_API_KEY)

# Load the custom knowledge base
try:
    with open(KNOWLEDGE_FILE, 'r') as f:
        knowledge_base = json.load(f)
    logger.info("Knowledge base loaded successfully")
except Exception as e:
    logger.error(f"Failed to load knowledge base: {e}")
    knowledge_base = {}

def process_text(text, history):
    """Process text input using Gemini 2.5 Flash, including message history and knowledge base."""
    try:
        model = genai.GenerativeModel('gemini-2.5-flash')
        prompt = "You are an SAT Tutor. Be helpful, knowledgeable, and encouraging. Use the following knowledge base and conversation history to answer the question.\n\n"
        prompt += "Knowledge Base:\n" + json.dumps(knowledge_base, indent=2) + "\n\n"
        prompt += "Conversation History:\n"
        for msg in history:
            prompt += f"{msg['author']}: {msg['content']}\n"
        prompt += f"User: {text}\nAssistant:"
        
        response = model.generate_content(prompt)
        logger.info("Processed text with Gemini 2.5 Flash")
        return response.text
    except Exception as e:
        logger.error(f"Gemini text processing failed: {e}")
        return "Sorry, I encountered an error while processing your request."

def process_image(image_url, text, history):
    """Process image and text using Gemini 2.5 Flash."""
    try:
        model = genai.GenerativeModel('gemini-2.5-flash')
        # Download the image from the URL
        response = requests.get(image_url)
        response.raise_for_status()  # Raise an error for bad responses
        image = Image.open(io.BytesIO(response.content))
        
        prompt = "You are an SAT Tutor. Be helpful, knowledgeable, and encouraging. Use the provided image, knowledge base, and conversation history to answer the question.\n\n"
        prompt += "Knowledge Base:\n" + json.dumps(knowledge_base, indent=2) + "\n\n"
        prompt += "Conversation History:\n"
        for msg in history:
            prompt += f"{msg['author']}: {msg['content']}\n"
        prompt += f"User: {text}\nAssistant:"
        
        # Pass the prompt and image to the model
        prompt+="Response should be under 2000 characters."
        response = model.generate_content([prompt, image])
        logger.info("Processed image and text with Gemini 2.5 Flash")
        return response.text
    except Exception as e:
        logger.error(f"Gemini image processing failed: {e}")
        return "Sorry, I encountered an error while processing your image."