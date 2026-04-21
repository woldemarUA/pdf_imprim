from dotenv import load_dotenv
import os
from PIL import Image

import pytesseract
img = Image.open("/docs/301040-Compo.pdf")

from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langchain.agents import create_agent
# from langchain.agents import initialize_agent, Tool


load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
@tool
def orc_image(image_path : str):
    """Extract text from the image using tesseract OCR"""
    image = Image.open(image_path)
    return pytesseract.image_to_string(image=image)

llm = ChatOpenAI(model="gpt-4o-mini",
    temperature=0)
agent = create_agent(llm, tools=[orc_image])