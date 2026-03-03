"""
Bubbles README Generator

This module handles the generation of different types of README files
based on user input and project descriptions.
"""

import os
from datetime import datetime
from typing import Dict, List, Optional
from .chatbot import BubblesChatbot
from .templates import (
    backend_prompt,
    frontend_prompt, 
    api_prompt,
    database_prompt
)

class READMEGenerator:
    """Main generator class that creates README files using AI."""
    
    def __init__(self):
        """Initialize the generator with a chatbot instance."""
        self.chatbot = BubblesChatbot()
        self.output_dir = os.path.join(os.path.dirname(__file__), 'outputs')
        
        # Ensure output directory exists
        os.makedirs(self.output_dir, exist_ok=True)
    
    def generate_full_project_readme(self, project_description: str) -> Dict[str, str]:
        """
        Generate a complete project README with all components.
        
        Args:
            project_description (str): User's description of what they want to build
            
        Returns:
            Dict[str, str]: Dictionary of file names and their content
        """
        print("🤖 Generating complete project README...")
        
        # Generate all README types
        results = {}
        
        # Generate main project README
        results['README.md'] = self._generate_main_readme(project_description)
        
        # Generate component READMEs
        results['README-backend.md'] = self._generate_backend_readme(project_description)
        results['README-frontend.md'] = self._generate_frontend_readme(project_description)
        results['README-api.md'] = self._generate_api_readme(project_description)
        results['README-database.md'] = self._generate_database_readme(project_description)
        
        return results
    
    def generate_specific_readme(self, project_description: str, readme_type: str) -> str:
        """
        Generate a specific type of README file.
        
        Args:
            project_description (str): User's description of what they want to build
            readme_type (str): Type of README to generate (backend, frontend, api, database)
            
        Returns:
            str: Generated README content
        """
        readme_type = readme_type.lower()
        
        if readme_type == 'backend':
            return self._generate_backend_readme(project_description)
        elif readme_type == 'frontend':
            return self._generate_frontend_readme(project_description)
        elif readme_type == 'api':
            return self._generate_api_readme(project_description)
        elif readme_type == 'database':
            return self._generate_database_readme(project_description)
        else:
            raise ValueError(f"Unknown README type: {readme_type}")
    
    def _generate_main_readme(self, project_description: str) -> str:
        """Generate the main project README."""
        prompt = f"""
Create a comprehensive main README for a software project based on this description:

"{project_description}"

The README should be beginner-friendly and include the following sections:

# Project Name

[Generate an appropriate project name based on the description]

## The Problem
- Brief description of the problem this project solves
- Why this project is needed

## What This Project Does
- Clear explanation of what the project does
- Key features and capabilities
- Target audience

## Tech Stack
Create a table showing the technology choices:

| Layer       | Tool/Technology                          |
|-------------|------------------------------------------|
| Language    | [Appropriate language]                   |
| Framework   | [Appropriate framework]                  |
| Database    | [Appropriate database]                   |
| Frontend    | [Appropriate frontend tech]              |
| Deployment  | [Appropriate deployment method]          |

## Project Structure
Show the expected project structure:

```
project-name/
├── backend/           # Server-side code
├── frontend/          # Client-side code  
├── api/              # API documentation
├── database/         # Database setup
└── README.md         # This file
```

## Getting Started

### Prerequisites
- List of software/tools needed
- System requirements

### Installation
Step-by-step setup instructions for beginners.

### Usage
- How to run the project
- Example usage scenarios
- Screenshots or demos if applicable

## Contributing
- How others can contribute
- Code style guidelines
- Testing requirements

## License
- MIT License (standard for open source)

## Author
- Project creator information

Make sure to:
- Use clear, simple language
- Include practical examples
- Focus on getting started quickly
- Be encouraging to first-time developers
"""
        
        return self.chatbot.generate_response(prompt)
    
    def _generate_backend_readme(self, project_description: str) -> str:
        """Generate backend-specific README."""
        prompt = backend_prompt.generate_backend_prompt(project_description)
        return self.chatbot.generate_response(prompt)
    
    def _generate_frontend_readme(self, project_description: str) -> str:
        """Generate frontend-specific README."""
        prompt = frontend_prompt.generate_frontend_prompt(project_description)
        return self.chatbot.generate_response(prompt)
    
    def _generate_api_readme(self, project_description: str) -> str:
        """Generate API-specific README."""
        prompt = api_prompt.generate_api_prompt(project_description)
        return self.chatbot.generate_response(prompt)
    
    def _generate_database_readme(self, project_description: str) -> str:
        """Generate database-specific README."""
        prompt = database_prompt.generate_database_prompt(project_description)
        return self.chatbot.generate_response(prompt)
    
    def save_readme_files(self, readme_files: Dict[str, str]) -> List[str]:
        """
        Save generated README files to the outputs directory.
        
        Args:
            readme_files (Dict[str, str]): Dictionary of file names and content
            
        Returns:
            List[str]: List of saved file paths
        """
        saved_files = []
        
        for filename, content in readme_files.items():
            file_path = os.path.join(self.output_dir, filename)
            
            # Add timestamp and generation info to the top of each file
            header = f"""<!-- Generated by Bubbles AI on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} -->
<!-- Project: {self._extract_project_name(list(readme_files.values())[0])} -->

"""
            
            full_content = header + content
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(full_content)
            
            saved_files.append(file_path)
            print(f"✅ Saved {filename}")
        
        return saved_files
    
    def _extract_project_name(self, content: str) -> str:
        """
        Extract project name from generated content.
        
        Args:
            content (str): Generated README content
            
        Returns:
            str: Project name or "Unknown Project"
        """
        lines = content.split('\n')
        for line in lines[:10]:  # Check first 10 lines
            if line.startswith('# ') and 'Project Name' not in line:
                return line[2:].strip()  # Remove '# ' prefix
        return "Unknown Project"
    
    def validate_project_description(self, description: str) -> bool:
        """
        Validate that the project description is suitable for README generation.
        
        Args:
            description (str): User's project description
            
        Returns:
            bool: True if valid, False otherwise
        """
        if not description or len(description.strip()) < 10:
            return False
        
        # Check for basic project description elements
        description_lower = description.lower()
        common_project_words = [
            'app', 'application', 'website', 'web app', 'mobile app', 
            'api', 'service', 'tool', 'system', 'platform'
        ]
        
        return any(word in description_lower for word in common_project_words)