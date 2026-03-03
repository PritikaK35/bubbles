"""
Bubbles Main Entry Point

This is the main entry point for the Bubbles AI-powered README generator.
It can be run as a standalone application or imported as a module.
"""

import os
import sys
from pathlib import Path

# Add the current directory to Python path to ensure imports work
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def main():
    """Main function to run the Bubbles application."""
    
    print("🚀 Starting Bubbles AI-Powered README Generator...")
    print("=" * 60)
    
    # Check if required environment variables are set
    from dotenv import load_dotenv
    load_dotenv()
    
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("❌ Error: OpenAI API key not found!")
        print("Please set OPENAI_API_KEY in your .env file")
        print("Get your API key from: https://platform.openai.com/api-keys")
        print("\nExample .env file:")
        print("OPENAI_API_KEY=your_api_key_here")
        return
    
    # Validate API key
    try:
        from .chatbot import BubblesChatbot
        chatbot = BubblesChatbot()
        if not chatbot.validate_api_key():
            print("❌ Error: Invalid OpenAI API key!")
            print("Please check your API key in the .env file")
            return
        print("✅ OpenAI API key validated successfully!")
    except Exception as e:
        print(f"❌ Error validating API key: {e}")
        return
    
    # Check if outputs directory exists
    outputs_dir = Path(__file__).parent / 'outputs'
    outputs_dir.mkdir(exist_ok=True)
    print(f"✅ Output directory ready: {outputs_dir}")
    
    print("\n🎯 Bubbles is ready to help you generate README files!")
    print("💡 You can now:")
    print("   1. Run the web interface: streamlit run ui/app.py")
    print("   2. Use the generator programmatically")
    print("   3. Generate README files via command line")
    
    print("\n" + "=" * 60)
    
    # Ask user what they want to do
    print("\nChoose an option:")
    print("1. Launch Web Interface (Streamlit)")
    print("2. Generate README via Command Line")
    print("3. Exit")
    
    try:
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            launch_web_interface()
        elif choice == '2':
            generate_readme_cli()
        elif choice == '3':
            print("👋 Goodbye!")
        else:
            print("❌ Invalid choice. Please run the script again.")
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")

def launch_web_interface():
    """Launch the Streamlit web interface."""
    print("\n🌐 Launching Streamlit web interface...")
    print("Opening browser at: http://localhost:8501")
    
    try:
        import subprocess
        import webbrowser
        import time
        
        # Launch Streamlit in a subprocess
        script_path = os.path.join(os.path.dirname(__file__), 'ui', 'app.py')
        
        # Start Streamlit server
        process = subprocess.Popen([
            sys.executable, '-m', 'streamlit', 'run', script_path, 
            '--server.port', '8501', '--server.headless', 'true'
        ])
        
        print("⏳ Waiting for server to start...")
        time.sleep(3)  # Give server time to start
        
        # Open browser
        webbrowser.open('http://localhost:8501')
        
        print("✅ Streamlit server started successfully!")
        print("💡 Press Ctrl+C to stop the server")
        
        # Keep the process running
        try:
            process.wait()
        except KeyboardInterrupt:
            print("\n🛑 Stopping Streamlit server...")
            process.terminate()
            process.wait()
            print("👋 Server stopped!")
            
    except Exception as e:
        print(f"❌ Error launching web interface: {e}")
        print("💡 You can manually run: streamlit run ui/app.py")

def generate_readme_cli():
    """Generate README files via command line interface."""
    try:
        from .generator import READMEGenerator
        
        generator = READMEGenerator()
        
        print("\n📝 Command Line README Generator")
        print("-" * 40)
        
        # Get project description
        project_description = input("Describe your project: ").strip()
        
        if not project_description:
            print("❌ Please provide a project description!")
            return
        
        # Validate description
        if not generator.validate_project_description(project_description):
            print("❌ Please provide a more detailed project description!")
            print("💡 Try describing what your project does, e.g., 'a task manager app' or 'a chatbot'")
            return
        
        print("\n🎯 Generation Options:")
        print("1. Generate Full Project Guide (all README files)")
        print("2. Generate Specific README (backend, frontend, api, database)")
        
        choice = input("\nEnter your choice (1 or 2): ").strip()
        
        if choice == '1':
            print("\n🤖 Generating complete project guide...")
            results = generator.generate_full_project_readme(project_description)
            generator.save_readme_files(results)
            
            print(f"\n✅ Generated {len(results)} README files:")
            for filename in results.keys():
                print(f"   - {filename}")
            
            print(f"\n📁 Files saved to: {os.path.join(os.path.dirname(__file__), 'outputs')}")
            
        elif choice == '2':
            readme_type = input("Enter README type (backend/frontend/api/database): ").strip().lower()
            if readme_type not in ['backend', 'frontend', 'api', 'database']:
                print("❌ Invalid README type!")
                return
            
            print(f"\n🤖 Generating {readme_type} README...")
            content = generator.generate_specific_readme(project_description, readme_type)
            
            # Save the file
            filename = f"README-{readme_type}.md"
            file_path = os.path.join(os.path.dirname(__file__), 'outputs', filename)
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            print(f"\n✅ Generated {filename}")
            print(f"📁 File saved to: {file_path}")
            
        else:
            print("❌ Invalid choice!")
            
    except Exception as e:
        print(f"❌ Error generating README: {e}")

if __name__ == "__main__":
    main()