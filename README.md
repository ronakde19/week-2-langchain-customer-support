# 🤖 AI Customer Support Chatbot using LangChain & Google Gemini

An AI-powered Customer Support Chatbot built using **LangChain**, **Google Gemini**, and **Streamlit**. The chatbot assists users by answering customer support queries in a natural, conversational, and helpful manner.

This project demonstrates the fundamentals of building LLM-powered applications using LangChain, including Prompt Templates, Chains, Output Parsers, and Google Gemini integration.

---

## 📖 Project Overview

This project simulates an AI-powered Customer Support Executive capable of answering common customer queries.

It includes two different interfaces:

- 💻 Command Line Interface (CLI)
- 🌐 Streamlit Web Application

The chatbot uses LangChain to process user input, generate prompts, communicate with Google's Gemini model, and return AI-generated responses.

---

## ✨ Features

- AI-powered customer support assistant
- Google Gemini integration
- LangChain Prompt Templates
- LangChain Chains
- StrOutputParser for clean responses
- Interactive CLI chatbot
- Streamlit web interface
- Environment variable support using `.env`
- Clean and beginner-friendly project structure

---

## 🛠 Tech Stack

- Python
- LangChain
- Google Gemini API
- Streamlit
- python-dotenv

---

## 📂 Project Structure

```text
customer-support-chatbot/
│
├── app.py               # Streamlit Web Application
├── cli.py               # Command Line Chatbot
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/ronakde19/week-2-langchain-customer-support/

cd customer-support-chatbot
```

### 2. Create a Virtual Environment

Windows

```bash
python -m venv venv
```

Activate it

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file inside the project directory.

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

---

## ▶️ Running the CLI Chatbot

```bash
python cli.py
```

Example

```text
You: How can I reset my password?

Bot:
To reset your password, visit the login page and click on "Forgot Password." Follow the instructions sent to your registered email.
```

Type

```text
exit
```

to close the chatbot.

---

## 🌐 Running the Streamlit Application

```bash
streamlit run app.py
```

The application will launch in your browser.

Simply enter your customer support question in the input field to receive an AI-generated response.

---

## ⚙️ How It Works

The chatbot processes requests using the following LangChain pipeline:

```text
User Query
     │
     ▼
Prompt Template
     │
     ▼
Google Gemini LLM
     │
     ▼
Output Parser
     │
     ▼
Customer Support Response
```

The pipeline is created using:

```python
chain = prompt | llm | output_parser
```

Each component performs one task and passes its output to the next component in the chain.

---

## 📚 LangChain Concepts Used

- ChatPromptTemplate
- System Messages
- User Messages
- Prompt Variables
- Chains
- StrOutputParser
- LLM Integration
- Environment Variables

---

## 💬 Sample Customer Queries

- How can I reset my password?
- What payment methods do you support?
- How do I cancel my subscription?
- What is your refund policy?
- How can I contact customer support?
- What are your business hours?

---

## 🚀 Future Improvements

- Conversation Memory
- Chat History
- ChatGPT-style Streamlit Interface
- Multiple LLM Support
- PDF Chatbot using RAG
- Knowledge Base Integration
- Voice-based Customer Support
- Database Integration
- Multi-language Support

---

## 📸 Screenshots

### Streamlit Interface

> Add a screenshot of your Streamlit chatbot here.

### CLI Interface

> Add a screenshot of your terminal chatbot here.

---

## 📚 What I Learned

Through this project, I learned:

- Building LLM-powered applications with LangChain
- Integrating Google Gemini API
- Creating Prompt Templates
- Building LangChain Chains
- Using Output Parsers
- Managing API keys with environment variables
- Developing CLI applications
- Building web applications using Streamlit

---

## 👨‍💻 Author

**Ronak De**

B.Tech Computer Science Engineering

Passionate about Artificial Intelligence, Generative AI, LangChain, AI Agents, and Full-Stack AI Application Development.

---

## ⭐ Support

If you found this project helpful, consider giving the repository a ⭐ on GitHub.
