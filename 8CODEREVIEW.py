
from google import genai

# Add your Gemini API key
API_KEY = "ADD_YOUR_API_KEY_HERE"
client = genai.Client(api_key=API_KEY)

# Take program requirement from user
requirement = input("Enter program requirement: ")

# Create instructions for AI
prompt = f"""
Generate Python source code for:
{requirement}

Review the generated code for:
1. Errors
2. Code quality
3. Possible improvements
"""

# Send prompt to Gemini
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=prompt
)

# Display generated code and review
print(response.text)
