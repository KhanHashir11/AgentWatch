# 🔍 AgentWatch — AI Agent Reliability & Failure Monitoring Platform

**AgentWatch** is an AI agent monitoring platform designed to track tool executions, detect failures, identify repeated calls, and generate AI-powered failure explanations.

It uses an AI-powered customer support agent to demonstrate how AI agents can be monitored and how execution problems can be identified.

**Developer:** [Khan Hashir](https://github.com/KhanHashir11)

---

## 🚀 Project Overview

AI agents often depend on external tools, APIs, databases, and services to complete tasks. When these tools fail, agents may produce incomplete responses or repeatedly attempt unsuccessful operations.

AgentWatch addresses this problem by monitoring AI agent tool executions and providing visibility into their performance and failures.

The project includes a customer support AI agent that can retrieve customer information, access order details, and check delivery statuses.

## ✨ Features

- **AI Agent:** Uses GPT-OSS-20B through the Groq API.
- **Function Calling:** Allows the AI agent to select and execute business tools.
- **Execution Monitoring:** Records tool calls, inputs, outputs, execution status, and duration.
- **Failure Detection:** Identifies unsuccessful tool executions.
- **Repeated Call Detection:** Detects identical tool calls repeated three or more times.
- **Consecutive Failure Detection:** Identifies three or more consecutive failed executions.
- **Execution Logs:** Stores monitoring records in an SQLite database.
- **Interactive Dashboard:** Displays execution metrics, logs, alerts, and charts.
- **AI Failure Analysis:** Generates explanations of detected execution problems.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Groq API | Access to GPT-OSS-20B |
| Function Calling | AI agent tool execution |
| Streamlit | Interactive monitoring dashboard |
| SQLite | Persistent execution logging |
| Pandas | Data processing |
| Plotly | Data visualization |
| Python-dotenv | Environment variable management |

## 📁 Project Structure

```text
AgentWatch/
│
├── app.py
├── agent.py
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
│
├── tools/
│   ├── __init__.py
│   └── business_tools.py
│
├── monitoring/
│   ├── __init__.py
│   ├── logger.py
│   └── detector.py
│
├── database/
│   └── db.py
│
└── screenshots/
    ├── success/
    │   ├── screenshot1.png
    │   └── screenshot2.png
    │
    └── failure/
        ├── screenshot1.png
        ├── screenshot2.png
        ├── screenshot3.png
        └── screenshot4.png
```

## 📸 Screenshots

### ✅ Successful Agent Execution

These screenshots demonstrate successful customer lookup, order retrieval, delivery tracking, and execution monitoring.

![Successful Execution 1]

![Successful Execution 2]

### ❌ Failure Detection & AI Analysis

These screenshots demonstrate how AgentWatch records failed tool executions, generates alerts, and provides AI-powered failure analysis.

![Failure Detection 1]

![Failure Detection 2]

![Failure Detection 3]

![Failure Detection 4]

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/KhanHashir11/AgentWatch.git
cd AgentWatch
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows CMD:**

```cmd
.venv\Scripts\activate.bat
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory and add:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

Get your API key from [Groq Console](https://console.groq.com/).

**Important:** Never upload your actual `.env` file or API key to GitHub.

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 💡 How It Works

1. A user submits a customer support request.
2. The AI agent analyzes the request and selects the appropriate business tools.
3. The monitoring logger records every tool execution.
4. The failure detector analyzes execution logs and identifies problems.
5. SQLite stores the execution history.
6. The Streamlit dashboard displays execution metrics, alerts, and logs.
7. The AI model analyzes detected failures and generates explanations.

## 🧪 Example Scenarios

### Successful Execution

**User Request:**

```text
Find customer 101 and check their order and delivery status.
```

Expected behavior:
- Customer information is retrieved.
- Order information is retrieved.
- Delivery status is checked.
- Tool executions are recorded as successful.

### Failure Execution

**User Request:**

```text
Find customer 102 and check their order status.
```

Expected behavior:
- Customer information is retrieved.
- The order lookup tool intentionally raises a connection error.
- AgentWatch records the failed execution.
- The dashboard displays a failure alert.
- AI failure analysis explains the issue.

*Note: Customer 102's order lookup failure is intentionally simulated for demonstration purposes.*

## 📊 Monitoring Dashboard

The dashboard provides:

- Total tool executions
- Successful executions
- Failed executions
- Failure rate
- Failure alerts
- Execution logs
- Tool execution statistics
- AI-generated failure analysis
- Historical execution records

## 🔮 Future Improvements

- Advanced agent execution tracing
- API latency monitoring
- Token usage and cost tracking
- Configurable retry policies
- More advanced loop detection
- Task completion evaluation
- Support for multiple AI agents

## 🎯 Project Objective

The objective of AgentWatch is to explore AI agent observability and reliability by building a practical monitoring system that makes agent execution behavior, failures, and operational issues easier to understand.

---

## 👨‍💻 Developer

**Khan Hashir**

- GitHub: [@KhanHashir11](https://github.com/KhanHashir11)

---

**Built with Python, Groq, GPT-OSS-20B, Streamlit, and SQLite.**