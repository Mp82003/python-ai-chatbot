# Python AI Chatbot using OpenAI API

A terminal-based AI chatbot built using Python and the OpenAI API. It allows users to interact with an AI assistant through continuous conversations.

## Features

- AI-generated responses using OpenAI API.
- Continuous conversation through a Python while loop.
- Conversation history to maintain context.
- Exit functionality using `bye` or `exit`.
- Basic API error handling.
- Secure API key configuration using environment variables.

## Technologies Used

- Python
- OpenAI Python SDK
- OpenAI Responses API
- JSON
- python-dotenv
- Git and GitHub

## Project Structure

```text
python-ai-chatbot/
├── .env
├── .gitignore
├── .venv/
├── chatbot.py
└── requirements.txt
```

## Installation and Setup

1. Clone the repository:

```bash
git clone git@github.com:Mp82003/python-ai-chatbot.git
cd python-ai-chatbot
```

2. Create a virtual environment:

```bash
py -m venv .venv
```

3. Activate the environment in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

5. Create a `.env` file in the project root:

```text
OPENAI_API_KEY=your_openai_api_key
```

Replace the placeholder with your own API key.

## Run the Chatbot

```bash
python chatbot.py
```

Type `bye` or `exit` to end the conversation.

## Security

- API keys are stored in environment variables.
- The `.env` file is excluded through `.gitignore`.
- Never upload API keys or other secrets to GitHub.

## Conversation History

The chatbot stores conversation history in memory during the current session. History is cleared when the program exits.

## Future Improvements

- Streaming AI responses.
- Improved error handling and retry logic.
- Persistent conversation history.
- Web-based chatbot interface.

## Author

Developed as a hands-on Python and AI API integration project.
