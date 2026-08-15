# AI Chatbot

A simple AI-powered chatbot built with **Python**, **LiteLLM**, **Groq API**, and **Llama 3.1**. The chatbot allows users to interact with an AI assistant through a command-line interface.

## Features

* 🤖 AI-powered conversational chatbot
* 💬 Maintains conversation history during the session
* 🧠 Uses Llama 3.1 for generating responses
* ⚡ Uses Groq for fast AI inference
* 🔌 LiteLLM for connecting to the language model
* 🧵 Uses Python threading to handle AI responses
* 🚪 Simple `exit` command to close the chatbot

## Technologies Used

* **Python**
* **LiteLLM**
* **Groq API**
* **Llama 3.1**
* **python-dotenv**
* **Python Threading**

## Project Structure

   text
AI-Chatbot/
│
├── main.py
├── requirements.txt
└── README.md


## How It Works

The chatbot accepts a user's message and sends it to the selected Llama 3.1 language model through LiteLLM and the Groq API.

  text
User
  ↓
Python Chatbot
  ↓
LiteLLM
  ↓
Groq API
  ↓
Llama 3.1
  ↓
AI Response
  ↓
User


## Installation

### 1. Clone the repository

  bash
git clone https://github.com/YOUR_USERNAME/AI-Chatbot.git


### 2. Open the project folder

   bash
cd AI-Chatbot


### 3. Install the required packages

   bash
pip install -r requirements.txt


### 4. Configure your API key

Create a ".env" file in the project directory and add your API key as an environment variable.

### 5. Run the chatbot

  bash
python main.py


## Example

   text
🤖 AI Chatbot (type 'exit' to quit)

You: What is artificial intelligence?

Bot: [AI-generated response]

You: exit

Bot: Goodbye!

![AI Chatbot](Screenshot/1.png)

## Future Improvements

Some possible future improvements include:

* Web-based user interface
* Streaming AI responses
* Conversation history storage
* Multiple AI model selection
* Database integration
* Document-based question answering using RAG

## Learning Outcomes

This project provided practical experience with:

* Python application development
* Large Language Model integration
* API-based AI services
* Conversation management
* Multithreading
* Environment variable management

## Author: waak-gimhan





provide feedback.
