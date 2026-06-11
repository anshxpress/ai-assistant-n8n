# 🤝 Personal Agent Command Center

A premium Streamlit web interface designed to connect with your **n8n** automation workflows. Seamlessly coordinate your day, manage your inbox, handle calendar intelligence, and orchestrate personal tasks directly from a single beautiful dashboard.

---

## 🚀 Getting Started

Follow these steps to set up, configure, and start the Personal Agent Command Center.

### 📋 Prerequisites
- **Python**: `>= 3.12`
- **n8n**: A running instance with your agent webhook set up.
- **uv** (Recommended) or standard Python `pip` & `venv`.

---

## ⚙️ Configuration via Environment Variables

The application is configured using an `.env` file located in the root directory.

1. Copy the example environment template:
   ```bash
   cp .env.example .env
   ```
   *(On Windows PowerShell: `Copy-Item .env.example .env`)*

2. Open the `.env` file and set your `WEBHOOK_URL` to match your n8n webhook:
   ```env
   # Webhook URL for the n8n personal agent workflow
   WEBHOOK_URL=http://localhost:5678/webhook/0a8b4a31-9950-4096-aa9f-3d6dd2178f2e
   ```

---

## 🏃 Starting the Application

You can start the Streamlit application using **uv** (recommended) or standard **pip**.

### Option A: Using `uv` (Recommended)

`uv` is extremely fast and will automatically manage your virtual environment and dependencies.

1. **Install dependencies and run directly:**
   ```bash
   uv run streamlit run app.py
   ```

---

### Option B: Using standard Python (`pip` + virtual environment)

If you prefer using the traditional python environment tooling:

1. **Create a virtual environment (if not already created):**
   ```bash
   python -m venv .venv
   ```

2. **Activate the virtual environment:**
   - **Windows (PowerShell):**
     ```powershell
     .venv\Scripts\activate.ps1
     ```
   - **Windows (CMD):**
     ```cmd
     .venv\Scripts\activate.bat
     ```
   - **macOS / Linux:**
     ```bash
     source .venv/bin/activate
     ```

3. **Install the dependencies:**
   ```bash
   pip install -e .
   ```
   *(Or just `pip install requests streamlit python-dotenv`)*

4. **Launch the Streamlit app:**
   ```bash
   streamlit run app.py
   ```

---

## 🛠️ Features & Capabilities

- **Inbox Copilot**: Draft responses and summarize email threads automatically.
- **Calendar Intelligence**: Resolve scheduling conflicts and prepare meeting outlines.
- **Task Orchestrator**: Create task lists, coordinate actions, and build automatic reminders.

---

## 📊 n8n Workflow Walkthrough

Here is a visual step-by-step walk through of how the agent coordinates and executes actions in n8n.

### 1. The Personal Assistant Workflow Architecture
The complete multi-tool agent architecture inside the n8n editor, connecting an AI Agent node with Google Search, Gmail, Calendar, Sheets, and Doc nodes.

<img src="public/Screenshot 2026-06-10 135643.png" alt="n8n Workflow Editor" width="900">

---

### 2. Multi-Task Execution Flow
In this example run, the webhook receives a request to process three different tasks: log shopping/lunch expenses, send a notification email, and add a calendar event for a party.

#### A. Webhook Input Trigger
The agent parses the unstructured prompt containing multiple instructions:
<img src="public/Screenshot 2026-06-10 140025.png" alt="Webhook Trigger Input" width="900">

#### B. Automatic Expense Logging (Google Sheets)
The agent updates the financial tracking spreadsheet with the specified categories and amounts:
<img src="public/Screenshot 2026-06-10 140050.png" alt="Google Sheets Expense Tracking" width="900">

#### C. Notification Email Drafted and Sent
An email summarizing the actions is dispatched via Gmail:
<img src="public/Screenshot 2026-06-10 140121.png" alt="Gmail Notification Sent" width="900">

#### D. Real-Time Mobile Sync
The user receives Gmail and Google Calendar notifications directly on their mobile device:
<br>
<img src="public/Screenshot_2026-06-10-13-56-58-52_b783bf344239542886fee7b48fa4b892.jpg" alt="Mobile Calendar and Gmail Notifications" width="360">

#### E. Webhook Response Generation
The workflow executes successfully and responds back to the client interface (such as this Streamlit app) or generates requested captions:
<img src="public/Screenshot 2026-06-10 140754.png" alt="Webhook Response Node" width="900">

