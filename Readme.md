# AI-Based Simple Chatbot Using Python

## Project Overview
This project is a simple text-based chatbot developed using Python. It accepts messages from users, identifies supported inputs, and provides predefined responses. The chatbot supports continuous conversations until the user chooses to exit.

## Objectives
- Understand the basic structure of a chatbot.
- Practice Python variables and input/output operations.
- Implement conditional statements.
- Use loops for continuous conversations.
- Handle unknown and blank inputs.
- Understand Git and GitHub.

## Features
- Personalized welcome message.
- Accepts user messages.
- Responds to greetings.
- Answers common questions.
- Responds to thank-you messages.
- Supports uppercase and lowercase inputs.
- Handles blank and unsupported messages.
- Provides an exit option.

## Technologies Used
- **Python 3**
- **Visual Studio Code**
- **Git**
- **GitHub**

## Python Concepts Used
- Variables
- `print()` and `input()`
- Strings and f-strings
- `if-elif-else` conditional statements
- `while` loop
- `break` statement
- String methods (`strip()` and `lower()`)

## Project Structure
```text
Simple-Python-Chatbot/
│
├── chatbot.py
├── README.md
├── requirements.txt
├── .gitignore
└── screenshots/
    ├── output.png
    └── output2.png
```

## Installation and Setup

1. **Clone the repository**
   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. **Open the project folder**
   ```bash
   cd Simple-Python-Chatbot
   ```

3. **Create a virtual environment**
   ```bash
   python3 -m venv venv
   ```

4. **Activate the virtual environment**
   * **For Ubuntu/Linux & macOS:**
     ```bash
     source venv/bin/activate
     ```
   * **For Windows:**
     ```bash
     venv\Scripts\activate
     ```

5. **Run the chatbot**
   ```bash
   python chatbot.py
   ```

## Sample Execution
```text
Welcome to AI Chatbot!

Please enter your name: Lahya
Hello Lahya! How can I help you?

You: Hi
Chatbot: Hello! How are you?

You: What is your name?
Chatbot: I am your Python Chatbot.

You: Thank you
Chatbot: You're welcome!

You: exit
Chatbot: Goodbye Lahya! Have a nice day.
```



## Testing
The chatbot was tested with:
- Valid user inputs.
- Uppercase and lowercase messages.
- Blank inputs.
- Unsupported questions.
- Exit commands.

## GitHub Repository
- **Repository Name:** Simple-Python-Chatbot
- **Repository URL:** `https://github.com/maha0104-maha/simple-python-chatbot.git`

## Author
- **Lahya** 