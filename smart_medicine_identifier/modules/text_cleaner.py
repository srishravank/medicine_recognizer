import re

def clean_text(raw_text: str) -> str:
    if not raw_text:
        return ""
    
    # Convert to lowercase
    text = raw_text.lower()
    
    # Remove special characters
    text = re.sub(r'[^a-z0-9\s]', '', text)
    
    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text
