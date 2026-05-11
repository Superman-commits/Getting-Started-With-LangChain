# Getting Started With LangChain

    A small demo project showing how to create and invoke agents with LangChain

## Features

- AI greets the user
- AI provides weather updates for a given city

## How it works

- We create some niche-focused functions and use it as tools to provide the AI with context
- We create an AI agent with Langchain library, providing it with model name, tools and system prompt
- We then invoke this AI agent with some static messages mimicking how the user will chat with a chatbot
- The AI model understands the inputs, recognizes the tools with which they have to answer and then, they respond

## Setup

1. Clone this git repo:

    git clone https://github.com/Superman-commits/Getting-Started-With-LangChain.git


2. Install the python packages with this command:

    pip install -r requirements.txt


3. Sign into Google AI Studio, create a new project and then create a API key. Copy that API key and paste it into a .env file with this name GEMINI_API_KEY or any suitable name preferred. Refer the .env.example file for how the .env file must look like.


4. Run this command in the terminal and watch the output:

    python app.py


5. The output is shown in the terminal screen


6. You can experiment by changing the message inputs in the app.py file