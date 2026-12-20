# Setting up Gemini API Key
## Go to https://aistudio.google.com/apikey and create a new API key.
## Add it to the .env file.

## Install the SDK (with venv active):
## pip install google-genai
## pip freeze > requirements.txt

## Model names change often, so rather than trusting a name, let the API tell you.
import os 
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

for model in client.models.list():
    if "generateContent" in (model.supported_actions or []):
        print(model.name)


