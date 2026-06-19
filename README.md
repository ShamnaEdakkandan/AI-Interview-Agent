🧠 AI Resume + Interview Agent

An AI-powered interview preparation system built with Streamlit and OpenAI API.
It analyzes resumes, generates interview questions, and evaluates user answers in real time using LLM-based agents.

🚀 Features
📄 Upload and parse resume (PDF)
🧠 AI-powered resume analysis
🎯 Generates technical + behavioral interview questions
🎤 Interactive mock interview mode
📊 AI-based answer evaluation with scoring
💬 Personalized feedback and improved answers
⚡ Real-time Streamlit UI


🏗️ System Architecture
User (Streamlit UI)
        ↓
Resume Upload (PDF)
        ↓
PyPDF2 (Text Extraction)
        ↓
OpenAI LLM Agents
   ├── Resume Analyzer Agent
   ├── Question Generator Agent
   └── Answer Evaluator Agent
        ↓
Streamlit UI Output

🧰 Tech Stack
Python – Core backend logic
Streamlit – Frontend UI
OpenAI API (GPT models) – AI reasoning engine
PyPDF2 – PDF text extraction
python-dotenv – Environment variable management


📁 Project Structure
ai-interview-agent/
│
├── app.py               # Streamlit UI
├── agent.py             # AI agent logic (LLM calls)
├── resume_parser.py     # PDF text extraction
├── .env                 # API keys (not shared)
└── requirements.txt

<!-- ⚙️ Installation & Setup
1. Clone the repository
git clone https://github.com/your-username/ai-interview-agent.git
cd ai-interview-agent

2. Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
3. Install dependencies
pip install -r requirements.txt
4. Add environment variables

Create a .env file:

OPENAI_API_KEY=your_api_key_here
5. Run the app
streamlit run app.py -->
🧠 How It Works

User uploads a resume (PDF)
System extracts text using PyPDF2

OpenAI model analyzes resume:
Skills
Weaknesses
Job roles
AI generates interview questions
User answers questions in UI

AI evaluates answers:
Score (0–10)
Feedback
Improved answer suggestion
🤖 AI Agent Design

This project uses prompt-based AI agents:

💡 Key Learnings
Building LLM-based workflow systems
Prompt engineering for role-based agents
Streamlit UI development
PDF parsing and preprocessing
Multi-step AI pipelines
