# Smart Medicine Identifier

Smart Medicine Identifier is a Python system that accepts an uploaded tablet strip image, extracts text using OCR, sends the extracted text to the Gemini API, and returns clear, structured medicine information. It avoids using a local database by leveraging Gemini's vast medical knowledge.

## High-Level Architecture
1. **Frontend**: Streamlit
2. **Image Preprocessing**: OpenCV (Grayscale, Blur, Threshold)
3. **OCR Engine**: EasyOCR
4. **LLM**: Gemini 1.5 Flash (via Google Generative AI SDK)

## Setup Instructions

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Copy the `.env.example` or update the `.env` file with your API key:
   ```env
   GEMINI_API_KEY=your_google_gemini_api_key_here
   ```

3. Run the application:
   ```bash
   streamlit run main.py
   ```
