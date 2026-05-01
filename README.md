# 🤖 Vera — magicpin AI Marketing Assistant Bot

> Submission for the **magicpin AI Challenge**
> An intelligent bot that generates personalized marketing messages for magicpin merchants using real-time business signals.

---

## 📌 What is Vera?

Vera is an AI-powered marketing assistant that plugs into the magicpin platform. Given a merchant's business context — their performance data, active offers, customer signals, and review themes — Vera generates a short, personalized, and actionable message to send to their customers.

No generic blasts. Every message is tailored to what's actually happening with that business right now.

---

## 🏗️ Architecture

```
magicpin Platform
      │
      ├──▶ POST /v1/context   →  Vera stores merchant data
      ├──▶ POST /v1/reply     →  Vera generates personalized message
      └──▶ GET  /v1/healthz   →  Health check
                │
                ▼
         FastAPI Server (Vera)
                │
                ▼
         Gemini API (gemini-1.5-flash)
```

---

## ⚙️ Tech Stack

| Layer | Technology |
|---|---|
| API Framework | FastAPI |
| LLM Provider | Google Gemini (gemini-1.5-flash) |
| LLM Integration | LangChain + langchain-google-genai |
| Server | Uvicorn |
| Deployment | Render / Railway |

---

## 📁 Project Structure

```
Magic_pin_Bot/
├── main.py               # FastAPI bot server (Vera)
├── judge_simulator.py    # magicpin's test/evaluation script
├── merchant_seed.json    # Sample merchant data for testing
├── requirements.txt      # Python dependencies
├── .env                  # API keys (never commit this)
└── README.md
```

---

## 🚀 Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/magicpin-vera-bot.git
cd magicpin-vera-bot
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up your API key

Create a `.env` file in the project root:

```
GOOGLE_API_KEY="your_gemini_api_key_here"
```

Get a free Gemini API key at [aistudio.google.com](https://aistudio.google.com).

### 5. Run the bot

```bash
uvicorn main:app --reload --port 8000
```

### 6. Verify it's running

```bash
curl http://localhost:8000/v1/healthz
# Expected: {"status": "ok"}
```

### 7. Run the judge simulator

```bash
python judge_simulator.py
```

---

## 🌐 Deployment on Render

### Step 1: Push to GitHub

```bash
git init
git add .
git commit -m "initial commit"
git remote add origin https://github.com/your-username/your-repo.git
git push -u origin main
```

> ⚠️ Make sure `.env` is in your `.gitignore` — never push your API key.

### Step 2: Create a new Web Service on Render

1. Go to [render.com](https://render.com) and sign up
2. Click **New → Web Service**
3. Connect your GitHub repository
4. Configure the service:

| Setting | Value |
|---|---|
| Environment | Python |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `uvicorn main:app --host 0.0.0.0 --port 8000` |

### Step 3: Add your environment variable

In Render dashboard → **Environment** tab → Add:

```
GOOGLE_API_KEY = your_gemini_api_key_here
```

### Step 4: Deploy

Click **Deploy**. Once live, your bot URL will be something like:
```
https://your-bot-name.onrender.com
```

Update `BOT_URL` in the judge simulator config to this URL and run the tests again.

---

## 🌐 Deployment on Railway (Alternative)

1. Go to [railway.app](https://railway.app) and sign up
2. Click **New Project → Deploy from GitHub**
3. Select your repository
4. Go to **Variables** → add `GOOGLE_API_KEY`
5. Go to **Settings** → set Start Command:
   ```
   uvicorn main:app --host 0.0.0.0 --port 8000
   ```
6. Railway auto-deploys on every push to main

---

## 📦 requirements.txt

Make sure your `requirements.txt` includes:

```
fastapi
uvicorn
langchain
langchain-google-genai
python-dotenv
```

Generate it automatically with:

```bash
pip freeze > requirements.txt
```

---

## 🔌 API Endpoints

### `GET /v1/healthz`
Health check — confirms the bot is running.

**Response:**
```json
{ "status": "ok" }
```

---

### `POST /v1/context`
Receives merchant context from magicpin and stores it.

**Request body:**
```json
{
  "context_id": "m_001",
  "payload": {
    "identity": { "name": "Dr. Meera's Dental Clinic", ... },
    "signals": ["stale_posts:22d", "ctr_below_peer_median"],
    "performance": { "views": 2410, "ctr": 0.021 },
    ...
  }
}
```

**Response:**
```json
{ "accepted": true }
```

---

### `POST /v1/reply`
Generates a personalized marketing message for the merchant.

**Request body:**
```json
{
  "context_id": "m_001",
  "trigger": "stale_posts"
}
```

**Response:**
```json
{
  "message": "Meera, your profile views are up 18% but your last post was 22 days ago — let's keep that momentum going!",
  "cta": "Post Now",
  "rationale": "Leveraging positive view delta while addressing the stale content signal to drive engagement."
}
```

---

## 🔐 Security Notes

- Never hardcode API keys in `main.py`
- Always use `.env` for secrets locally
- Use environment variables in Render/Railway for production
- Add `.env` to `.gitignore` before pushing to GitHub:

```
# .gitignore
.env
venv/
__pycache__/
```

---

## 👤 Author

Built for the magicpin AI Challenge.
