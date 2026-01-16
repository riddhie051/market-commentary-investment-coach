import streamlit as st
from groq import Groq
from safety import is_unsafe_query, classify_intent, refusal_message

st.set_page_config(page_title="Investment Coach & Market Commentary")
st.title("📊 Investment Coach & Market Commentary Bot")
st.caption("Educational purposes only. No financial advice.")

# -------- Groq client --------
client = Groq(api_key=st.secrets["GROQ_API_KEY"])

# -------- Session state --------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -------- Display chat history --------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -------- Chat input (THIS stays at bottom) --------
user_input = st.chat_input("Ask your question...")

def llm_response(intent, user_input):
    if intent == "education":
        system_prompt = (
            "You are an Investment Coach. "
            "Explain investing concepts in simple language using analogies. "
            "Do NOT give advice. End with 'Educational purposes only.'"
        )
        persona = "🧑‍🏫 **Investment Coach**"
    else:
        system_prompt = (
            "You are a Market News Commentator. "
            "Provide neutral, factual, news-style commentary. "
            "Do NOT predict prices or recommend investments."
        )
        persona = "📰 **Market Commentary**"

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input}
        ],
        temperature=0.4,
    )

    return f"{persona}\n\n{response.choices[0].message.content}"

# -------- Handle new message --------
if user_input:
    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )
    with st.chat_message("user"):
        st.markdown(user_input)

    # Safety + intent
    if is_unsafe_query(user_input):
        answer = refusal_message()
    else:
        intent = classify_intent(user_input)
        if intent == "financial_advice":
            answer = refusal_message()
        else:
            answer = llm_response(intent, user_input)

    # Show bot message
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )
    with st.chat_message("assistant"):
        st.markdown(answer)
