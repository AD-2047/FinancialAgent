import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv()

def get_gemini_llm(temperature=0.7, model="gemini-2.5-flash"):
    """
    Initialize and return Gemini LLM
    
    Args:
        temperature: Controls randomness (0.0 = deterministic, 1.0 = creative)
        model: Gemini model to use
    
    Returns:
        ChatGoogleGenerativeAI instance
    """
    google_api_key = os.getenv("GOOGLE_API_KEY")
    
    if not google_api_key:
        raise ValueError("GOOGLE_API_KEY not found in environment variables")
    
    llm = ChatGoogleGenerativeAI(
        model=model,
        temperature=temperature,
        google_api_key=google_api_key,
        convert_system_message_to_human=True
    )
    
    return llm

def test_gemini_connection():
    """
    Test if Gemini API is working
    
    Returns:
        tuple: (success: bool, message: str)
    """
    try:
        llm = get_gemini_llm()
        response = llm.invoke("Say 'Hello! I am working correctly.' in a friendly way.")
        return True, response.content
    except Exception as e:
        return False, str(e)