# 🤖 Smart Interview Copilot

An AI-powered mock interview assistant that helps candidates practice, get personalized questions, and receive real-time feedback to improve their interview performance.

---

## 📌 Overview

**Smart Interview Copilot** is a web-based application built to simulate a realistic interview experience. It generates role-specific and resume-based interview questions, captures candidate responses, and provides structured feedback — helping users identify gaps and improve before the real interview.

This project was built as a **team project** to explore how AI can be integrated into practical, everyday tools that solve a real problem faced by job seekers.

---

## ✨ Features

- 🎯 **Personalized Question Generation** — Generates interview questions based on role/domain and resume content
- 💬 **Interactive Q&A Flow** — Simulates a real interview session with sequential questions
- 📊 **Answer Evaluation & Feedback** — Analyzes candidate responses and gives constructive feedback
- 🗂️ **Session History** — Stores past interview sessions and responses using SQLite for review and progress tracking
- 🌐 **Web-based Interface** — Simple, accessible UI built with Flask so users can practice from anywhere
- 🔐 **User Data Persistence** — Candidate details, questions, and answers are stored securely for later access

---

## 🛠️ Tech Stack

| Layer            | Technology            |
|-------------------|------------------------|
| Backend           | Python, Flask          |
| Database          | SQLite                 |
| Frontend          | HTML, CSS, JavaScript  |
| AI/Logic          | Python-based question & evaluation logic |

---

## 📂 Project Structure

```
smart-interview-copilot/
│
├── app.py                 # Main Flask application entry point
├── templates/              # HTML templates (UI pages)
├── static/                 # CSS, JS, images
├── database/
│   └── interview.db        # SQLite database
├── models/                 # Question generation & evaluation logic
├── requirements.txt        # Python dependencies
└── README.md
```

*(Structure may vary slightly — update this section to match your actual repo layout.)*

---

## ⚙️ Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/Sumit-gill/smart-interview-copilot.git
   cd smart-interview-copilot
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open in browser**
   ```
   http://127.0.0.1:5000
   ```

---

## 🚀 How It Works

1. Candidate enters their details / uploads resume
2. System generates a set of relevant interview questions
3. Candidate answers questions through the web interface
4. Responses are evaluated and feedback is generated
5. Session data is saved to the database for future reference

---

## 🎓 What This Project Demonstrates

- End-to-end web app development using Flask
- Database design and integration with SQLite
- Applying AI/logic-based evaluation to real-world use cases
- Team collaboration on a full-stack project

---

## 👨‍💻 Author

**Sumit Gill**
📧 sumitgill7866@gmail.com
🔗 [LinkedIn](https://linkedin.com/in/sumit-gill-da) | [GitHub](https://github.com/Sumit-gill)

---

## 📄 License

This project is open source and available for educational and portfolio purposes.
