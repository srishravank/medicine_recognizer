import streamlit as st
import os
import uuid
from PIL import Image

from modules.image_preprocessing import preprocess_image
from modules.ocr_engine import extract_text
from modules.text_cleaner import clean_text
from modules.gemini_handler import get_medicine_info
from modules.response_formatter import format_response
from utils.logger import logger

st.set_page_config(
    page_title="Smart Medicine Identifier",
    page_icon="💊",
    layout="centered"
)

st.title("💊 Smart Medicine Identifier")
st.markdown("Upload a tablet strip image, and we'll extract the text and identify the medicine information.")

# Initialize temp directory for file uploads
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMP_DIR = os.path.join(BASE_DIR, "temp")
if not os.path.exists(TEMP_DIR):
    os.makedirs(TEMP_DIR)

uploaded_file = st.file_uploader("Upload Tablet Strip Image", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Display the uploaded image
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_container_width=True)
    
    if st.button("Identify Medicine"):
        with st.spinner("Processing image..."):
            try:
                # 1. Save uploaded image
                ext = uploaded_file.name.split('.')[-1]
                temp_input_path = os.path.join(TEMP_DIR, f"input_{uuid.uuid4().hex}.{ext}")
                with open(temp_input_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())
                
                logger.info(f"Image saved to {temp_input_path}")
                
                # 2. Preprocess Image
                processed_image_path = preprocess_image(temp_input_path)
                logger.info("Image preprocessing completed")
                
                # 3. Extract Text via OCR
                extracted_text = extract_text(processed_image_path)
                logger.info(f"Extracted raw text: {extracted_text}")
                
                if not extracted_text.strip():
                    st.error("No text detected in the uploaded image. Please try a clearer image.")
                else:
                    # 4. Clean Text
                    cleaned_text = clean_text(extracted_text)
                    logger.info(f"Cleaned text: {cleaned_text}")
                    
                    if not cleaned_text:
                        st.error("Text could not be processed after cleaning.")
                    else:
                        st.info(f"**Extracted Text:** {extracted_text}")
                        # 5. Get Medicine Info from Gemini
                        with st.spinner("Analyzing medicine details using Gemini API..."):
                            raw_gemini_response = get_medicine_info(cleaned_text)
                            logger.info("Received response from Gemini API")
                            
                            # 6. Format and Display Response
                            formatted_data = format_response(raw_gemini_response)
                            
                            if formatted_data.get("Medicine Name", "Not identified") == "Not identified":
                                st.warning("Medicine not identified clearly from the text.")
                            else:
                                st.success("Medicine Identified Successfully!")
                                
                                # Display Result nicely
                                st.subheader(f"{formatted_data.get('Medicine Name', 'Unknown')}")
                                
                                st.markdown("### Composition")
                                st.write(formatted_data.get("Composition", "N/A"))
                                
                                st.markdown("### Uses")
                                st.write(formatted_data.get("Uses", "N/A"))
                                
                                st.markdown("### Dosage")
                                st.write(formatted_data.get("Dosage", "N/A"))
                                
                                st.markdown("### Warnings")
                                st.write(formatted_data.get("Warnings", "N/A"))
                                
                                st.markdown("### Side Effects")
                                st.write(formatted_data.get("Side Effects", "N/A"))
                                
            except Exception as e:
                logger.error(f"Error during processing: {str(e)}")
                st.error(f"An error occurred: {str(e)}")
