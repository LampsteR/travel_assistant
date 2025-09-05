import os
import requests
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class GroqTravelAPI:
    """
    A simple client for interacting with AI models via Groq API.
    This class handles API communication for fast inference and integrates
    with the travel configuration and knowledge base system.
    """
    
    def __init__(self):
        """
        Initialize the Groq API client.
        
        Sets up:
        - API key from environment variables
        - Groq API endpoint and headers
        - Model selection (fast and reliable)
        """
        # Get API key from environment variable (set in .env file)
        self.api_key = os.getenv('GROQ_API_KEY')
        
        if not self.api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables. Please set it in your .env file.")
        
        # Groq API endpoint
        self.url = "https://api.groq.com/openai/v1/chat/completions"
        
        # Set up headers for API requests
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        # Use a fast and reliable model
        self.model = "llama-3.1-8b-instant"  # Fast, free, and good quality
    
    def chat(self, prompt):
        """
        Send a chat prompt to the Groq API and get a response.
        
        This method works with the formatted prompts from travel_config.py
        and integrates seamlessly with the travel knowledge base.
        
        Args:
            prompt (str): The formatted prompt from format_groq_prompt()
            
        Returns:
            str: The generated response from the model, or None if an error occurs
        """
        # Prepare the request payload
        payload = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 1000,
            "temperature": 0.7
        }
        
        try:
            # Send POST request to Groq API
            response = requests.post(self.url, headers=self.headers, json=payload)
            
            # Raise an exception for bad HTTP status codes (4xx, 5xx)
            response.raise_for_status()
            
            # Parse the JSON response from the API
            result = response.json()
            
            # Extract the generated text from the response
            if 'choices' in result and len(result['choices']) > 0:
                return result['choices'][0]['message']['content']
            else:
                return "No response generated"
                
        except Exception as e:
            # Log any errors that occur during the API request
            print(f"Error: {e}")
            return None

# Example usage of the Groq API with travel integration
if __name__ == "__main__":
    # Import travel functions to test integration
    from travel_config import format_groq_prompt, get_groq_system_prompt, IndiaTravelDomain
    
    # Create an instance of the API client
    groq_api = GroqTravelAPI()
    
    # Test with a travel-related prompt using the proper formatting
    test_prompt = format_groq_prompt(
        "I want to visit Rajasthan for a heritage tour. What are the best places to see?",
        get_groq_system_prompt(IndiaTravelDomain.HERITAGE_SITES)
    )
    
    print("Formatted Prompt:")
    print(test_prompt)
    print("\n" + "="*50 + "\n")
    
    # Send the formatted prompt to the model
    response = groq_api.chat(test_prompt)
    
    # Print the response
    print("Travel Agent Response:")
    print(response)