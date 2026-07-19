# 🤖 AI Customer Support Chatbot

An AI-powered Customer Support Chatbot built using **LangChain**, **Google Gemini**, and **Streamlit**. The chatbot is designed to assist users by answering customer queries in a friendly, accurate, and conversational manner.

The project demonstrates the integration of **LangChain Prompt Templates**, **Google Gemini LLM**, **Output Parsers**, and **Streamlit** to build both a web-based and command-line customer support assistant.

---

# 📌 Project Overview

This project simulates an AI Customer Support Executive capable of answering user queries related to products, services, FAQs, troubleshooting, and general customer assistance.

The chatbot has been developed in two versions:

- 💻 Command Line Interface (CLI)
- 🌐 Streamlit Web Application

The project focuses on understanding the core concepts of LangChain while building a practical AI application.

---

# ✨ Features

- AI-powered Customer Support Assistant
- Google Gemini Integration
- LangChain Prompt Templates
- LangChain Chains
- Output Parsing using StrOutputParser
- Streamlit Web Interface
- Command Line Chatbot
- Environment Variable Support
- Clean and Beginner-Friendly Code

---

# 🛠 Tech Stack

- Python
- LangChain
- Google Gemini API
- Streamlit
- python-dotenv

---

# 📂 Project Structure

```
customer-support-chatbot/
│
├── app.py
├── cli.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

# ⚙ Installation

## Clone Repository

```bash
git clone # 🤖 AI Customer Support Chatbot

An AI-powered Customer Support Chatbot built using **LangChain**, **Google Gemini**, and **Streamlit**. The chatbot is designed to assist users by answering customer queries in a friendly, accurate, and conversational manner.

The project demonstrates the integration of **LangChain Prompt Templates**, **Google Gemini LLM**, **Output Parsers**, and **Streamlit** to build both a web-based and command-line customer support assistant.

---

# 📌 Project Overview

This project simulates an AI Customer Support Executive capable of answering user queries related to products, services, FAQs, troubleshooting, and general customer assistance.

The chatbot has been developed in two versions:

- 💻 Command Line Interface (CLI)
- 🌐 Streamlit Web Application

The project focuses on understanding the core concepts of LangChain while building a practical AI application.

---

# ✨ Features

- AI-powered Customer Support Assistant
- Google Gemini Integration
- LangChain Prompt Templates
- LangChain Chains
- Output Parsing using StrOutputParser
- Streamlit Web Interface
- Command Line Chatbot
- Environment Variable Support
- Clean and Beginner-Friendly Code

---

# 🛠 Tech Stack

- Python
- LangChain
- Google Gemini API
- Streamlit
- python-dotenv

---

# 📂 Project Structure

```
customer-support-chatbot/
│
├── app.py
├── cli.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

# ⚙ Installation

## Clone Repository

```bash
git clone https://github.com/your-username/customer-support-chatbot.git

cd customer-support-chatbot
```

---

## Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Configure Environment Variables

Create a `.env` file.

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

---

# ▶ Running the CLI Version

```bash
python cli.py
```

Example

```
You: How can I reset my password?

Bot:
You can reset your password by visiting the Account Settings page...
```

Type

```
exit
```

to stop the chatbot.

---

# 🌐 Running the Streamlit Application

```bash
streamlit run app.py
```

The application will launch in your browser where users can enter their queries through a simple interface.

---

# ⚙ How It Works

The chatbot follows the LangChain execution pipeline:

```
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

The processing chain is created using:

```python
chain = prompt | llm | output_parser
```

Each component performs a specific task before passing the output to the next component.

---

# 📚 LangChain Concepts Used

- ChatPromptTemplate
- System Message
- User Message
- Prompt Variables
- Chains
- StrOutputParser
- LLM Integration
- Environment Variables

---

# 💬 Sample Queries

- How do I reset my password?
- What are your working hours?
- How can I contact customer support?
- What payment methods do you accept?
- How can I cancel my order?
- What is your refund policy?

---

# 📸 Application Preview

### Streamlit Interface

Simple web interface allowing users to ask customer support questions.

### CLI Interface

Interactive terminal-based chatbot for customer support conversations.

---

# 🚀 Future Enhancements

- Conversation Memory
- Chat History
- Authentication
- Multi-page Streamlit UI
- FAQ Knowledge Base
- PDF & Document Chat
- Retrieval-Augmented Generation (RAG)
- Voice-Based Customer Support
- Database Integration
- Multi-language Support

---

# 🎯 Learning Outcomes

Through this project, I learned:

- Building AI applications using LangChain
- Integrating Google Gemini with Python
- Creating Prompt Templates
- Building Chains
- Using Output Parsers
- Managing API Keys with Environment Variables
- Developing CLI and Web-based AI Applications

---

# 👨‍💻 Author

**Ronak De**

B.Tech Computer Science Engineering Student

Currently learning Generative AI, LangChain, RAG, AI Agents, and LLM Application Development.

---

## ⭐ If you found this project useful, feel free to star the repository.

cd customer-support-chatbot
```

---

## Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Configure Environment Variables

Create a `.env` file.

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

---

# ▶ Running the CLI Version

```bash
python cli.py
```

Example

```
You: How can I reset my password?

Bot:
You can reset your password by visiting the Account Settings page...
```

Type

```
exit
```

to stop the chatbot.

---

# 🌐 Running the Streamlit Application

```bash
streamlit run app.py
```

The application will launch in your browser where users can enter their queries through a simple interface.

---

# ⚙ How It Works

The chatbot follows the LangChain execution pipeline:

```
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

The processing chain is created using:

```python
chain = prompt | llm | output_parser
```

Each component performs a specific task before passing the output to the next component.

---

# 📚 LangChain Concepts Used

- ChatPromptTemplate
- System Message
- User Message
- Prompt Variables
- Chains
- StrOutputParser
- LLM Integration
- Environment Variables

---

# 💬 Sample Queries

- How do I reset my password?
- What are your working hours?
- How can I contact customer support?
- What payment methods do you accept?
- How can I cancel my order?
- What is your refund policy?

---

# 📸 Application Preview

### Streamlit Interface

Simple web interface allowing users to ask customer support questions.

### CLI Interface

Interactive terminal-based chatbot for customer support conversations.

---

# 🚀 Future Enhancements

- Conversation Memory
- Chat History
- Authentication
- Multi-page Streamlit UI
- FAQ Knowledge Base
- PDF & Document Chat
- Retrieval-Augmented Generation (RAG)
- Voice-Based Customer Support
- Database Integration
- Multi-language Support

---

# 🎯 Learning Outcomes

Through this project, I learned:

- Building AI applications using LangChain
- Integrating Google Gemini with Python
- Creating Prompt Templates
- Building Chains
- Using Output Parsers
- Managing API Keys with Environment Variables
- Developing CLI and Web-based AI Applications

---

# 👨‍💻 Author

**Ronak De**

B.Tech Computer Science Engineering Student

Currently learning Generative AI, LangChain, RAG, AI Agents, and LLM Application Development.

---

## ⭐ If you found this project useful, feel free to star the repository.