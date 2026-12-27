# AI Personal Assistant

**Live Demo:** https://kisha-ai-assistant.streamlit.app/

An AI-powered web application built with **Streamlit** and **Flask** using the **Groq API**, providing two everyday productivity tools:

- **Ask Anything**: Answer general questions using `openai/gpt-oss-120b`.
- **Summarize Email**: Condense pasted email text into a 2–3 sentence summary using `llama-3.3-70b-versatile`.

## Project Structure

```
AI_Assistant/
├── streamlit_app.py     # Streamlit web application (for Streamlit Community Cloud)
├── main.py              # Flask web server and REST API routes
├── requirements.txt     # Python dependencies
├── .env.example         # Example environment variables template
├── .gitignore           # Excludes .env, .streamlit/secrets.toml, caches, and editor files
├── templates/
│   └── index.html       # Flask web interface
└── static/
    └── style.css        # Flask styling
```

## Run Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/KishaGangani/AI_Assistant.git
   cd AI_Assistant
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure your Groq API key**
   Copy `.env.example` to `.env` and add your key:
   ```bash
   copy .env.example .env   # Windows
   # or: cp .env.example .env  (macOS / Linux)
   ```
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

4. **Run the Streamlit app**
   ```bash
   streamlit run streamlit_app.py
   ```

   *(Or run the Flask version instead:)*
   ```bash
   python main.py
   ```

## Deploy on Streamlit Community Cloud

1. Push this repository to GitHub (make sure `.env` is **not** committed).
2. Go to [share.streamlit.io](https://share.streamlit.io/) and click **New app**.
3. Select repository `KishaGangani/AI_Assistant`, branch `main`, and main file path `streamlit_app.py`.
4. Open **Advanced settings → Secrets** and add:
   ```toml
   GROQ_API_KEY = "your_groq_api_key_here"
   ```
5. Click **Deploy!**

## Flask API Endpoints

| Route | Method | Form Field | Description |
|-------|--------|------------|-------------|
| `/` | `GET` | — | Renders the Flask web UI |
| `/ask` | `POST` | `question` | Returns an AI-generated answer as JSON |
| `/summarize` | `POST` | `email` | Returns a 2–3 sentence email summary as JSON |

## Security Note

Never commit your `.env` file, `.streamlit/secrets.toml`, or expose your `GROQ_API_KEY` publicly.
