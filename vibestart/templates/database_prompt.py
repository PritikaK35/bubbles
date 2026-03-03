"""
Database README Template

This template generates a comprehensive database README for software projects.
It focuses on database schema, tables, relationships, and data management.
"""

def generate_database_prompt(project_description: str, project_type: str = "web application") -> str:
    """
    Generate a prompt for creating a database README.
    
    Args:
        project_description (str): User's description of what they want to build
        project_type (str): Type of project (web application, mobile app, etc.)
        
    Returns:
        str: Complete prompt for database README generation
    """
    
    return f"""
Create a comprehensive database README for a {project_type} based on this description:

"{project_description}"

The README should be beginner-friendly and include the following sections:

# Database Setup Guide

## Overview
- Brief description of the data model and storage needs
- Why this database type was chosen (PostgreSQL, MySQL, MongoDB, etc.)
- How the database fits into the overall application architecture

## Database Technology
- Database management system (PostgreSQL, MySQL, SQLite, MongoDB, etc.)
- Version and compatibility information
- Why this database is appropriate for the project

## Prerequisites
- Database server installation requirements
- Required tools and clients
- System requirements
- Any accounts or permissions needed

## Installation and Setup
Step-by-step instructions for beginners:
1. Install the database server
2. Create the database
3. Set up user permissions
4. Configure connection settings

## Database Schema

### Tables/ Collections
[Based on the project description, define the main data entities]

For each table/collection include:
- Table name and purpose
- Fields with data types and descriptions
- Primary key information
- Foreign key relationships
- Indexes and constraints

Example table structure:
```
users
├── id (UUID) - Primary key
├── email (VARCHAR) - Unique user email
├── password_hash (VARCHAR) - Encrypted password
├── created_at (TIMESTAMP) - Account creation date
└── updated_at (TIMESTAMP) - Last update timestamp
```

### Entity Relationships
- Diagram or description of how tables relate to each other
- One-to-one, one-to-many, many-to-many relationships
- Foreign key constraints
- Referential integrity rules

## SQL Scripts

### Database Creation
```sql
-- SQL to create the database
CREATE DATABASE project_name;
```

### Table Creation
```sql
-- SQL to create each table
CREATE TABLE users (
    id UUID PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Sample Data
```sql
-- Insert sample data for testing
INSERT INTO users (id, email, password_hash) VALUES
('uuid-here', 'test@example.com', 'hashed-password');
```

## Data Models
- Object-relational mapping (ORM) models if applicable
- Data validation rules
- Business logic constraints
- Data relationships and associations

## Migrations (if applicable)
- How to run database migrations
- Migration file structure
- Rollback procedures
- Best practices for schema changes

## Connection Configuration
- Database connection strings
- Environment variables needed
- Connection pooling settings
- Security considerations

## Query Examples
Common database operations with examples:

### Basic Queries
```sql
-- Get all users
SELECT * FROM users;

-- Find user by email
SELECT * FROM users WHERE email = 'user@example.com';
```

### Complex Queries
[Include examples based on the project's data needs]

### Aggregation Queries
[Include examples of data analysis queries if applicable]

## Performance Optimization
- Index recommendations
- Query optimization tips
- Caching strategies
- Database tuning parameters

## Backup and Recovery
- How to backup the database
- How to restore from backup
- Backup schedule recommendations
- Disaster recovery procedures

## Security
- Database user permissions
- Data encryption
- SQL injection prevention
- Access control best practices

## Monitoring and Maintenance
- How to monitor database performance
- Regular maintenance tasks
- Log analysis
- Performance metrics to track

## Troubleshooting
Common database issues and solutions:
- Connection problems
- Slow query performance
- Disk space issues
- Data corruption
- Permission errors

## Development vs Production
- Differences between development and production databases
- Environment-specific configurations
- Data seeding for development
- Production deployment considerations

## Tools and Utilities
- Recommended database management tools
- Command-line utilities
- GUI tools for database administration
- Monitoring and profiling tools

## Best Practices
- Naming conventions for tables and columns
- Data modeling guidelines
- Performance best practices
- Security recommendations

## Next Steps
- Additional tables/entities to consider
- Performance optimization opportunities
- Scaling considerations
- Advanced features to implement

Make sure to:
- Use clear, simple language
- Include practical SQL examples
- Explain database concepts for beginners
- Provide both basic and advanced examples
- Focus on creating a solid, scalable data foundation
- Include troubleshooting guidance
"""