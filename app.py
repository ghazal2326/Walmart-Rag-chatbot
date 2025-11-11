import streamlit  as st
import sys
import os
from rag_system import rag_system

# Set page configuration
st.set_page_config(
    page_title="Walmart Customer Assistant",
    page_icon="🛒",
    layout="wide"
)

# Custom CSS for Walmart theme
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #004c91;
        text-align: center;
        margin-bottom: 2rem;
    }
    .walmart-blue {
        color: #004c91;
    }
    .assistant-message {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    .user-message {
        background-color: #004c91;
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown('<h1 class="main-header">🛒 Walmart Customer Assistant</h1>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.image("https://cdn.corporate.walmart.com/dims4/WMT/0f9c6a1/2147483647/strip/true/crop/3000x1575+0+225/resize/1200x630!/quality/90/?url=https%3A%2F%2Fcdn.corporate.walmart.com%2F2a%2F80%2F2e0a4c6e4c1e9c0e3c0d9e9a5c4f%2Fwalmart-logos-lockupwtaglineonecolor-2.png", 
                 use_column_width=True)
        st.markdown("### About")
        st.info("This assistant can help you with Walmart store information, policies, services, and more!")
        
        st.markdown("### Quick Questions")
        quick_questions = [
            "What are your store hours?",
            "What is your return policy?",
            "Do you offer curbside pickup?",
            "What payment methods do you accept?"
        ]
        
        for question in quick_questions:
            if st.button(question):
                st.session_state.user_input = question
    
    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Display chat messages
    for message in st.session_state.messages:
        if message["role"] == "user":
            st.markdown(f'<div class="user-message"><b>You:</b> {message["content"]}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="assistant-message"><b>Assistant:</b> {message["content"]}</div>', unsafe_allow_html=True)
    
    # Chat input
    user_input = st.chat_input("Ask me about Walmart...")
    
    if user_input:
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": user_input})
        
        # Get assistant response
        with st.spinner("Searching for information..."):
            answer, sources = rag_system.get_answer(user_input)
        
        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": answer})
        
        # Display sources (optional)
        if sources and len(sources) > 1:
            with st.expander("Related information"):
                for i, source in enumerate(sources[1:], 1):
                    st.write(f"{i}. {source['document']['question']}")
        
        # Rerun to update the display
        st.rerun()

if __name__ == "__main__":
    main()
    