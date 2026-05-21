# AI Python Tutor
An interactive, AI-powered tutoring system designed to help beginner students learn introductory Python programming. Built with Python, Streamlit, and the OpenAI API.

## Features
This tutor dynamically detects the user's intent to switch between five specialized learning modes:
* **Concept Explainer:** Breaks down Python fundamentals simply.
* **Code Example Generator:** Provides annotated, easy-to-understand code snippets.
* **Practice Exercise Creator:** Generates custom coding challenges for beginners.
* **Error Debugger:** Identifies syntax/logic bugs and explains how to fix them.
* **Feedback Provider:** Evaluates user-submitted code and offers constructive guidance.

**Bonus Feature:** The system includes a live Session Analytics dashboard that tracks prompt/completion tokens and calculates real-time API cost estimations.

## Prerequisites
* Python 3.8+
* An active OpenAI API Key

## Installation & Setup
1. Clone this repository to your local machine.
2. Navigate to the project directory and install the required dependencies:
   ```bash
   python -m pip install -r requirements.txt

## Set your OpenAI API key as an environment variable:
Set your OpenAI API key as an environment variable:
1. Mac/Linux: export OPENAI_API_KEY="your-api-key-here"
2. Windows (PowerShell): $env:OPENAI_API_KEY="your-api-key-here"

## Running the Application:
This project uses Streamlit for its web interface. To launch the app, run the following command in your terminal:
    python -m streamlit run app.py
The application will automatically open in your default web browser.
