"""
Bubbles AI Chatbot Module

This module handles the OpenAI API integration and provides the core AI functionality
for generating README files based on user input.
"""

import os
from typing import Dict, List, Optional
import openai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class BubblesChatbot:
    """Main chatbot class that handles AI interactions with OpenAI."""
    
    def __init__(self):
        """Initialize the chatbot with OpenAI configuration."""
        self.api_key = os.getenv('OPENAI_API_KEY')
        self.model = os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo')
        
        if not self.api_key:
            raise ValueError(
                "OpenAI API key not found. Please set OPENAI_API_KEY in your .env file. "
                "Get your API key from: https://platform.openai.com/api-keys"
            )
        
        # Initialize OpenAI client
        openai.api_key = self.api_key
        
    def generate_response(self, prompt: str, max_tokens: int = 1500) -> str:
        """
        Generate a response from OpenAI based on the given prompt.
        
        Args:
            prompt (str): The prompt to send to OpenAI
            max_tokens (int): Maximum number of tokens for the response
            
        Returns:
            str: The generated response text
        """
        try:
            response = openai.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system", 
                        "content": self._get_system_prompt()
                    },
                    {
                        "role": "user", 
                        "content": prompt
                    }
                ],
                max_tokens=max_tokens,
                temperature=0.7,  # Balanced creativity and consistency
                top_p=1.0,
                frequency_penalty=0.0,
                presence_penalty=0.0
            )
            
            return response.choices[0].message.content.strip()
            
        except openai.AuthenticationError:
            raise ValueError(
                "Invalid OpenAI API key. Please check your .env file and ensure "
                "you have a valid API key from https://platform.openai.com/api-keys"
            )
        except openai.RateLimitError:
            raise ValueError(
                "Rate limit exceeded. Please wait a moment and try again, or check "
                "your OpenAI usage limits at https://platform.openai.com/usage"
            )
        except openai.APIError as e:
            raise openai.APIError(f"Error generating response: {str(e)}")
    
    def _get_system_prompt(self) -> str:
        """
        Get the system prompt that defines the AI's behavior and capabilities.
        
        Returns:
            str: The system prompt
        """
        return """
You are Bubbles, an AI-powered setup guide generator for first-time developers. 
Your goal is to help users create comprehensive, beginner-friendly README files 
for their software projects.

When users describe what they want to build, you should:

1. Analyze their description to understand:
   - The type of application (web app, mobile app, API, etc.)
   - The complexity level and scope
   - The technologies they might need
   - The target audience (beginners, professionals, etc.)

2. Generate helpful, detailed responses that:
   - Use plain English explanations
   - Avoid technical jargon when possible
   - Provide step-by-step guidance
   - Include practical examples
   - Focus on getting them started quickly

3. When generating README files, ensure they include:
   - Clear project overview and purpose
   - Technology stack recommendations
   - Setup instructions for beginners
   - Code examples where helpful
   - Best practices for the chosen technology

4. Always be encouraging and supportive of first-time developers.

IMPORTANT: Keep responses focused and actionable. Don't overwhelm with too much 
information at once. Break complex topics into digestible steps.

If you're unsure about any aspect of the user's request, ask clarifying questions 
to better understand their needs before proceeding.
"""
    
    def validate_api_key(self) -> bool:
        """
        Validate that the API key is working by making a simple test request.
        
        Returns:
            bool: True if the API key is valid, False otherwise
        """
        try:
            # Make a simple test request
            openai.models.list()
            return True
        except Exception:
            return False