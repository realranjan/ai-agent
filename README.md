# ✈️🧳 AI Travel Agent — Powered by LangGraph & Google Gemini

> An intelligent, multi-agent travel assistant that finds real-time flights and hotels, generates a beautiful travel plan, and emails it directly to your inbox — all from a single natural language query.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.38%2B-FF4B4B?logo=streamlit&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-0.2%2B-00A67E?logo=langchain&logoColor=white)
![Gemini](https://img.shields.io/badge/Google%20Gemini-2.5%20Flash%20Lite-4285F4?logo=google&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 🌟 Features

| Feature | Description |
|---|---|
| 🤖 **Multi-Agent Architecture** | Uses LangGraph's stateful graph to orchestrate tool-calling, reasoning, and email generation as separate agents |
| 🔍 **Real-Time Flight Search** | Fetches live flight data from Google Flights via SerpApi (prices, airlines, durations, booking links) |
| 🏨 **Real-Time Hotel Search** | Fetches live hotel data from Google Hotels via SerpApi (ratings, prices, amenities, website links) |
| ✉️ **Email Automation** | Converts travel results into a beautifully formatted HTML email and sends it via Gmail SMTP |
| 🧠 **Powered by Gemini** | Uses Google's Gemini 2.5 Flash Lite model for both tool orchestration and email HTML generation |
| 👤 **Human-in-the-Loop** | Gives users control — review results before choosing to send via email |
| 💾 **Stateful Memory** | Remembers conversation context using LangGraph's `MemorySaver` checkpointer |

---

## 🏗️ Architecture

The application is built using **LangGraph**, a framework for building stateful, multi-actor AI applications. The agent operates as a directed graph with three core nodes:

```mermaid
graph TD;
    __start__([User Query]) --> call_tools_llm
    call_tools_llm -->|has tool calls| invoke_tools
    invoke_tools --> call_tools_llm
    call_tools_llm -->|no more tools| email_sender
    email_sender --> __end__([Done])
```

| Node | Role | Model Used |
|---|---|---|
| `call_tools_llm` | Reads the user's query, decides which tools to call (flights, hotels, or both), and synthesizes a final travel summary | `gemini-2.5-flash-lite` |
| `invoke_tools` | Executes the selected tools (`flights_finder`, `hotels_finder`) against SerpApi and returns structured results | — |
| `email_sender` | Converts the travel summary into clean HTML and sends it via Gmail SMTP | `gemini-2.5-flash-lite` (temp=0.1) |

---

## 🚀 Quick Start

### Prerequisites

- **Python 3.10+** installed on your system
- **pip** (comes with Python)
- A **Gmail account** with 2-Step Verification enabled

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/ai-travel-agent.git
cd ai-travel-agent
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

Or if using Poetry:

```bash
poetry install
poetry shell
```

### 3. Set Up Environment Variables

Create a `.env` file in the root directory:

```env
GOOGLE_API_KEY=your_google_api_key
SERPAPI_API_KEY=your_serpapi_api_key
GMAIL_APP_PASSWORD=your_gmail_app_password

# Optional — Observability (LangSmith)
LANGCHAIN_API_KEY=your_langchain_api_key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=ai_travel_agent
```

> ⚠️ **Never commit your `.env` file to GitHub.** It is already included in `.gitignore`.

### 4. Run the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

---

## 🔑 API Keys — How to Get Each One

### 1. Google Gemini API Key (Required) — **FREE**

The Gemini API powers the AI brain of this application. The free tier gives you **1,000 requests/day** and **250,000 tokens/minute**.

| Step | Action |
|------|--------|
| 1 | Go to [Google AI Studio](https://aistudio.google.com/apikey) |
| 2 | Sign in with your Google account |
| 3 | Click **"Create API Key"** |
| 4 | Select any Google Cloud project (or create one — it's free) |
| 5 | Copy the API key |
| 6 | Paste it in your `.env` file as `GOOGLE_API_KEY=your_key_here` |

> 💡 **Free Tier Limits (Gemini 2.5 Flash Lite):** 1,000 requests/day • 15 requests/min • 250,000 tokens/min

---

### 2. SerpApi Key (Required) — **FREE (100 searches/month)**

SerpApi provides real-time data from Google Flights and Google Hotels. The free plan includes **100 searches per month**.

| Step | Action |
|------|--------|
| 1 | Go to [serpapi.com](https://serpapi.com/) and sign up |
| 2 | After signing in, go to [serpapi.com/manage-api-key](https://serpapi.com/manage-api-key) |
| 3 | Copy your **Private API Key** |
| 4 | Paste it in your `.env` file as `SERPAPI_API_KEY=your_key_here` |

> 💡 **Tip:** Each travel query uses ~2 searches (1 for flights + 1 for hotels), so you get ~50 full queries per month on the free plan.

---

### 3. Gmail App Password (Required for Email) — **FREE**

The app sends travel plan emails through your Gmail account using SMTP. This requires a one-time **App Password** setup.

| Step | Action |
|------|--------|
| 1 | Go to [myaccount.google.com/security](https://myaccount.google.com/security) |
| 2 | Under **"How you sign in to Google"**, enable **2-Step Verification** (if not already on) |
| 3 | Go to [myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords) |
| 4 | Enter app name as `AI Travel Agent` and click **Create** |
| 5 | Google will display a **16-character password** (e.g., `abcd efgh ijkl mnop`) |
| 6 | Copy it and paste into `.env` as `GMAIL_APP_PASSWORD=abcdefghijklmnop` (remove the spaces) |

> ⚠️ **Important:** When using the app, the **"Sender Email"** field must be your Gmail address (the one you generated the App Password for).

---

### 4. LangChain API Key (Optional) — **FREE**

This enables **LangSmith** tracing for debugging and monitoring your agent's tool calls, LLM responses, and execution flow.

| Step | Action |
|------|--------|
| 1 | Go to [smith.langchain.com](https://smith.langchain.com/) and sign up |
| 2 | Go to **Settings** → **API Keys** → **Create API Key** |
| 3 | Copy the key |
| 4 | Paste it in your `.env` file as `LANGCHAIN_API_KEY=your_key_here` |

---

## 📖 Usage Guide

### Making a Travel Query

Once the app is running, enter a natural language travel request. Be specific with:
- ✅ **Departure and arrival cities** (IATA codes help: JFK, LHR, CDG, etc.)
- ✅ **Travel dates** (must be in the future!)
- ✅ **Number of travelers**
- ✅ **Hotel preferences** (star rating, location)

#### Example Queries

```
I want to travel from New York (JFK) to London (LHR) departing on
October 10, 2026 and returning October 17, 2026 for 2 adults.
Find me flights and 4-star hotels in London.
```

```
Find me flights from Los Angeles (LAX) to Tokyo (HND) departing
November 5, 2026 returning November 15, 2026 for 1 adult.
Also find me top-rated hotels in Tokyo.
```

### Sending Results via Email

1. After results appear, select **"Yes"** under "Send via email?"
2. Fill in:
   - **Sender Email:** Your Gmail address (the one with the App Password)
   - **Receiver Email:** Any email address you want to send to
   - **Subject:** Custom subject line
3. Click **Send Email** — the AI will convert results to HTML and deliver it to the inbox!

---

## 📁 Project Structure

```
ai-travel-agent/
├── app.py                          # Streamlit UI — main entry point
├── agents/
│   ├── __init__.py
│   ├── agent.py                    # Core LangGraph agent (LLM + tools + email)
│   └── tools/
│       ├── flights_finder.py       # Google Flights tool via SerpApi
│       └── hotels_finder.py        # Google Hotels tool via SerpApi
├── images/
│   └── ai-travel.png               # Sidebar image
├── .env                            # API keys (DO NOT COMMIT)
├── .gitignore
├── pyproject.toml                  # Python dependencies (Poetry)
├── poetry.lock
├── LICENSE
└── README.md
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| [Python 3.10+](https://www.python.org/) | Core programming language |
| [Streamlit](https://streamlit.io/) | Web UI framework for the chatbot interface |
| [LangGraph](https://github.com/langchain-ai/langgraph) | Stateful multi-agent orchestration framework |
| [LangChain](https://www.langchain.com/) | LLM abstraction layer and tool integration |
| [Google Gemini](https://ai.google.dev/) | Large Language Model for reasoning and HTML generation |
| [SerpApi](https://serpapi.com/) | Real-time Google Flights & Hotels data |
| [Gmail SMTP](https://support.google.com/mail/answer/7126229) | Email delivery (built-in Python `smtplib`) |

---

## 🧪 Troubleshooting

| Issue | Solution |
|---|---|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` or `poetry install` |
| `RESOURCE_EXHAUSTED` from Gemini | You've hit the free tier rate limit. Wait 60 seconds and retry |
| `400 Bad Request` from SerpApi | Make sure your travel dates are **in the future** |
| `tool_use_failed` / hallucinated tools | Restart Streamlit — the agent's session state may be stale |
| `Authentication failed` on email | Verify your Gmail App Password is correct and 2FA is enabled |
| Pydantic v1 deprecation warnings | These are cosmetic warnings from LangChain and do not affect functionality |

---

## 📄 License

Distributed under the **MIT License**. See `LICENSE` for more information.

---

## 🙏 Acknowledgments

- [LangGraph](https://github.com/langchain-ai/langgraph) by LangChain for the agent orchestration framework
- [SerpApi](https://serpapi.com/) for real-time Google search data
- [Google Gemini](https://ai.google.dev/) for the LLM powering the agent
- [Streamlit](https://streamlit.io/) for the beautiful web interface

---

## ☁️ Deployment Guide

### Option A: Deploy to Streamlit Community Cloud (Recommended — FREE)

Streamlit apps deploy best on **Streamlit Community Cloud**, which is free and supports Python natively.

| Step | Action |
|------|--------|
| 1 | Push your code to a **public GitHub repository** (make sure `.env` is in `.gitignore`!) |
| 2 | Go to [share.streamlit.io](https://share.streamlit.io/) and sign in with GitHub |
| 3 | Click **"New app"** → select your repo, branch (`main`), and main file (`app.py`) |
| 4 | Click **"Advanced settings"** → paste your environment variables (from `.env`) into the **Secrets** field in TOML format: |

```toml
GOOGLE_API_KEY = "your_key"
SERPAPI_API_KEY = "your_key"
GMAIL_APP_PASSWORD = "your_app_password"
LANGCHAIN_API_KEY = "your_key"
LANGCHAIN_TRACING_V2 = "true"
LANGCHAIN_PROJECT = "ai_travel_agent"
```

| Step | Action |
|------|--------|
| 5 | Click **Deploy** — your app will be live at `https://your-app.streamlit.app` in ~2 minutes! |

> 💡 **Tip:** Streamlit Cloud automatically installs from `requirements.txt`, so make sure it's up to date.

---

### Option B: Deploy to Vercel (Advanced)

Vercel is primarily designed for frontend/Node.js apps, but you can deploy a Streamlit app using a **Docker-based** approach or a **serverless Python API** pattern.

#### Method: Using Vercel + Docker

| Step | Action |
|------|--------|
| 1 | Create a `Dockerfile` in your project root (see below) |
| 2 | Install the [Vercel CLI](https://vercel.com/docs/cli): `npm i -g vercel` |
| 3 | Run `vercel` in your project directory and follow the prompts |
| 4 | Add environment variables in **Vercel Dashboard → Settings → Environment Variables** |
| 5 | Deploy with `vercel --prod` |

**Dockerfile:**

```dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

**vercel.json:**

```json
{
  "version": 2,
  "builds": [
    {
      "src": "Dockerfile",
      "use": "@vercel/static-build"
    }
  ]
}
```

> ⚠️ **Note:** Vercel's serverless functions have a **10-second timeout** on the free tier, which may not be enough for LLM + API calls. Streamlit Community Cloud or Railway.app are better alternatives for this type of app.

---

### Option C: Deploy to Railway.app (Alternative — FREE Tier)

[Railway](https://railway.app/) supports Python apps natively and is great for full-stack AI apps.

| Step | Action |
|------|--------|
| 1 | Sign up at [railway.app](https://railway.app/) |
| 2 | Click **"New Project" → "Deploy from GitHub Repo"** |
| 3 | Select your repository |
| 4 | Add environment variables in the **Variables** tab |
| 5 | Set the **Start Command** to `streamlit run app.py --server.port=$PORT --server.address=0.0.0.0` |
| 6 | Deploy! Railway gives you a public URL automatically |

---

## 🎤 Hackathon Q&A Preparation

Below are common questions judges and mentors ask about AI/LLM-based projects, along with strong answers tailored to this project.

---

### 🧠 Architecture & Design

**Q1: Why did you choose LangGraph over a simple LLM API call?**

> LangGraph gives us **stateful, multi-step agent orchestration**. Unlike a single API call, our agent can dynamically decide which tools to invoke, call multiple APIs in sequence, accumulate results across turns, and conditionally branch to email generation — all while maintaining conversation memory. This is critical for a travel agent that needs to search flights AND hotels and then synthesize results into a coherent plan.

**Q2: How does your agent decide which tools to call?**

> The LLM (Gemini 2.5 Flash Lite) receives the user's natural language query along with tool schemas (function signatures + descriptions). It analyzes the query and generates structured `tool_calls` — for example, if a user asks for "flights and hotels," the model outputs two parallel tool calls: `flights_finder` and `hotels_finder`. LangGraph's conditional edges route these to the `invoke_tools` node, and the results loop back to the LLM for synthesis.

**Q3: Why two separate LLM calls instead of one?**

> We use **two specialized LLM instances** with different configurations:
> - **Tool Agent** (`temperature=default`): Creative enough to understand diverse user queries and generate rich travel summaries with prices, links, and logos.
> - **Email Agent** (`temperature=0.1`): Highly deterministic to produce clean, valid HTML output that renders correctly in email clients.
>
> This separation of concerns follows the **"right tool for the right job"** principle.

**Q4: What is the "Human-in-the-Loop" feature?**

> LangGraph's `interrupt_before=['email_sender']` pauses execution before sending the email, returning control to the user. They can review the travel plan, decide whether to email it, choose recipients, and customize the subject line. This prevents unwanted automated emails and gives users full control over their data.

---

### 🔧 Technical Implementation

**Q5: How do you handle API failures gracefully?**

> Every external API call is wrapped in try/except blocks. If SerpApi returns a `400 Bad Request` (e.g., past dates, invalid parameters), the error message is passed back to the LLM as a `ToolMessage`, and the agent can retry or inform the user. We also sanitize inputs — for example, stripping non-numeric characters from `hotel_class` to prevent API rejections.

**Q6: How do you manage token limits?**

> We implemented **response trimming** — the raw SerpApi JSON contains massive amounts of data (images, reviews, nearby landmarks, metadata). We extract only essential fields (name, price, rating, duration, booking links) before passing results to the LLM. This reduces token usage by ~80% and keeps us well within free-tier limits.

**Q7: What model are you using and why?**

> **Google Gemini 2.5 Flash Lite** — chosen for three reasons:
> 1. **Generous free tier**: 1,000 requests/day, 250K tokens/minute
> 2. **Excellent tool-calling**: Gemini natively supports function calling with structured JSON output
> 3. **Speed**: Flash Lite is optimized for low-latency responses, critical for a real-time travel assistant

**Q8: How does the email system work?**

> We use **Gmail SMTP** (Python's built-in `smtplib`) with App Passwords. The flow is:
> 1. The Email Agent LLM converts the markdown travel summary into clean HTML
> 2. We strip any code fences the LLM might add
> 3. We construct a MIME multipart email with the HTML body
> 4. We authenticate via SMTP_SSL on port 465 and deliver the email
>
> This approach requires **zero third-party email services** — no SendGrid, no Resend, no domain verification.

---

### 📊 Data & APIs

**Q9: Where does the flight and hotel data come from?**

> We use **SerpApi**, which provides a structured API wrapper around Google Flights and Google Hotels. This gives us real-time pricing, airline logos, hotel ratings, amenities, and booking links — the same data you'd see on google.com/flights and google.com/travel.

**Q10: Is the data real-time or cached?**

> **100% real-time.** Every query hits the live Google Flights and Google Hotels APIs through SerpApi. Prices, availability, and ratings are current as of the moment you search. There is no caching layer.

**Q11: How many API calls does a single query use?**

> A typical query uses **2 SerpApi calls** (1 for flights + 1 for hotels) and **2 Gemini calls** (1 for tool orchestration/synthesis + 1 for HTML email generation). On the free tier, this means you can run ~50 full travel queries per month on SerpApi and ~500/day on Gemini.

---

### 🚀 Scalability & Future Scope

**Q12: How would you scale this for production?**

> Several improvements for production:
> - **Persistent memory**: Replace `MemorySaver` (in-memory) with a database-backed checkpointer (PostgreSQL, Redis)
> - **Streaming responses**: Use LangGraph's streaming API to show results as they arrive instead of waiting for all tools
> - **Caching**: Add a Redis cache layer for repeated queries (same route + dates)
> - **Rate limiting**: Implement per-user rate limiting to prevent API abuse
> - **Authentication**: Add user login (OAuth) to personalize travel preferences

**Q13: What features would you add next?**

> - 🚗 **Car rental integration** (SerpApi supports Google's car rental search)
> - 🗺️ **Interactive map** showing hotel locations using Streamlit's map component
> - 💬 **Multi-turn conversation** — ask follow-up questions like "Show me cheaper options" or "What about 5-star hotels?"
> - 📅 **Calendar integration** — automatically add flights to Google Calendar
> - 🌐 **Multi-language support** — Gemini supports 100+ languages natively
> - 💳 **Price alerts** — notify users when prices drop for their saved routes

**Q14: What was the biggest technical challenge?**

> Adapting the tool-calling interface across different LLM providers. We originally built this for OpenAI (GPT-4o), but during development we migrated through **Groq → Gemini**, and each provider handles function calling slightly differently:
> - OpenAI wraps tool args in a `params` object; Llama/Groq sends them flat
> - Groq's free tier had strict 6K TPM limits requiring aggressive response trimming
> - Gemini occasionally wraps HTML output in code fences requiring post-processing
>
> We solved each of these with defensive coding: flat schemas, input sanitization, and output stripping.

**Q15: Why not just use ChatGPT directly?**

> ChatGPT (OpenAI) is a paid service ($20/month for GPT-4). Our entire stack runs on **100% free APIs**:
> - Gemini: Free (1,000 req/day)
> - SerpApi: Free (100 searches/month)
> - Gmail SMTP: Free (built into Python)
> - Streamlit Cloud: Free hosting
>
> This makes the project accessible to any developer or student without a credit card.

---

## 📝 Demo Script (for Hackathon Presentation)

1. **Open the app** → Show the clean Streamlit UI
2. **Enter a query**: *"Find flights from Mumbai (BOM) to Dubai (DXB) departing April 15, 2026, returning April 22, 2026 for 2 adults. Also find 4-star hotels in Dubai."*
3. **Show the results** → Point out real prices, airline names, hotel ratings, and booking links
4. **Send an email** → Use your Gmail as sender, show the email arriving in your inbox
5. **Show the architecture** → Reference the Mermaid diagram in the README
6. **Highlight the tech stack** → LangGraph for orchestration, Gemini for reasoning, SerpApi for data
