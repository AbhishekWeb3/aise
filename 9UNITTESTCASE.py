
from google import genai

# Add your Gemini API key
API_KEY = "ADD_YOUR_API_KEY_HERE"
client = genai.Client(api_key=API_KEY)

# Python program to be tested
code = """
def divide(a, b):
    return a / b
"""

# Create instructions for AI
prompt = f"""
Analyze the following Python code:

{code}

1. Generate unit test cases using unittest.
2. Detect bugs in the program.
3. Suggest fixes for the bugs.
"""

# Send prompt to Gemini
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=prompt
)

# Display test cases and detected bugs
print(response.text)

# ALGORITHM:
# 1. Import the Gemini API library.
# 2. Provide the API key and initialize the client.
# 3. Provide the Python program to be tested.
# 4. Create a prompt to generate unit test cases.
# 5. Include instructions to detect bugs and suggest fixes.
# 6. Send the prompt to the Gemini model.
# 7. Receive the generated test cases and bug analysis.
# 8. Display the test cases, detected bugs and suggested fixes.