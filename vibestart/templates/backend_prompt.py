"""
Backend README Template

This template generates a comprehensive backend README for software projects.
It focuses on server setup, API routes, database connections, and backend logic.
"""

def generate_backend_prompt(project_description: str, project_type: str = "web application") -> str:
    """
    Generate a prompt for creating a backend README.
    
    Args:
        project_description (str): User's description of what they want to build
        project_type (str): Type of project (web application, mobile app, etc.)
        
    Returns:
        str: Complete prompt for backend README generation
    """
    
    return f"""
Create a comprehensive backend README for a {project_type} based on this description:

"{project_description}"

The README should be beginner-friendly and include the following sections:

# Backend Setup Guide

## Overview
- Brief description of what the backend does
- Why these technologies were chosen
- How it fits into the overall project architecture

## Technology Stack
- Programming language and framework (e.g., Python/FastAPI, Node.js/Express, etc.)
- Database choice and why it's appropriate
- Authentication method
- Any other key backend technologies

## Prerequisites
- Required software to install (Python, Node.js, etc.)
- System requirements
- Any accounts needed (database, cloud services, etc.)

## Installation
Step-by-step instructions for beginners:
1. Install required software
2. Clone the repository
3. Set up virtual environment (if applicable)
4. Install dependencies
5. Configure environment variables

## Configuration
- Environment variables needed
- Database connection setup
- API keys and secrets
- Any configuration files to create

## Database Setup
- Database schema overview
- How to create the database
- Migration instructions (if applicable)
- Sample data setup

## Running the Backend
- Commands to start the server
- Default port and URL
- How to verify it's working
- Common startup issues and solutions

## API Endpoints
List the main API endpoints with examples:
- GET /api/users - Get all users
- POST /api/auth/login - User authentication
- etc.

For each endpoint include:
- HTTP method and path
- Request format (JSON body, query parameters)
- Response format
- Example curl command

## Authentication
- How authentication works
- Token management
- Securing endpoints
- Best practices for API security

## Error Handling
- How errors are handled
- Error response format
- Common error codes and meanings

## Testing
- How to run backend tests
- Test framework used
- Example test cases

## Deployment
- How to deploy to production
- Environment differences (dev vs production)
- Performance considerations
- Monitoring and logging

## Troubleshooting
Common issues beginners might face:
- Port already in use
- Database connection errors
- Missing dependencies
- Environment variable issues

## Next Steps
- What to implement next
- Additional features to consider
- Performance optimization opportunities

Make sure to:
- Use clear, simple language
- Include code examples for key concepts
- Explain technical terms
- Provide practical, actionable steps
- Focus on getting a working backend quickly
"""