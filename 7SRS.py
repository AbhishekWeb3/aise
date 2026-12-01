
from google import genai

# Add your Gemini API key
API_KEY = "ADD_YOUR_API_KEY_HERE"
client = genai.Client(api_key=API_KEY)

# Take project name from user
project = input("Enter project name: ")

# Create instructions for AI
prompt = f"""
Generate the following for {project}:
1. Software Requirement Specification (SRS)
2. User Stories
3. Software Documentation
"""

# Send prompt to Gemini
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=prompt
)

# Display generated output
print(response.text)
