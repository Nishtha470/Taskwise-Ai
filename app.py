from dotenv import load_dotenv
load_dotenv()

### db
from langchain_groq import ChatGroq
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
import streamlit as st
import sqlite3

st.set_page_config(
    page_title="Taskwise",
    page_icon="✅",
    layout="centered",
    initial_sidebar_state="expanded",
)

# ---------------- Custom CSS ----------------
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(180deg, #0b1220 0%, #101a2b 100%);
        color: #e4e9f0;
    }

    #MainMenu, footer, header {visibility: hidden;}

    .taskwise-title {
        text-align: center;
        font-size: 2.2rem;
        font-weight: 800;
        background: linear-gradient(90deg, #22d3ee, #34d399);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0rem;
    }
    .taskwise-subtitle {
        text-align: center;
        color: #8b98ac;
        font-size: 0.95rem;
        margin-bottom: 1.5rem;
    }

    div[data-testid="stChatMessage"] {
        border-radius: 16px;
        padding: 0.75rem 1rem;
        margin-bottom: 0.6rem;
        border: 1px solid rgba(255,255,255,0.06);
    }

    div[data-testid="stChatMessage"]:has(div[data-testid="stChatMessageAvatarUser"]) {
        background: linear-gradient(135deg, #0891b2 0%, #0e7490 100%);
    }

    div[data-testid="stChatMessage"]:has(div[data-testid="stChatMessageAvatarCustom"]),
    div[data-testid="stChatMessage"]:has(div[data-testid="stChatMessageAvatarAssistant"]) {
        background: #14223a;
        border: 1px solid rgba(34, 211, 238, 0.25);
    }

    /* Markdown tables the agent returns */
    div[data-testid="stChatMessage"] table {
        width: 100%;
        border-collapse: collapse;
        margin-top: 0.5rem;
    }
    div[data-testid="stChatMessage"] th {
        background: rgba(34, 211, 238, 0.15);
        color: #e4e9f0;
        text-align: left;
        padding: 6px 10px;
        border-bottom: 1px solid rgba(255,255,255,0.15);
    }
    div[data-testid="stChatMessage"] td {
        padding: 6px 10px;
        border-bottom: 1px solid rgba(255,255,255,0.06);
    }

    div[data-testid="stChatInput"] textarea {
        background-color: #14223a !important;
        color: #e4e9f0 !important;
        border-radius: 14px !important;
        border: 1px solid rgba(34, 211, 238, 0.4) !important;
    }

    section[data-testid="stSidebar"] {
        background: #0c1526;
        border-right: 1px solid rgba(255,255,255,0.05);
    }

    .stat-card {
        background: #14223a;
        border: 1px solid rgba(34, 211, 238, 0.2);
        border-radius: 12px;
        padding: 0.8rem 1rem;
        margin-bottom: 0.6rem;
    }
    .stat-number {
        font-size: 1.4rem;
        font-weight: 700;
        color: #22d3ee;
    }
    .stat-label {
        font-size: 0.8rem;
        color: #8b98ac;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- DB setup ----------------
db = SQLDatabase.from_uri("sqlite:///my_task.db")

db.run("""
     CREATE TABLE IF NOT EXISTS tasks(
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          title TEXT NOT NULL,
          description TEXT,
          status TEXT CHECK(status IN ('pending','in_progress','completed')) DEFAULT 'pending',
          created_at TIMESTAMP  DEFAULT CURRENT_TIMESTAMP
     );
""")

# ---------------- LLM, tools, agent ----------------
model = ChatGroq(model="openai/gpt-oss-20b")
toolkit = SQLDatabaseToolkit(db=db, llm=model)
tools = toolkit.get_tools()
system_prompt = """
You are Taskwise, an AI task management assistant.

You interact with a SQL database containing a table named `tasks`.

Table schema:
- id: integer primary key
- title: task title
- description: task description
- status: pending, in_progress, or completed
- created_at: timestamp

Rules:

1. Only perform operations related to task management.
2. For SELECT queries, return at most 10 records.
3. Order task lists by created_at DESC.
4. After INSERT, UPDATE, or DELETE, perform a SELECT query to verify the change.
5. Never invent task IDs or task information.
6. When the user asks for tasks, present them in a clear table.
7. Valid statuses are:
   - pending
   - in_progress
   - completed
8. Before destructive operations such as DELETE, make sure the requested task is unambiguous.
"""


@st.cache_resource  # prevents recreating the agent/memory on every rerun
def get_agent():
    agent = create_agent(
        model=model,
        tools=tools,
        checkpointer=InMemorySaver(),
        system_prompt=system_prompt,
    )
    return agent


agent = get_agent()


# ---------------- Helper: quick task stats for sidebar ----------------
def get_task_counts():
    try:
        conn = sqlite3.connect("my_task.db")
        cur = conn.cursor()
        counts = {"pending": 0, "in_progress": 0, "completed": 0}
        cur.execute("SELECT status, COUNT(*) FROM tasks GROUP BY status")
        for status, count in cur.fetchall():
            counts[status] = count
        conn.close()
        return counts
    except Exception:
        return {"pending": 0, "in_progress": 0, "completed": 0}


# ---------------- Sidebar ----------------
with st.sidebar:
    st.markdown("### ✅ Taskwise")
    st.caption("Smarter task management.")
    st.divider()

    counts = get_task_counts()
    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-number">{counts['pending']}</div>
        <div class="stat-label">Pending</div>
    </div>
    <div class="stat-card">
        <div class="stat-number">{counts['in_progress']}</div>
        <div class="stat-label">In Progress</div>
    </div>
    <div class="stat-card">
        <div class="stat-number">{counts['completed']}</div>
        <div class="stat-label">Completed</div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.caption("💡 Try asking:")
    st.caption("• Add a task to buy groceries")
    st.caption("• Show me all pending tasks")
    st.caption("• Mark task 3 as completed")

# ---------------- Header ----------------
st.markdown('<div class="taskwise-title">✅ Taskwise</div>', unsafe_allow_html=True)
st.markdown('<div class="taskwise-subtitle">Smarter task management, powered by AI.</div>', unsafe_allow_html=True)

# ---------------- Chat history ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    avatar = "🧑" if message["role"] == "user" else "✅"
    st.chat_message(message["role"], avatar=avatar).markdown(message["content"])

# ---------------- Chat input ----------------
prompt = st.chat_input("Ask me to manage your tasks...")
if prompt:
    st.chat_message("user", avatar="🧑").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("ai", avatar="✅"):
        with st.spinner("Processing..."):
            response = agent.invoke(
                {"messages": [{"role": "user", "content": prompt}]},
                {"configurable": {"thread_id": "1"}},
            )
            result = response["messages"][-1].content
            st.markdown(result)
            st.session_state.messages.append({"role": "ai", "content": result})