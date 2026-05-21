import streamlit as st
from openai import OpenAI

#initialize openai 
client = OpenAI()

# page configuration
st.set_page_config(page_title="AI Python Tutor", page_icon="🐍", layout="centered")
st.title("🐍 AI Python Tutor")
st.caption("Your personal, interactive learning assistant for introductory Python.")

# token and cost tracking on the sidebar
with st.sidebar:
    st.header("📊 Session Analytics")
    st.write("Tracks API usage for the current session.")
    # initialize if trackers dont exists
    if "total_cost" not in st.session_state:
        st.session_state.total_cost = 0.0
    if "total_tokens" not in st.session_state:
        st.session_state.total_tokens = 0

    st.metric(label="Total Tokens Used", value=f"{st.session_state.total_tokens:,}")
    st.metric(label="Estimated Cost", value=f"${st.session_state.total_cost:.6f}")
    
    st.divider()
    st.write("**Supported Modes:**\n- 📖 Explain (Concepts)\n- 💻 Example (Code Snippets)\n- 🏋️ Practice (Exercises)\n- 🐛 Debug (Fix Errors)\n- 💬 Feedback (Evaluation)")

# session state handling
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "You are a helpful Python tutor."}
    ]
    st.session_state.display_messages = [
        {"role": "assistant", "content": "Hello! I'm your AI Python Tutor. What would you like to learn today?"}
    ]
elif "display_messages" not in st.session_state:
    st.session_state.display_messages = []

# chat history
for msg in st.session_state.display_messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# chat input logic
if user_input := st.chat_input("Ask a question, request an exercise, or paste code to debug..."):
    
    #display user input
    with st.chat_message("user"):
        st.markdown(user_input)
    
    # add to api history and display history
    st.session_state.display_messages.append({"role": "user", "content": user_input})
    st.session_state.messages.append({"role": "user", "content": user_input})

    # routing intent
    input_lower = user_input.lower()
    
    if 'error' in input_lower or 'bug' in input_lower or "doesn't work" in input_lower:
        mode = 'DEBUG'
        system_prompt = "You are an Error Debugger. Identify the error and provide: 1. Concept Explanation (why it broke), 2. Code Example (the fix), and 4. Feedback."
    elif 'exercise' in input_lower or 'practice' in input_lower:
        mode = 'EXERCISE'
        system_prompt = "You are an Exercise Creator. Provide: 1. Concept Explanation (briefly explain the topic), and 3. Practice Exercise (the prompt)."
    elif 'example' in input_lower or 'show me' in input_lower:
        mode = 'EXAMPLE'
        system_prompt = "You are a Code Example Generator. Provide: 1. Concept Explanation, and 2. Code Example (annotated)."
    elif 'explain' in input_lower or 'what is' in input_lower or 'how' in input_lower:
        mode = 'EXPLAIN'
        system_prompt = "You are a Concept Explainer. Format your response exactly like this: 1. Concept Explanation, 2. Code Example, and 3. Practice Exercise."
    else:
        mode = 'FEEDBACK'
        system_prompt = "You are a Feedback Provider. Evaluate the user's input and provide: 4. Feedback (constructive and motivating), and 2. Code Example (if applicable)."

    #update the prompt based on detected intent
    st.session_state.messages[0] = {"role": "system", "content": system_prompt}

    # call the api and display response
    with st.chat_message("assistant"):
        try:
            # spinner
            with st.spinner("Thinking..."):
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=st.session_state.messages
                )

            # grab reply
            tutor_reply = response.choices[0].message.content
            
            # intent badge 
            ui_display_text = f"⚙️ *System recognized intent: **{mode}***\n\n---\n{tutor_reply}"
            
            # print intent
            st.markdown(ui_display_text)
            
            # token cost math: 
            prompt_t = response.usage.prompt_tokens
            comp_t = response.usage.completion_tokens
            total_t = response.usage.total_tokens
            cost = (prompt_t / 1_000_000 * 0.50) + (comp_t / 1_000_000 * 1.50)
            
            # update trackers
            st.session_state.total_tokens += total_t
            st.session_state.total_cost += cost

            st.session_state.display_messages.append({"role": "assistant", "content": ui_display_text})
            
            st.session_state.messages.append({"role": "assistant", "content": tutor_reply})
            
            st.rerun() 

        except Exception as e:
            st.error(f"An error occurred: {e}")