# ChatBot – AI Study Assistant 🤖

An AI-powered chatbot built with Python, Flask, and the OpenAI API. ChatBot provides an interactive conversational experience designed to help students explore academic subjects, ask questions, and learn new concepts.

## 📌 Project Overview

ChatBot – AI Study Assistant is a web-based application that connects a Python Flask backend to the OpenAI API. Users can enter questions through a simple web interface and receive AI-generated responses in real time.

This project was developed to explore AI integration, backend development, and frontend web technologies.

## ✨ Features

- **AI-Powered Conversations:** Send questions and receive AI-generated responses.
- **Interactive Chat Interface:** Communicate with the assistant through a browser.
- **Clear Chat:** Reset the conversation displayed in the interface.
- **Responsive Design:** Clean interface designed for different screen sizes.
- **API Integration:** Connects to OpenAI through a Flask backend.
- **Secure API Configuration:** Loads API credentials from environment variables.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| OpenAI API | AI-generated responses |
| HTML5 | Webpage structure |
| CSS3 | Interface styling |
| JavaScript | Chat functionality |
| python-dotenv | Environment variable management |

## 📸 Screenshots

### Chat Interface

<!-- Add your screenshot to the screenshots folder using the filename chatbot-home.png -->

![ChatBot Interface](screenshots/chatbot-home.png)

### Example Conversation

<!-- Add another screenshot using the filename chatbot-conversation.png -->

![ChatBot Conversation](screenshots/chatbot-conversation.png)

## 📂 Project Structure

```text
chatbot-study-assistant/
│
├── app.py
├── README.md
├── .env.example
├── .gitignore
│
├── screenshots/
│   ├── chatbot-home.png
│   └── chatbot-conversation.png
│
├── static/
│   ├── script.js
│   └── style.css
│
└── templates/
    └── index.html
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Anderson035/chatbot-study-assistant.git
```

### 2. Navigate into the project directory

```bash
cd chatbot-study-assistant
```

### 3. Create a Python virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the virtual environment

For macOS and Linux:

```bash
source venv/bin/activate
```

### 5. Install the required packages

```bash
pip install flask openai python-dotenv
```

### 6. Configure your API key

Create a `.env` file in the main project directory.

Add your OpenAI API key:

```text
OPENAI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your own API key.

### 7. Run the application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## 🔐 Security

- API credentials are stored in a local `.env` file.
- The `.env` file is excluded from Git through `.gitignore`.
- Never upload or publicly share your OpenAI API key.
- Each user must configure their own API key to run the application.
- API usage may incur charges depending on the OpenAI account and usage.

## 🚀 Future Improvements

Planned enhancements include:

- Conversation memory.
- Study modes for quizzes and exam preparation.
- Improved AI response formatting.
- Additional error handling and input validation.
- Enhanced user interface and accessibility.

## 👨‍💻 Developer

**Anderson Baquiz**

Information Technology Student at St. Joseph's University, New York.

- GitHub: [Anderson035](https://github.com/Anderson035)
- Project: [ChatBot – AI Study Assistant](https://github.com/Anderson035/chatbot-study-assistant)

---

*Developed as a personal project to explore Python development, AI integration, and web application technologies.*
