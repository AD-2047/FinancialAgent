from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv
load_dotenv()
assert os.getenv("GOOGLE_API_KEY"), "GOOGLE_API_KEY is not set"


gemini_model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,  
    max_tokens=512,
    timeout=60,
    max_retries=2,
    # other params...
)

if __name__ == "__main__":
    response = gemini_model.invoke("Hello How are you ?")
    print(response.content)
