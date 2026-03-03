"""
Frontend README Template

This template generates a comprehensive frontend README for software projects.
It focuses on UI framework, components, styling, and user interface setup.
"""

def generate_frontend_prompt(project_description: str, project_type: str = "web application") -> str:
    """
    Generate a prompt for creating a frontend README.
    
    Args:
        project_description (str): User's description of what they want to build
        project_type (str): Type of project (web application, mobile app, etc.)
        
    Returns:
        str: Complete prompt for frontend README generation
    """
    
    return f"""
Create a comprehensive frontend README for a {project_type} based on this description:

"{project_description}"

The README should be beginner-friendly and include the following sections:

# Frontend Setup Guide

## Overview
- Brief description of the user interface and user experience
- Why these frontend technologies were chosen
- How the frontend connects to the backend

## Technology Stack
- Frontend framework/library (React, Vue, Angular, etc.)
- Styling approach (CSS, SCSS, Tailwind, Bootstrap, etc.)
- State management (if applicable)
- Build tools and bundlers
- Any other key frontend technologies

## Prerequisites
- Required software to install (Node.js, npm/yarn, etc.)
- Browser compatibility requirements
- Any accounts needed (design tools, hosting, etc.)

## Installation
Step-by-step instructions for beginners:
1. Install required software
2. Clone the repository
3. Install dependencies
4. Configure any necessary files

## Project Structure
Explain the frontend folder structure:
- src/ - Source code
- components/ - Reusable UI components
- pages/ - Main page components
- styles/ - CSS/styling files
- assets/ - Images, fonts, etc.
- etc.

## Running the Frontend
- Commands to start the development server
- Default port and URL
- How to view the application
- Hot reload functionality

## Component Architecture
Describe the main components:
- App component (main container)
- Navigation component
- Page components
- Reusable UI components (buttons, forms, etc.)
- Data flow between components

## Styling and Design
- CSS methodology used
- Color scheme and typography
- Responsive design approach
- Component styling examples
- How to add new styles

## State Management
- How state is managed (props, context, Redux, etc.)
- State flow in the application
- Examples of state usage
- Best practices for state management

## API Integration
- How the frontend connects to the backend API
- HTTP client used (fetch, axios, etc.)
- Example API calls
- Error handling for API requests
- Loading states and user feedback

## Routing (if applicable)
- Routing library used
- Route structure
- Navigation setup
- Protected routes (if applicable)

## Forms and User Input
- Form handling approach
- Input validation
- User feedback for form interactions
- Examples of common form patterns

## Testing
- How to run frontend tests
- Testing framework used
- Example test cases
- Testing best practices

## Building for Production
- Commands to build the application
- Optimization techniques used
- Performance considerations
- Deployment preparation

## Browser Support
- Supported browsers and versions
- Polyfills needed (if any)
- Compatibility considerations

## Troubleshooting
Common issues beginners might face:
- Dependencies not installing
- Development server not starting
- Component rendering issues
- Styling problems
- API connection issues

## Next Steps
- What UI features to implement next
- Additional components to create
- Performance optimization opportunities
- Accessibility improvements

## Resources
- Links to documentation for the technologies used
- Helpful tutorials and guides
- Community resources

Make sure to:
- Use clear, simple language
- Include code examples for key concepts
- Explain technical terms
- Provide practical, actionable steps
- Focus on creating a working frontend quickly
- Emphasize good UX/UI practices
"""