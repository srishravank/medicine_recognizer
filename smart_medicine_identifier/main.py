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


# Page configuration
st.set_page_config(
    page_title="AI Medicine Identifier",
    page_icon="💊",
    layout="wide"
)
st.markdown("""
<style>

/* GLOBAL BACKGROUND */
html, body, [data-testid="stAppViewContainer"] {
    background-color: #f5f7fb !important;
}

/* MAIN CONTENT WIDTH */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* HEADINGS */
h1{
    font-size:48px !important;
    font-weight:800 !important;
    color:#0f172a !important;
}

h3{
    font-size:30px !important;
    font-weight:700 !important;
    color:#0f172a !important;
}

/* TEXT */
p, li {
    font-size:18px;
    color:#374151;
}

/* MAIN SECTION CARD */
.section-card{
    background:white;
    padding:40px;
    border-radius:16px;
    border:1px solid #e5e7eb;
    box-shadow:0 8px 25px rgba(0,0,0,0.08);
    margin-top:25px;
}
/* PROBLEM BOX */
.problem-box{
    border-left:6px solid #ef4444;
    background:#fff7f7;
}

/* SOLUTION BOX */
.solution-box{
    border-left:6px solid #10b981;
    background:#f6fffa;
}

/* UPLOAD BOX */
.upload-box{
    border:2px dashed #2563eb;
    padding:40px;
    border-radius:12px;
    background:#f8fbff;
    text-align:center;
}

/* FILE UPLOADER */
[data-testid="stFileUploader"]{
    border:none;
}

/* RESULT CARD */
.result-card{
    background:white;
    padding:30px;
    border-radius:12px;
    margin-top:25px;
    border:1px solid #e5e7eb;
    box-shadow:0 6px 20px rgba(0,0,0,0.08);
}

/* MEDICINE NAME */
.medicine-name{
    font-size:40px;
    font-weight:800;
    color:#2563eb;
}

/* BUTTON */
.stButton>button{
    background:#2563eb;
    color:white;
    font-size:18px;
    border-radius:10px;
    padding:12px 25px;
}

/* SIDEBAR */
section[data-testid="stSidebar"]{
    background:white !important;
}

section[data-testid="stSidebar"] *{
    color:black !important;
}

</style>
""", unsafe_allow_html=True)


# Sidebar
st.sidebar.markdown("## 🏥 Healthcare Problem")

st.sidebar.markdown(
"""
### Problem

• Many people cannot identify medicines  
• Elderly patients mix tablets  
• Rural patients receive medicines without clear labels  
• Fake medicines are common  

---

### Solution – AI Medicine Identifier

Our AI system:

• Identifies medicines from an image  
• Shows composition  
• Shows dosage instructions  
• Warns about misuse  
• Helps detect counterfeit medicines  
"""
)

# Main Title
st.markdown("""
<h1 style='text-align:center;font-size:48px;font-weight:800'>
💊 AI Medicine Identifier
</h1>

<p style='text-align:center;font-size:20px;color:#6b7280'>
Upload a medicine strip and instantly get composition,
dosage, warnings, and safety insights powered by AI.
</p>
""", unsafe_allow_html=True)
st.markdown('<div class="section-card problem-box">', unsafe_allow_html=True)

st.markdown("### 🚨 Healthcare Problem")

st.markdown("""
• Many people cannot identify medicines  
• Elderly patients mix tablets  
• Rural patients receive medicines without clear labels  
• Fake medicines are common
""")

st.markdown('</div>', unsafe_allow_html=True)

# Initialize temp directory for file uploads
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMP_DIR = os.path.join(BASE_DIR, "temp")

if not os.path.exists(TEMP_DIR):
    os.makedirs(TEMP_DIR)


# Centered Upload Section
st.markdown('<div class="section-card upload-box">', unsafe_allow_html=True)

st.markdown("### 📤 Upload Medicine Strip Image")

upload_col1, upload_col2, upload_col3 = st.columns([1,2,1])

with upload_col2:
    uploaded_file = st.file_uploader(
        "",
        type=["jpg","jpeg","png"],
        help="Upload a clear image of the medicine strip"
    )

st.markdown('</div>', unsafe_allow_html=True)

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    col1, col2, col3 = st.columns([1,2,1])

    with col2:
        st.image(image, caption="Uploaded Medicine Strip", width=500)

    # SECTION DIVIDER
    st.markdown("---")

    if st.button("🔍 Identify Medicine"):
    

         with st.spinner("Processing image..."):

            try:

                # Save uploaded image
                ext = uploaded_file.name.split('.')[-1]

                temp_input_path = os.path.join(
                    TEMP_DIR,
                    f"input_{uuid.uuid4().hex}.{ext}"
                )

                with open(temp_input_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())

                logger.info(f"Image saved to {temp_input_path}")


                # Preprocess Image
                processed_image_path = preprocess_image(temp_input_path)

                logger.info("Image preprocessing completed")


                # Extract Text via OCR
                extracted_text = extract_text(processed_image_path)

                logger.info(f"Extracted raw text: {extracted_text}")


                if not extracted_text.strip():

                    st.error("No text detected in the uploaded image. Please try a clearer image.")

                else:

                    # Clean Text
                    cleaned_text = clean_text(extracted_text)

                    logger.info(f"Cleaned text: {cleaned_text}")

                    if not cleaned_text:

                        st.error("Text could not be processed after cleaning.")

                    else:

                        st.info(f"**Extracted Text:** {extracted_text}")


                        # Gemini Processing
                        with st.spinner("Analyzing medicine details using Gemini AI..."):

                            raw_gemini_response = get_medicine_info(cleaned_text)

                            logger.info("Received response from Gemini API")


                            # Format Response
                            formatted_data = format_response(raw_gemini_response)


                            if formatted_data.get("Medicine Name", "Not identified") == "Not identified":

                                st.warning("Medicine not identified clearly from the text.")

                            else:

                                st.success("Medicine Identified Successfully!")


                                st.markdown("### 💊 Medicine Name")

                                st.markdown(
                                f"""
                                <div class="result-card">
                                <p class="medicine-name">{formatted_data.get("Medicine Name","Unknown")}</p>
                                </div>
                                """,
                                unsafe_allow_html=True
                                )


                                st.markdown(
                                f"""
                                <div class="result-card">
                                <h3>🧪 Composition</h3>
                                <ul>
                                <li>{formatted_data.get("Composition","N/A")}</li>
                                </ul>
                                </div>
                                """,
                                unsafe_allow_html=True
                                )

                                st.markdown(
                                f"""
                                <div class="result-card">
                                <h3>💡 Uses</h3>
                                <ul>
                                <li>{formatted_data.get("Uses","N/A")}</li>
                                </ul>
                                </div>
                                """,
                                unsafe_allow_html=True
                                )

                                st.markdown(
                                f"""
                                <div class="result-card">
                                <h3>💊 Dosage</h3>
                                <ul>
                                <li>{formatted_data.get("Dosage","N/A")}</li>
                                </ul>
                                </div>
                                """,
                                unsafe_allow_html=True
                                )


                                st.markdown(
                                f"""
                                <div class="result-card">
                                <h3>⚠️ Warnings</h3>
                                <ul>
                                <li>{formatted_data.get("Warnings","N/A")}</li>
                                </ul>
                                </div>
                                """,
                                unsafe_allow_html=True
                                )


                                st.markdown(
                                f"""
                                <div class="result-card">
                                <h3>🤒 Side Effects</h3>
                                <ul>
                                <li>{formatted_data.get("Side Effects","N/A")}</li>
                                </ul>
                                </div>
                                """,
                                unsafe_allow_html=True
                                )


            except Exception as e:

                logger.error(f"Error during processing: {str(e)}")

                st.error(f"An error occurred: {str(e)}")
