<div align="center">

# 🤖 AI Chatbot

### A Gemini-powered conversational AI assistant with Web and CLI interfaces.

[![Live Demo](https://img.shields.io/badge/Live-Demo-brightgreen?style=for-the-badge&logo=streamlit)](https://tg-ai-chatbot.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Framework-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Google Gemini](https://img.shields.io/badge/Google-Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)](https://ai.google.dev/)

</div>

---

## 📌 Overview

AI Chatbot is a Python-based conversational AI application powered by Google's Gemini models through the Google GenAI SDK.

The project provides two ways to interact with the AI assistant: a web-based interface built with Streamlit and a command-line interface (CLI). Users can have conversations with Gemini through either interface.

The web application includes a clean, responsive bottom toolbar for selecting Gemini models and adjusting response temperature, header controls for exporting or clearing conversations, and built-in session rate limiting.

### 🚀 Live Demo

Experience the web version here:

**[Launch AI Chatbot](https://tg-ai-chatbot.streamlit.app/)**

_Note: The live demo provides access to the Streamlit web version and runs on a shared free-tier API quota, so temporary rate limits may occur. In-session chat history resets on page refresh._

---

## ✨ Key Features

- **Dual Interface Support:** Interact with the AI assistant through a Streamlit web application or a command-line interface.
- **Gemini-Powered Conversations:** Generate AI responses using Google's Gemini models.
- **Streaming Responses:** Receive progressively generated responses in the Streamlit application.
- **Session-Based Chat History:** Maintain conversation history during the active application session.
- **Responsive Bottom Toolbar:** Select from multiple Gemini models and adjust response temperature via a popover menu fixed neatly above the chat input (styled for both desktop and mobile screens).
- **Export Chat History:** Download the current conversation as a formatted Markdown (`.md`) file using the header **Save** button.
- **Clear Chat:** Reset the conversation and start a fresh chat session with one click.
- **Built-in Usage Protection:** Includes per-session message limits (15 messages), a 3-second cooldown between messages, and a 1,000-character input limit to reduce spam and preserve API quota.
- **Error Handling:** Handle API errors and connection issues in the web application, with exception handling in the CLI.
- **Environment Variable Support:** Load the Gemini API key securely from a `.env` file locally and Streamlit Secrets in cloud deployment.

---

## 🛠️ Tech Stack

| Technology                        | Purpose                         |
| :-------------------------------- | :------------------------------ |
| Python                            | Core programming language       |
| Streamlit                         | Web application framework       |
| Google GenAI SDK (`google-genai`) | Gemini API integration          |
| python-dotenv                     | Environment variable management |
| Streamlit Community Cloud         | Web application deployment      |

---

## ⚙️ Getting Started

Follow these instructions to set up and run the project locally.

### 1. Clone the Repository

```bash
git clone [https://github.com/thisum-gamage/AI-Chat-Bot.git](https://github.com/thisum-gamage/AI-Chat-Bot.git)
```

### 2. Navigate to the Project Directory

```bash
cd AI-Chat-Bot
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the root directory and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Important:** Keep your API key private. Never commit your `.env` file to GitHub.

---

## ▶️ Running the Application

The project supports two execution modes.

### 🌐 Web Application (Streamlit)

Run the following command:

```bash
streamlit run app.py
```

The application will open in your default browser, usually at:

```text
http://localhost:8501
```

### 💻 Command-Line Interface (CLI)

Run the CLI version using:

```bash
python main.py
```

Start chatting directly in your terminal.

To exit the conversation, type:

```text
exit
```

---

## 📁 Project Structure

```text
AI-Chat-Bot/
│
├── .devcontainer/
│   └── devcontainer.json
│
├── .gitignore
├── app.py              # Streamlit web application
├── main.py             # Command-line interface
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
```

---

<div align="center">

**If you find this project interesting, consider giving it a ⭐ on GitHub!**

Made with ❤️ by [Thisum Gamage](https://github.com/thisum-gamage)

</div>
