# 🧠 Neuro AI Study Planner

An AI-powered study planning web application built with Flask and Google Gemini AI. Neuro AI Study Planner helps students organize their subjects, generate personalized study plans, and improve their focus through a Pomodoro-style study timer.

## 🚀 Project Overview

Neuro AI Study Planner is designed to make studying more organized and productive. It combines a simple dashboard, subject management, AI-powered study planning, and focus tracking in one web application.

The project is being developed as a personal portfolio project to explore the practical use of Python, Flask, and Generative AI.

## ✨ Features

- **AI Study Planner:** Generate personalized study plans using Google Gemini AI.
- **Study Recommendations:** Get AI-generated suggestions based on your study goals.
- **Dashboard:** View study-related information in a centralized interface.
- **Subject Management:** Organize your subjects.
- **Focus Timer:** Use a Pomodoro-style timer for focused study sessions.
- **Modern UI:** Dark-themed interface with a clean, futuristic design.

## 🛠️ Tech Stack

- Python
- Flask
- Google Gemini AI
- HTML5
- CSS3
- JavaScript
- SQLite

## 📂 Project Structure

```text
NeuroPlan-AI/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── planner.html
│   ├── subjects.html
│   └── focus.html
│
└── database.db
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/ompchavan1906-lab/neuro-ai-study-planner.git
```

### 2. Navigate to the project directory

```bash
cd neuro-ai-study-planner
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```powershell
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure your Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace `your_gemini_api_key` with your own API key.

### 7. Run the application

```bash
python app.py
```

Open your browser and visit:

http://127.0.0.1:5000

## 🔐 Environment Variables

The application uses the following environment variable:

| Variable | Description |
|---|---|
| `GEMINI_API_KEY` | API key for Google Gemini AI |

**Security:** Never upload your `.env` file or API key to GitHub.

## 🎯 Project Goal

The goal of Neuro AI Study Planner is to explore how Generative AI can help students create structured study plans and build better study habits.

## 👨‍💻 Developer

**Om Chavan**

B.Tech Computer Science & Engineering

GitHub: [ompchavan1906-lab](https://github.com/ompchavan1906-lab)

---

⭐ If you find this project interesting, consider giving it a star!
