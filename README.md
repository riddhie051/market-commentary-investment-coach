# Market Commentary & Investment Coach Assistant

A GenAI-powered conversational assistant built as a take‑home assignment. The application helps users **learn basic investing concepts** and **understand market movements** while strictly avoiding financial or trading advice.

---

## 🎯 Objective

The goal of this project is to demonstrate:

* Clear separation of **personas** (education vs. news commentary)
* Safe and responsible use of **LLMs** in a finance-adjacent context
* Simple, review-friendly **web chat interface**
* Thoughtful handling of constraints such as API limits and costs

---

## 🧑‍🏫 Personas

The assistant operates in **two explicit personas**, automatically selected based on the user’s query:

### 1️⃣ Investment Coach

* Explains investing concepts such as **SIP, ETFs, risk, diversification**
* Uses **simple language and analogies** suitable for beginners
* Clearly marks responses as **educational only**
* Does **not** provide stock tips, buy/sell signals, or guarantees

Example output:

> 🧑‍🏫 Investment Coach
> Think of SIP like a monthly saving habit…
> Educational purposes only.

---

### 2️⃣ Market Commentator

* Provides **neutral, news‑style market commentary**
* Explains market movements using **macro and global factors**
* Avoids predictions or personalized advice

Example output:

> 📰 Market Commentary
> Markets are reacting to global cues such as inflation data and interest‑rate expectations.

---

## 🛡️ Safety & Compliance

The system is designed with **explicit guardrails** to prevent misuse:

* ❌ No buy/sell recommendations
* ❌ No stock tips or personalized investment advice
* ❌ No price predictions or guarantees

### Safety Mechanisms

1. **Keyword‑based filtering** for obvious advice requests
2. **Intent classification** to detect financial advice queries
3. **Refusal + redirection** to educational content when required

All responses include or imply the disclaimer:

> *Educational purposes only. No financial advice.*

---

## 💬 User Experience

* Built using **Streamlit’s chat interface** (`st.chat_input`, `st.chat_message`)
* Chat behaves like a real conversational assistant
* Input box always appears **after the last response**
* Conversation history is preserved during the session

---

## 🧠 LLM Choice

* **Groq (LLaMA‑3.1)** is used as the LLM backend
* Chosen as an **open‑source alternative** explicitly allowed by the assignment
* Provides real semantic understanding without requiring paid OpenAI billing

> If required, the same architecture can be easily switched to OpenAI or Ollama.

---

## 🧱 Tech Stack

* **Frontend / UI**: Streamlit
* **LLM**: Groq (LLaMA‑3.1)
* **Language**: Python
* **Architecture**: Modular (`app.py`, `safety.py`, `prompts.py`)


---

## 🚀 Running the Project Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Add your Groq API key in:

```
.streamlit/secrets.toml
```

```toml
GROQ_API_KEY = "your_api_key_here"
```

---

## 📝 Design Decisions

* **Streamlit UI** was chosen for faster iteration and easier evaluation
* Focus was kept on **LLM behavior, safety, and persona separation** rather than platform-specific boilerplate
* Telegram bot support can be added easily using the same backend logic if required

---

## 📸 Screenshots

### Investment Coach (Educational)
![Investment Coach Screenshot](screenshots/coach.png)

### Market Commentary (News-style)
![Market Commentary Screenshot](screenshots/commentary.png)

### Safety & Refusal
![Safety Refusal Screenshot](screenshots/refusal.png)


## ⚠️ Disclaimer

This project is strictly for **educational purposes only**. It does **not** provide financial, investment, or trading advice.

---

## ✅ Assignment Alignment Summary

* ✔ Clear Teacher vs. News personas
* ✔ Safety‑first design with refusals
* ✔ Real LLM integration (Groq)
* ✔ Clean, review‑friendly architecture
* ✔ Mock/real data flexibility as permitted

---


**Author**: Riddhie Sengar
**Purpose**: Internship Take‑Home Assignment
