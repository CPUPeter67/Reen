import os
from google import genai
from google.genai import types
import config

# Initialize the Gemini API client
client = genai.Client(api_key=config.GEMINI_API_KEY)

def generate_response(prompt, temperature=0.3):
    """Generate a response from Gemini API."""
    try:
        contents = [types.Content(role="user", parts=[types.Part.from_text(prompt)])]
        response = client.models.generate_content(
            model="gemini-2.0-flash", contents=contents, config=config_params)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"
    
def reinforcement_learning_activity():
    """Conducts the reinforcement learning activity."""
    print("\n=== REINFORCEMENT LEARNING ACTIVITY ===\n") 

    # Get user input for rating and feedback  
    prompt = input("Enter a prompt for the AI model (e.g., 'Describe the lion'): ")
    initial_response = generate_response(prompt)
    print(f"\nInitial AI Response: {initial_response}")

    # Get feedback and rating
    rating = int(input("Rate the response from 1 (bad) to 5 (good): "))
    feedback = input("Provide feedback for improvement: ")

    # Simulate model improvement based on feedback (in a real scenario, this feedback would be used to fine-tune the model)
    improved_response = f"{initial_response} (Improved with your feedback: {feedback})"
    print(f"\nImproved AI Response: {improved_response}")

    # Reflection
    print("\nReflection:")
    print("1. How did the model's response improve with feedback?")
    print("2. How does reinforcement learning help AI to improve its performance over time?")

def role_based_prompt_activity():
    """Conducts the role-based prompts activity."""
    print("\n=== ROLE-BASED PROMPTS ACTIVITY ===\n")

    # Get user input for roles and prompt
    category = input("Enter a category (e.g., science, history, art): ")
    item = input(f"Enter a specific {category} topic (e.g., 'photosynthesis' for science): ")


        

