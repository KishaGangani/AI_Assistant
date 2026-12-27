# AI Personal Assistant

A lightweight Flask web application powered by the Groq API that provides two core features:

- **Ask Anything** (`/ask`): Answer general questions using `openai/gpt-oss-120b`.
- **Summarize Email** (`/summarize`): Summarize pasted email text in 2–3 sentences using `llama-3.3-70b-versatile`.

## Project Structure

```
AI_Assistant/
├── main.py              # Flask server and Groq API routes
├── requirements.txt     # Python dependencies
├── .env.example         # Example environment variables template
├── .gitignore           # Excludes .env, caches, venv, and editor files
├── templates/
│   └── index.html       # Web interface
└── static/
    └── style.css        # Styling
```

## Setup & Run Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/KishaGangani/AI_Assistant.git
   cd AI_Assistant
   ```

2. **Create and activate a virtual environment** (optional, recommended)
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   Copy `.env.example` to `.env` and add your Groq API key:
   ```bash
   copy .env.example .env   # Windows
   # or: cp .env.example .env  (macOS / Linux)
   ```
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

5. **Run the app**
   ```bash
   python main.py
   ```
   Open `http://127.0.0.1:5000` in your browser.

## API Endpoints

| Route | Method | Form Field | Description |
|-------|--------|------------|-------------|
| `/` | `GET` | — | Renders the main web UI |
| `/ask` | `POST` | `question` | Returns an AI-generated answer as JSON |
| `/summarize` | `POST` | `email` | Returns a 2–3 sentence email summary as JSON |

## Security Note

Never commit your `.env` file or expose your `GROQ_API_KEY` publicly.
