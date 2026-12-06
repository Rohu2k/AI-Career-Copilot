# 🚀 AI Career Copilot

An AI-powered web app that analyzes your resume against your dream job role and gives you a **skill-gap breakdown, a step-by-step learning roadmap, and interview questions to prepare**, all in one place.

> Paste your resume (or upload a PDF/DOCX), enter your target role, and get a tailored career plan in seconds.

---

## 📸 Screenshots

| Dashboard | Analysis & Skill Match |
|---|---|
| ![Dashboard](docs/screenshots/dashboard.png) | ![Analysis](docs/screenshots/analysis.png) |

| Learning Roadmap & Interview Prep | Analysis History |
|---|---|
| ![Roadmap](docs/screenshots/roadmap.png) | ![History](docs/screenshots/history.png) |

---

## 🎯 Problem Statement

Students and freshers often apply for jobs without knowing:

- How well their resume actually matches the role they want
- Which skills they are missing
- What to learn first, and in what order
- What interview questions to expect

Generic career advice doesn't help because it isn't based on *their* resume.

## 💡 Solution

AI Career Copilot compares your resume with your target role and generates a personalized report:

1. You enter a **target role** (e.g. *Python Developer*).
2. You **paste resume text** or **upload a PDF / DOCX**.
3. The app extracts the resume content and runs an AI analysis.
4. You get a **skill match score**, **matched vs. missing skills**, a **staged roadmap**, and **interview questions**.
5. Every report is **saved to your history** so you can revisit it anytime.

---

## ✨ Features

- 🔐 **User authentication**: sign up, log in, log out
- 📄 **Resume input**: paste text or upload `.pdf` / `.docx` (drag & drop supported)
- 🎯 **Target role analysis** with quick-pick role chips
- 📊 **Skill coverage score** shown as an animated progress ring
- ✅ **Matching skills** and ⚠️ **missing skills & gaps** shown as chips
- 🗺️ **Recommended roadmap**: stage-by-stage learning path with expandable steps
- ❓ **Top interview questions** to prepare for the chosen role
- 🕘 **Analysis history**: saved reports with match % and skill counts
- 🖨️ **Print / Download as PDF** for any report
- 🌗 **Dark / Light theme toggle**
- 📱 **Responsive** UI (desktop, tablet, mobile)

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| Templating | Jinja2 |
| Frontend | HTML5, CSS3 (custom design system, glassmorphism), Vanilla JavaScript |
| AI / NLP | <!-- TODO: add the LLM / API you used, e.g. Google Gemini, OpenAI, Groq --> |
| Resume parsing | <!-- TODO: add libraries, e.g. PyPDF2 / pdfplumber, python-docx --> |
| Database | <!-- TODO: e.g. SQLite / SQLAlchemy --> |
| Version control | Git, GitHub |

---

## 📁 Project Structure

```
AI-Career-Copilot/
├── app.py                 # Flask app & routes
├── templates/             # Jinja2 templates (base, dashboard, result, history, auth)
├── static/
│   ├── css/style.css      # Design system & components
│   └── js/app.js          # Upload zone, theme toggle, loading states
├── requirements.txt
└── README.md
```

> Update this tree to match your actual folders.

---

## ⚙️ Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Rohu2k/AI-Career-Copilot.git
cd AI-Career-Copilot
```

### 2. Create a virtual environment

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set environment variables

Create a `.env` file in the project root:

```env
SECRET_KEY=your_secret_key
API_KEY=your_ai_api_key
```

> Never commit your `.env` file or API keys.

### 5. Run the app

```bash
flask run
```

Open **http://127.0.0.1:5000** in your browser.

---

## 🧭 How It Works

```
Resume (text / PDF / DOCX)  +  Target Role
              │
              ▼
      Text extraction & cleaning
              │
              ▼
        AI analysis prompt
              │
              ▼
 Match score · Matched skills · Missing skills
 Roadmap stages · Interview questions
              │
              ▼
   Saved to history · Shown in dashboard UI
```

---

## 🔮 Future Improvements

- Job description matching (paste a JD instead of a role)
- ATS-friendly resume rewrite suggestions
- Progress tracking for roadmap stages
- Export report as a styled PDF
- Deployment with a live demo link

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome. Feel free to open an issue or submit a pull request.

## 👤 Author

**Rohit**
GitHub: [@Rohu2k](https://github.com/Rohu2k)

---

⭐ If you found this project useful, consider giving it a star!
