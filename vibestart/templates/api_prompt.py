"""
API README Template

This template generates a comprehensive API README for software projects.
It focuses on API endpoints, authentication, rate limits, and API usage.
"""

def generate_api_prompt(project_description: str, project_type: str = "web application") -> str:
    """
    Generate a prompt for creating an API README.
    
    Args:
        project_description (str): User's description of what they want to build
        project_type (str): Type of project (web application, mobile app, etc.)
        
    Returns:
        str: Complete prompt for API README generation
    """
    
    return f"""
Create a comprehensive API README for a {project_type} based on this description:

"{project_description}"

The README should be beginner-friendly and include the following sections:

# API Documentation

## Overview
- Brief description of the API and its purpose
- What the API allows clients to do
- API version and base URL
- Contact information for API support

## Authentication
- Authentication method used (API keys, JWT, OAuth, etc.)
- How to obtain API credentials
- How to include authentication in requests
- Example authentication headers

## Rate Limits
- Rate limit information (requests per minute/hour)
- How rate limits are communicated
- What happens when limits are exceeded
- Best practices for handling rate limits

## Error Handling
- Standard error response format
- HTTP status codes used
- Error code meanings
- Examples of error responses
- How to handle errors in client code

## Base URL
- Production API endpoint
- Development/staging API endpoint
- Versioning strategy

## API Endpoints

### Authentication Endpoints
- POST /api/auth/register - User registration
- POST /api/auth/login - User login
- POST /api/auth/logout - User logout
- POST /api/auth/refresh - Token refresh

For each endpoint include:
- HTTP method and full URL
- Description of what the endpoint does
- Request parameters (query, path, body)
- Request body format (JSON schema)
- Response format (JSON schema)
- Example request and response
- Required permissions/roles

### User Management Endpoints
- GET /api/users - Get all users
- GET /api/users/{id} - Get specific user
- POST /api/users - Create new user
- PUT /api/users/{id} - Update user
- DELETE /api/users/{id} - Delete user

### Core Functionality Endpoints
[Based on the project description, include the main business logic endpoints]

### Data Endpoints
[Include endpoints for the main data entities in the project]

## Request/Response Format
- Standard JSON structure
- Date/time formats
- Pagination format
- Filtering and sorting parameters
- Field naming conventions

## Webhooks (if applicable)
- Available webhook events
- How to register webhooks
- Webhook payload format
- Security considerations

## SDKs and Libraries
- Available client libraries
- Installation instructions
- Basic usage examples

## Testing the API
- How to test endpoints
- Test data and sandbox environment
- Tools for API testing (Postman, curl, etc.)
- Example API calls

## Security
- HTTPS requirements
- Data encryption
- Input validation
- Security best practices for API consumers

## Versioning
- Current API version
- Version history
- Deprecation policy
- How to migrate between versions

## SDK Examples
Provide code examples in popular languages:
- JavaScript/Node.js
- Python
- cURL commands
- [Add other relevant languages based on project]

## Common Use Cases
- Typical API usage patterns
- Integration examples
- Best practices for API consumption

## Troubleshooting
Common API issues and solutions:
- Authentication failures
- Rate limit errors
- Network connectivity issues
- Invalid request format
- Server errors

## Support and Resources
- Documentation links
- Community forums
- Issue reporting
- Contact information

Make sure to:
- Use clear, simple language
- Include practical code examples
- Explain technical concepts
- Provide curl examples for all endpoints
- Focus on making the API easy to understand and use
- Include both success and error scenarios
"""