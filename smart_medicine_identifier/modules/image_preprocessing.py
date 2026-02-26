import cv2
import os
import uuid

def preprocess_image(image_path: str) -> str:
    # Load image using OpenCV
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError(f"Could not read image from {image_path}")
    
    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Apply Gaussian blur
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    
    # Apply adaptive threshold
    thresh = cv2.adaptiveThreshold(
        blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2
    )
    
    # Save processed image
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    output_dir = os.path.join(base_dir, "temp")
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    filename = f"processed_{uuid.uuid4().hex}.png"
    processed_path = os.path.join(output_dir, filename)
    cv2.imwrite(processed_path, thresh)
    
    return processed_path
