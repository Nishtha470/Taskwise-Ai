# ✅ Taskwise — AI Task Management Assistant

<p align="center">
  An AI-powered task management application that lets you manage tasks using natural language.
</p>

---

## 📸 Project Screenshots

### Dashboard

![Taskwise Dashboard](screenshots/dashboard.png)

### Create a Task

![Create Task](screenshots/create-task.png)

### Task Management

![Task Management](screenshots/task-management.png)

---

## 🚀 About the Project

**Taskwise** is an AI-powered task management assistant built using **Python, Streamlit, LangChain, LangGraph, Groq, and SQL**.

Instead of manually interacting with a database, users can simply describe what they want in natural language.

For example:

```text
Add a task to buy groceries.
```

The AI agent interprets the request and performs the appropriate database operation.

Users can:

* Create tasks
* View tasks
* Update task status
* Delete tasks
* View task statistics
* Interact with the task database using natural language

---

## ✨ Features

* 🤖 AI-powered task management
* 💬 Natural-language interaction
* ➕ Create tasks
* 👀 View tasks
* ✏️ Update task status
* 🗑️ Delete tasks
* 📊 Task statistics dashboard
* 🧠 Agent-based SQL interaction
* 💾 SQLite database
* 🌐 Streamlit web interface
* 🔐 API keys protected using environment variables

---

## 🏗️ Architecture

```text
                    User
                      │
                      ▼
              ┌───────────────┐
              │   Streamlit   │
              │      UI       │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │ LangChain /   │
              │ LangGraph     │
              │     Agent     │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │   Groq LLM    │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │ SQL Database  │
              │    Toolkit    │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │ SQLite Tasks  │
              │    Database   │
              └───────────────┘
```

---

## 🛠️ Tech Stack

| Technology         | Purpose                    |
| ------------------ | -------------------------- |
| Python             | Application development    |
| Streamlit          | Web interface              |
| LangChain          | LLM and tool orchestration |
| LangGraph          | Agent execution and memory |
| Groq               | LLM inference              |
| SQLDatabaseToolkit | SQL database interaction   |
| SQLite             | Task storage               |

---

## 💬 Example Commands

Taskwise understands natural-language commands such as:

```text
Add a task to buy groceries.
```

```text
Show me all pending tasks.
```

```text
Mark task 3 as completed.
```

```text
Show my recently created tasks.
```

```text
Delete task 5.
```

---

## 🗄️ Database Schema

Taskwise uses a `tasks` table:

| Column      | Type      | Description                       |
| ----------- | --------- | --------------------------------- |
| id          | INTEGER   | Unique task ID                    |
| title       | TEXT      | Task title                        |
| description | TEXT      | Task description                  |
| status      | TEXT      | pending / in_progress / completed |
| created_at  | TIMESTAMP | Task creation time                |

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/taskwise-ai.git
```

Move into the project:

```bash
cd taskwise-ai
```

---

### 2. Create a virtual environment

On Windows:

```powershell
python -m venv venv
```

Activate it:

```powershell
venv\Scripts\activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure the Groq API key

Create a `.env` file in the project directory:

```env
GROQ_API_KEY=your_groq_api_key
```

**Never commit your `.env` file to GitHub.**

---

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 🔐 Security

Sensitive files are excluded from Git using `.gitignore`.

The following files are not committed:

```text
.env
my_task.db
__pycache__/
*.pyc
```

API credentials should always be stored using environment variables or deployment secrets.

---

## 🔮 Future Improvements

* ☁️ Deploy the application using Streamlit Cloud
* 🗄️ Replace SQLite with PostgreSQL for persistent cloud storage
* 👤 Add user authentication
* 📅 Add task deadlines
* ⭐ Add task priorities
* 🔎 Add advanced task search and filtering
* 🧠 Add persistent conversation memory
* 📈 Add task analytics and visualizations
* 👥 Support multiple users

---

## 👩‍💻 Author

**Nishtha Singh**

Built as a Generative AI project using LangChain, LangGraph, Groq and SQL.
