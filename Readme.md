# Bubbles 🚀

### The AI-Powered Setup Guide Generator for First-Time Vibe Coders

Bubbles helps first-time developers go from zero to coding in minutes. Tell it what you're building, and it instantly generates a complete, personalized setup guide — no experience needed.

---

## The Problem

Starting a new project is overwhelming for beginners. Which tools do you install? What goes in the backend? How do you set up a database? Most tutorials assume you already know things you don't.

**Bubbles solves this.** You describe your idea in plain English. It generates everything you need to get started — instantly.

---

## What Bubbles Does

- 💬 **Chat Interface** — Type what you want to build in plain English
- ⚡ **Instant Guides** — Generates a full setup guide in seconds
- 📄 **Auto README Generator** — Creates separate README files for:
  - `README.md` — Project overview
  - `README-backend.md` — Server, API routes, and logic
  - `README-frontend.md` — UI framework, components, and styling
  - `README-api.md` — API endpoints, authentication, and keys
  - `README-database.md` — Database schema, tables, and setup
- 🎯 **Beginner-Friendly** — Plain English explanations, no jargon

---

## How It Works

```
User types:  "I want to build a task manager app with user login"
                            ↓
           Bubbles reads the input
                            ↓
         AI generates a full personalized guide
                            ↓
    Downloads: README + Backend + Frontend + API + Database files
```

---

## Tech Stack

| Layer       | Tool                          |
|-------------|-------------------------------|
| Language    | Python 3.11+                  |
| AI Model    | OpenAI GPT-3.5 Turbo          |
| API Server  | FastAPI                       |
| Frontend    | Streamlit (MVP)               |
| Database    | File-based (for now)          |
| Deployment  | Local development             |

---

## Project Structure

```
ai-bubbles-mvp/
├── vibestart/                 # Main application package
│   ├── main.py               # Entry point — runs the app
│   ├── chatbot.py            # Core AI logic — talks to OpenAI
│   ├── generator.py          # README generation engine
│   ├── templates/            # Prompt templates for each README type
│   │   ├── backend_prompt.py
│   │   ├── frontend_prompt.py
│   │   ├── api_prompt.py
│   │   └── database_prompt.py
│   ├── outputs/              # Generated README files saved here
│   │   ├── README.md
│   │   ├── README-backend.md
│   │   ├── README-frontend.md
│   │   ├── README-api.md
│   │   └── README-database.md
│   └── ui/                   # Frontend chat interface
│       └── app.py            # Streamlit UI
├── .env                      # API keys (never commit this)
├── .env.example              # Template for env variables
├── requirements.txt          # Python dependencies
└── Readme.md                 # This file
```

---

## Getting Started

### Prerequisites
- Python 3.11+ installed → [python.org](https://python.org)
- VS Code installed → [code.visualstudio.com](https://code.visualstudio.com)
- An OpenAI API key → [platform.openai.com/api-keys](https://platform.openai.com/api-keys)

---

### Step 1 — Clone the repo
```bash
git clone https://github.com/yourusername/ai-bubbles-mvp.git
cd ai-bubbles-mvp
```

### Step 2 — Create a virtual environment
```bash
python -m venv .venv

# Activate it:
source .venv/bin/activate        # Mac / Linux
.venv\Scripts\activate           # Windows
```

### Step 3 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Add your API key
```bash
cp .env.example .env
```
Open `.env` and fill it in:
```
OPENAI_API_KEY=your_openai_api_key_here
```

### Step 5 — Run the app
```bash
# Option 1: Launch the web interface
streamlit run vibestart/ui/app.py

# Option 2: Run the main application
python vibestart/main.py
```
Your browser will open automatically at `http://localhost:8501`

---

## Using Bubbles

Once the app is running, you'll see a chat window. Here's what you can type:

### Generate a full project guide
```
I want to build a CRM tool for small businesses with user login and a dashboard
```

### Generate specific README files
```
Create a backend README for a FastAPI app with PostgreSQL
```
```
Create a frontend README for a React app with Tailwind CSS
```
```
Create an API README for an app that uses Stripe and sends emails
```
```
Create a database README for a task manager with users, tasks, and teams
```

### Ask setup questions
```
What VS Code extensions do I need for Python?
```
```
How do I set up a virtual environment?
```
```
What is a REST API?
```

---

## Example Output

**User types:**
> "I want to build a chatbot for customer support for small businesses"

**Bubbles generates:**

| File | Contents |
|------|----------|
| `README.md` | Project overview, tech stack, how to run |
| `README-backend.md` | FastAPI setup, routes, chatbot logic |
| `README-frontend.md` | Streamlit/React UI, chat components |
| `README-api.md` | OpenAI API setup, rate limits, error handling |
| `README-database.md` | Conversation history schema, file-based storage |

All files download instantly to your project folder.

---

## Environment Variables

```
OPENAI_API_KEY=your_key_here        # Required — get from platform.openai.com
SUPABASE_URL=your_supabase_url      # Optional — for saving chat history (future)
SUPABASE_KEY=your_supabase_anon_key # Optional — for saving chat history (future)
ENVIRONMENT=development             # Optional — development or production
OPENAI_MODEL=gpt-3.5-turbo          # Optional — which OpenAI model to use
```

---

## Dependencies

```
openai>=1.30.0              # OpenAI SDK
fastapi>=0.110.0           # API server
uvicorn[standard]>=0.29.0  # Run FastAPI
streamlit>=1.33.0          # Chat UI
python-dotenv>=1.0.0       # Load .env file
pydantic>=2.8.0            # Data validation
httpx>=0.27.0              # HTTP requests
pytest>=8.0.0              # Testing
black>=24.0.0              # Code formatting
ruff>=0.4.0                # Linting
```

Install all at once:
```bash
pip install -r requirements.txt
```

---

## Running the Application

### Web Interface (Recommended)
```bash
streamlit run vibestart/ui/app.py
```
- Opens a beautiful web interface in your browser
- Chat-based interaction
- Download generated files directly
- Perfect for beginners

### Command Line Interface
```bash
python vibestart/main.py
```
- Interactive command line interface
- Generate README files via text input
- Great for automation and scripting

### Programmatic Usage
```python
from vibestart.generator import READMEGenerator

generator = READMEGenerator()
results = generator.generate_full_project_readme("I want to build a task manager app")
generator.save_readme_files(results)
```

---

## Troubleshooting

### Common Issues

**"OpenAI API key not found"**
- Make sure you've created a `.env` file
- Verify your API key is correctly copied from OpenAI
- Check that the `.env` file is in the correct location

**"Invalid API key"**
- Double-check your API key from [OpenAI Platform](https://platform.openai.com/api-keys)
- Ensure there are no extra spaces in the `.env` file
- Make sure your OpenAI account has credits available

**"Module not found" errors**
- Ensure you've activated your virtual environment
- Run `pip install -r requirements.txt` again
- Check that Python is correctly installed

**Streamlit won't start**
- Make sure Streamlit is installed: `pip install streamlit`
- Try running with: `python -m streamlit run vibestart/ui/app.py`

### Getting Help

1. Check the [OpenAI API documentation](https://platform.openai.com/docs)
2. Review the error messages in your terminal
3. Ensure all dependencies are installed
4. Verify your Python environment is set up correctly

---

## Contributing

Pull requests are welcome. For major changes, open an issue first to discuss what you'd like to change.

1. Fork the repo
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## Roadmap

### MVP (Now)
- [x] Chat interface with Streamlit
- [x] Generate full project README
- [x] Generate Backend README
- [x] Generate Frontend README
- [x] Generate API README
- [x] Generate Database README
- [x] Download generated files

### V2
- [ ] User accounts and saved projects
- [ ] Choose your tech stack before generating
- [ ] Generate actual starter code, not just READMEs
- [ ] VS Code extension version
- [ ] Support for more languages (JavaScript, Go, Rust)

### V3
- [ ] Multi-agent mode — separate agents for each README section
- [ ] GitHub integration — push generated files directly to a repo
- [ ] Team collaboration features for enterprise clients

---

## License

MIT License — free to use, modify, and distribute.

---

## Author

Built by [Your Name]
> "Making vibe coding accessible to everyone — one README at a time."

---

*If this helped you, give it a ⭐ on GitHub!*

---

## Quick Start Example

Here's a complete example to get you started:

1. **Set up your environment:**
   ```bash
   git clone https://github.com/yourusername/ai-bubbles-mvp.git
   cd ai-bubbles-mvp
   python -m venv .venv
   source .venv/bin/activate  # or .venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```

2. **Configure your API key:**
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   ```

3. **Launch the application:**
   ```bash
   streamlit run vibestart/ui/app.py
   ```

4. **Start generating!** Try typing:
   ```
   I want to build a personal blog with user registration and a dashboard
   ```

5. **Download your files** and start coding!

That's it! You now have a complete setup guide for your project. 🎉