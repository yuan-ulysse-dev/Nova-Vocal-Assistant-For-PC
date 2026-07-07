# Nova - Advanced Vocal Assistant 🤖✨

Nova is a futuristic, python-based vocal assistant featuring a sleek purple GUI. It handles local automated tasks, features secure local data encryption, and leverages the OpenAI GPT API for advanced conversational capabilities.

> ⚠️ **Project Status: BETA VERSION** > Nova is currently in its beta testing phase. Core features are functional, but you may encounter occasional bugs. Feel free to open an issue if you find any!

---

## 🔮 Features

- **Voice Recognition & Synthesis:** Speaks and listens fluently in French using `pyttsx3` and `SpeechRecognition`.
- **Futuristic GUI:** Clean and interface built with Tkinter, themed in deep purple and violet.
- **Dual Core Modes:** Easily switch between local quick commands (opening apps, web searches, note-taking) and **Advanced AI System Mode** powered by OpenAI.
- **Secure Encrypted History:** Automatically generates a local `historique.json` database on its first run, securing user credentials using cryptographic SHA-256 hashing algorithms.

---

## 🛠️ Installation & Setup

### 1. Prerequisites
Make sure you have **Python 3.10+** installed on your system. 

### 2. Clone the Repository

### 3. Set Up a Virtual Environment (Recommended)
python -m venv .venv
# On Windows:
.venv\Scripts\activate
# On Mac/Linux:
source .venv/bin/activate

### 4. Install Dependencies
Install the required packages using pip or in your environment settings:
-> python -m pip install pyttsx3
-> python -m pip install SpeechRecognition
-> python -m pip install openai==0.28
(Note: If you run into issues installing PyAudio on Windows, use python -m pip install pyaudio --prefer-binary)

### 🔑 Configuration Before Running:
1. Open openai_module.py.
2. Find the line: openai.api_key = "..."
3. Replace the placeholder string with your personal OpenAI API Key.
Important: Never commit your actual API key to a public GitHub repository!

🚀 How to Launch:
  Simply execute the main script from your terminal: "python main.py"

📝 Roadmap (Beta Development):
[ ] Fix potential circular import conflicts during setup.
[ ] Implement environment variables (.env) to securely hide API Keys.
[ ] Add more local custom command controls.
[ ] Improve audio device timeout safety handling.

```bash
git clone [https://github.com/YOUR_USERNAME/Nova.git](https://github.com/YOUR_USERNAME/Nova.git)
cd Nova
