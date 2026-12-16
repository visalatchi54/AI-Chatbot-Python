import os
from typing import List
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

class SupportTicket(BaseModel):
    name: str = Field(description="Customer name")
    email: str = Field(description="Customer email")
    category: str = Field(description="Ticket category")
    issue: str = Field(description="Main issue")
    priority: str = Field(description="Low, Medium, or High")
    sentiment: str = Field(description="Customer sentiment")

ticket_text = """
Name: Priya
Email: priya@gmail.com

My laptop is not turning on.
I tried restarting it, but it is still not working.
Please solve this issue immediately.
"""

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Extract support ticket details from this text:\n" + ticket_text,
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=SupportTicket,
    ),
)

parsed = SupportTicket.model_validate_json(response.text)

print(parsed.model_dump())

print("\nJSON:")
print(parsed.model_dump_json(indent=2))