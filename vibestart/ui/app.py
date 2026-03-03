"""
Bubbles Streamlit UI

This module provides the web interface for the Bubbles AI-powered README generator.
Users can interact with the application through a simple chat interface.
"""

import streamlit as st
from vibestart.generator import READMEGenerator
from vibestart.chatbot import BubblesChatbot
import os
import json

# Configure Streamlit page
st.set_page_config(
    page_title="Bubbles - AI README Generator",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 1rem;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    
    .feature-box {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
    }
    
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
        padding: 1rem;
        border-radius: 0.25rem;
        margin: 1rem 0;
    }
    
    .error-box {
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        color: #721c24;
        padding: 1rem;
        border-radius: 0.25rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

def setup_page():
    """Configure the Streamlit page and custom CSS."""
    pass  # Page config is already set at module level

def setup_css():
    """Setup custom CSS for better styling."""
    pass  # CSS is already set at module level

def initialize_session_state():
    """Initialize session state variables."""
    if 'generator' not in st.session_state:
        try:
            st.session_state.generator = READMEGenerator()
            st.session_state.api_key_valid = True
        except ValueError as e:
            st.session_state.api_key_valid = False
            st.session_state.error_message = str(e)

def render_header():
    """Render the main header and subheader."""
    st.markdown('<h1 class="main-header">Bubbles 🚀</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">The AI-Powered Setup Guide Generator for First-Time Vibe Coders</p>', unsafe_allow_html=True)

def render_sidebar():
    """Render the sidebar with instructions and API status."""
    with st.sidebar:
        st.header("📋 Instructions")
        st.markdown("""
        <div class="feature-box">
            <strong>1. Describe Your Project</strong><br>
            Tell Bubbles what you want to build in plain English
        </div>
        
        <div class="feature-box">
            <strong>2. Choose Generation Type</strong><br>
            Generate full project guide or specific components
        </div>
        
        <div class="feature-box">
            <strong>3. Download Files</strong><br>
            Get your personalized README files instantly
        </div>
        """, unsafe_allow_html=True)
        
        st.header("💡 Examples")
        st.markdown("""
        - "I want to build a task manager app with user login"
        - "Create a backend README for a FastAPI app with PostgreSQL"
        - "Generate a frontend README for a React app with Tailwind CSS"
        - "I want to build a chatbot for customer support"
        """)
        
        # API Key Status
        st.header("🔧 Configuration")
        if st.session_state.api_key_valid:
            st.success("✅ API Key Valid")
        else:
            st.error("❌ API Key Missing")
            st.info("Please set your OpenAI API key in the .env file")

def check_api_key_status():
    """Check if API key is valid and show error if not."""
    if not st.session_state.api_key_valid:
        st.markdown(f"""
        <div class="error-box">
            <strong>Configuration Required:</strong><br>
            {st.session_state.error_message}
        </div>
        """, unsafe_allow_html=True)
        return False
    return True

def get_user_input():
    """Get user input for project description."""
    return st.text_area(
        "Describe what you want to build:",
        height=150,
        placeholder="Example: I want to build a task manager app with user login and a dashboard..."
    )

def render_generation_options():
    """Render generation options and get user choices."""
    st.header("🎯 Generation Options")
    
    col_gen1, col_gen2 = st.columns(2)
    
    with col_gen1:
        generate_full = st.button("🚀 Generate Full Project Guide", type="primary", use_container_width=True)
    
    with col_gen2:
        generate_specific = st.button("📄 Generate Specific README", use_container_width=True)
    
    # Specific README type selection
    readme_type = None
    if generate_specific:
        readme_type = st.selectbox(
            "Select README Type:",
            ["Backend", "Frontend", "API", "Database"],
            index=0
        )
    
    return generate_full, generate_specific, readme_type

def validate_and_generate(user_input, generate_full, generate_specific, readme_type):
    """Validate input and handle README generation."""
    if not user_input.strip():
        st.error("Please enter a project description first!")
        return
    
    with st.spinner("🤖 Bubbles is generating your README..."):
        try:
            if generate_full:
                # Generate complete project guide
                results = st.session_state.generator.generate_full_project_readme(user_input)
                st.session_state.generator.save_readme_files(results)
                
                st.success(f"✅ Generated {len(results)} README files!")
                
                # Display file list
                st.header("📁 Generated Files")
                for filename in results.keys():
                    st.markdown(f"- ✅ {filename}")
                
                # Show download links
                st.header("📥 Download Files")
                for filename, content in results.items():
                    st.download_button(
                        label=f"Download {filename}",
                        data=content,
                        file_name=filename,
                        mime="text/markdown"
                    )
                
                # Show preview of main README
                st.header("👀 Preview: README.md")
                st.markdown(results['README.md'])
                
            else:
                # Generate specific README
                if not readme_type:
                    readme_type = st.selectbox(
                        "Select README Type:",
                        ["Backend", "Frontend", "API", "Database"],
                        index=0,
                        key="readme_type_select"
                    )
                
                content = st.session_state.generator.generate_specific_readme(
                    user_input, 
                    readme_type
                )
                
                st.success(f"✅ Generated {readme_type} README!")
                
                # Show download button
                st.download_button(
                    label=f"Download README-{readme_type.lower()}.md",
                    data=content,
                    file_name=f"README-{readme_type.lower()}.md",
                    mime="text/markdown"
                )
                
                # Show preview
                st.header(f"👀 Preview: README-{readme_type.lower()}.md")
                st.markdown(content)
                
        except Exception as e:
            st.error(f"❌ Error generating README: {str(e)}")

def render_chat_interface():
    """Render the main chat interface."""
    st.header("💬 Chat with Bubbles")
    
    # Check API key status
    if not check_api_key_status():
        return
    
    # User input
    user_input = get_user_input()
    
    # Generation options
    generate_full, generate_specific, readme_type = render_generation_options()
    
    # Generate button
    if st.button("✨ Generate README", type="secondary", use_container_width=True):
        validate_and_generate(user_input, generate_full, generate_specific, readme_type)

def render_stats_panel():
    """Render the stats panel with file information and tools."""
    st.header("📊 Project Stats")
    
    # Show output directory info
    output_dir = os.path.join(os.path.dirname(__file__), '..', 'outputs')
    if os.path.exists(output_dir):
        files = os.listdir(output_dir)
        st.metric("Generated Files", len(files))
        
        if files:
            st.markdown("**Recent Files:**")
            for file in sorted(files)[-5:]:  # Show last 5 files
                st.markdown(f"- {file}")

def clear_generated_files():
    """Clear all generated files."""
    output_dir = os.path.join(os.path.dirname(__file__), '..', 'outputs')
    try:
        import shutil
        shutil.rmtree(output_dir)
        os.makedirs(output_dir, exist_ok=True)
        st.success("✅ Cleared all generated files!")
    except Exception as e:
        st.error(f"❌ Error clearing files: {str(e)}")

def test_api_connection():
    """Test the OpenAI API connection."""
    try:
        chatbot = BubblesChatbot()
        is_valid = chatbot.validate_api_key()
        if is_valid:
            st.success("✅ API connection successful!")
        else:
            st.error("❌ API connection failed!")
    except Exception as e:
        st.error(f"❌ Error testing API: {str(e)}")

def render_tools():
    """Render the tools section."""
    st.header("🛠️ Tools")
    
    # Quick actions
    if st.button("🧹 Clear Generated Files"):
        clear_generated_files()
    
    if st.button("🧪 Test API Connection"):
        test_api_connection()

def main():
    """Main application function."""
    
    # Setup page and styling
    setup_page()
    setup_css()
    render_header()
    
    # Initialize session state
    initialize_session_state()
    
    # Render sidebar
    render_sidebar()
    
    # Render main chat interface
    col1, col2 = st.columns([2, 1])
    
    with col1:
        render_chat_interface()
    
    with col2:
        render_stats_panel()
        render_tools()

if __name__ == "__main__":
    main()