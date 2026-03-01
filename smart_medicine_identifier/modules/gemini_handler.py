import google.generativeai as genai
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.config import GEMINI_API_KEY
import logging

logger = logging.getLogger(__name__)

if getattr(genai, "configure", None):
    if GEMINI_API_KEY and GEMINI_API_KEY != "AIzaSyBrzD91hl_-UfeBhhJiZWkTDgF2AveUCm0":
        genai.configure(api_key=GEMINI_API_KEY)
    else:
        logger.warning("GEMINI_API_KEY not found or is default!")

def get_medicine_info(ocr_text: str) -> str:
    if not ocr_text.strip():
        return "Medicine not identified clearly."
        
    model = genai.GenerativeModel("gemini-2.5-flash")
    
    prompt = f"""You are a medical assistant.

Identify the medicine from the following OCR text extracted from a tablet strip:

OCR TEXT:
{ocr_text}

Provide response in this exact format:

Medicine Name:
Composition:
Uses:
Dosage:
Warnings:
Side Effects:

If medicine cannot be identified, say "Medicine not identified clearly."
"""
    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        logger.error(f"API failure: {str(e)}")
        raise Exception(f"API failure: {str(e)}")
