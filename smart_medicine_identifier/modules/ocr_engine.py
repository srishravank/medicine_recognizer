import easyocr

# Initialize global reader to avoid reloading model each time
reader = easyocr.Reader(['en'])

def extract_text(image_path: str) -> str:
    # Extract text
    results = reader.readtext(image_path, detail=0)
    
    # Combine all text into single string
    extracted_text = " ".join(results)
    return extracted_text
