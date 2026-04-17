from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


def code_debugger(image,type):
    prompt = f"""
        You are an expert programming debugger.

        A user has provided a code screenshot.

        Your task:
        - Analyze the code from the image carefully
        - Identify syntax errors, logical mistakes, or bad practices
        - Explain the issue clearly and simply

        Request Type: {type}

        Rules:
        - If Request Type is "hint": give only hints, do NOT provide full code
        - If Request Type is "Solution with code": provide corrected full code
        - Keep explanation beginner-friendly
        - Mention which part of code is wrong

        Response format:

        [Problem]
        Explain the issue

        [Hint]
        (Only if hint requested)

        [Solution]
        (Only if solution requested)
        """
    response = client.models.generate_content(
        model ="gemini-3-flash-preview",
        contents=[image,prompt]
    )
    return response.text