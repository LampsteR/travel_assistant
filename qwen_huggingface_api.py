import os
import requests
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class QwenHuggingFaceAPI:
    """
    A simple client for interacting with Qwen models via Hugging Face Inference API.
    This class handles authentication and communication with the Hugging Face API.
    """
    
    def __init__(self):
        """
        Initialize the Qwen Hugging Face API client.
        
        Sets up:
        - API token from environment variables
        - Base URL for the Qwen 1.5 7B Chat model
        - Authorization headers for API requests
        """
        # Get API token from environment variable (set in .env file)
        self.api_token = os.getenv('HUGGINGFACE_TOKEN')
        
        # Hugging Face API endpoint for Qwen 1.5 7B Chat model
        self.base_url = "https://api-inference.huggingface.co/models/Qwen/Qwen1.5-7B-Chat"
        
        # Set up authorization headers for API requests
        self.headers = {"Authorization": f"Bearer {self.api_token}"}
    
    def chat(self, prompt):
        """
        Send a chat prompt to the Qwen model and get a response.
        
        Args:
            prompt (str): The text prompt to send to the model
            
        Returns:
            str: The generated response from the model, or None if an error occurs
        """
        # Prepare the request payload with the input prompt
        payload = {"inputs": prompt}
        
        try:
            # Send POST request to Hugging Face API
            response = requests.post(self.base_url, headers=self.headers, json=payload)
            
            # Raise an exception for bad HTTP status codes (4xx, 5xx)
            response.raise_for_status()
            
            # Parse the JSON response from the API
            result = response.json()
            
            # Handle different response formats from Hugging Face API
            if isinstance(result, list) and len(result) > 0:
                # Response is a list, extract generated_text from first item
                return result[0].get('generated_text', '')
            elif isinstance(result, dict):
                # Response is a dictionary, extract generated_text directly
                return result.get('generated_text', '')
            else:
                # Fallback: convert any other response type to string
                return str(result)
                
        except Exception as e:
            # Log any errors that occur during the API request
            print(f"Error: {e}")
            return None

# Example usage of the Qwen Hugging Face API
if __name__ == "__main__":
    # Create an instance of the API client
    qwen_api = QwenHuggingFaceAPI()
    
    # Send a test prompt to the model
    response = qwen_api.chat("Hello, how are you?")
    
    # Print the response
    print(response)