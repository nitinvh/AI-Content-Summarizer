# 🦜 AI Content Summarizer
An intelligent web application that generates concise summaries from YouTube videos and website articles using the power of Langchain and the high-speed Groq API.

## 📜 Description
This project provides a simple and efficient way to get the gist of online content without having to watch or read through it all. Just paste a URL—whether it's a lengthy YouTube video or a detailed blog post—and the application will deliver a well-structured summary. It leverages the Llama 3 model via the Groq API for fast and accurate summarization.

The user interface is built with Streamlit, making it clean, interactive, and easy to use.

## ✨ Features
Dual-Source Summarization: Supports both YouTube videos and general website URLs.

High-Speed Processing: Utilizes the Groq API for near-instantaneous summary generation.

User-Friendly Interface: A clean and simple UI built with Streamlit for a seamless experience.

Secure API Key Handling: Uses a password field in the sidebar to securely handle your Groq API key.

Input Validation: Checks for valid URLs to prevent errors.

## ⚙️ How It Works
The application follows a straightforward process to generate summaries:

User Input: The user provides a URL and their Groq API key through the Streamlit interface.

Input Validation: The application first checks if the inputs are provided and if the URL is valid.

## Content Loading:

If a YouTube URL is detected, it uses Langchain's YoutubeLoader to fetch the video's transcript.

For any other website URL, it uses the UnstructuredURLLoader to extract the text content from the page.

LLM Initialization: It initializes the ChatGroq model (llama-3.3-70b-versatile) with the user's API key.

Summarization Chain: A summarization "stuff" chain is loaded from Langchain, which is designed to take a set of documents and "stuff" them into a single prompt.

Prompting: A custom prompt is used to instruct the model to provide a summary of the given text within a 300-word limit.

Generate Summary: The chain is executed, and the LLM processes the content to generate a summary.

Display Results: The final summary is displayed on the Streamlit interface in a success box.

## 🚀 Technologies Used
Backend: Python

Web Framework: Streamlit

LLM Orchestration: Langchain

LLM Provider: Groq (running Llama 3)

URL Validation: validators library

## 🔧 Setup and Usage
To run this project locally, follow these steps:

## Clone the repository:

git clone [https://github.com/your-username/your-repo-name.git](https://github.com/your-username/your-repo-name.git)
cd your-repo-name

Create a Python virtual environment and activate it:

### For Windows
python -m venv venv
venv\Scripts\activate

### For macOS/Linux
python3 -m venv venv
source venv/bin/activate

Install the required dependencies:
(You will need to create a requirements.txt file with the content below)

pip install -r requirements.txt

## requirements.txt:

streamlit
langchain
langchain-groq
langchain-community
validators
youtube-transcript-api
unstructured
libmagic # (and other dependencies for unstructured)

Note: unstructured may have additional dependencies depending on your OS. Please refer to their official documentation for detailed installation instructions.

Run the Streamlit application:

streamlit run app.py 

(Assuming you save the code as app.py)

Use the application:

Open your web browser and go to the local URL provided by Streamlit (usually http://localhost:8501).

Enter your Groq API key in the sidebar. You can get one from the Groq Console.

Paste the YouTube or website URL you want to summarize and click the "Summarize" button.

## 📄 License
This project is licensed under the MIT License. See the LICENSE file for more details.