import streamlit as st
from dotenv import load_dotenv
import os
from datetime import datetime
from agent.agent import FinancialAgent

# Load environment variables
load_dotenv()

# Page config
st.set_page_config(
    page_title="Financial Chatbot",
    page_icon="💰",
    layout="wide"
)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "session_id" not in st.session_state:
    st.session_state.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")

if "agent" not in st.session_state:
    st.session_state.agent = None

# Initialize Agent
@st.cache_resource
def load_agent():
    """Load and cache the Financial Agent"""
    try:
        return FinancialAgent()
    except Exception as e:
        st.error(f"Failed to load agent: {e}")
        return None

# Load agent
if st.session_state.agent is None:
    with st.spinner("Loading Financial Agent..."):
        st.session_state.agent = load_agent()

agent = st.session_state.agent

# Sidebar
with st.sidebar:
    st.title("🔧 Settings")
    
    # API Key Status
    st.subheader("API Keys")
    google_api_key = os.getenv("GOOGLE_API_KEY")
    tavily_api_key = os.getenv("TAVILY_API_KEY")
    
    if google_api_key:
        st.success("✅ Gemini API")
    else:
        st.error("❌ Gemini API")
    
    if tavily_api_key:
        st.success("✅ Tavily API")
    else:
        st.warning("⚠️ Tavily API (optional)")
    
    # Agent Status
    st.divider()
    st.subheader("AI Agent")
    if agent:
        st.success("✅ Agent Ready")
        st.caption("Model: gemini-1.5-flash")
        st.caption("Tools: 4 stock tools loaded")
    else:
        st.error("❌ Agent Not Ready")
    
    st.divider()
    
    # Sample questions
    st.subheader("💡 Try asking:")
    sample_questions = [
        "What's Apple's stock price?",
        "Analyze Tesla fundamentals",
        "Compare AAPL and MSFT",
        "Latest news on NVIDIA",
        "What is a P/E ratio?",
    ]
    
    for question in sample_questions:
        if st.button(question, key=f"sample_{question}", use_container_width=True):
            # Add to messages and trigger response
            st.session_state.messages.append({"role": "user", "content": question})
            st.rerun()
    
    st.divider()
    
    # Clear conversation button
    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        if agent:
            agent.clear_history()
        st.rerun()
    
    # Session info
    st.divider()
    st.caption(f"Session: {st.session_state.session_id}")
    st.caption(f"Messages: {len(st.session_state.messages)}")
    if agent:
        st.caption(f"Agent History: {agent.get_history_length()}")

# Main content
st.title("💰 Financial Chatbot")
st.caption("Ask me anything about stocks, market analysis, or financial advice!")

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask about stocks, market trends, or financial advice..."):
    # Check if agent is loaded
    if not agent:
        st.error("❌ Agent is not ready. Please check your API key in .env file.")
        st.stop()
    
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Generate response using Agent
    with st.chat_message("assistant"):
        with st.spinner("🤔 Analyzing and fetching data..."):
            try:
                # Get response from agent
                response = agent.chat(prompt)
                
                # Display response
                st.markdown(response)
                
            except Exception as e:
                response = f"❌ Error: {str(e)}"
                st.error(response)
    
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})