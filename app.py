from flask import Flask, render_template, request, redirect, session, url_for
from db import Base, engine, Sessionlocal
from ai import analyze_resume
import models
import PyPDF2
import docx
import json

app = Flask(__name__)
app.secret_key = "Roko07"

# Create DB tables
Base.metadata.create_all(bind=engine)


# Home Page
@app.route("/")
def home():
    if "user" in session:
        return redirect("/dashboard")
    return redirect("/login")


# SIGNUP Page
@app.route("/signup", methods=["GET", "POST"])
@app.route("/Signup", methods=["GET", "POST"])
def signup():
    if "user" in session:
        return redirect("/dashboard")

    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "").strip()

        if not email or not password:
            return render_template("signup.html", error="Email and password are required.")

        db = Sessionlocal()
        try:
            existing_user = db.query(models.User).filter_by(email=email).first()
            if existing_user:
                return render_template("signup.html", error="User with this email already exists.")

            user = models.User(email=email, password=password)
            db.add(user)
            db.commit()
            return redirect("/login")
        except Exception as e:
            db.rollback()
            return render_template("signup.html", error=f"Database error: {str(e)}")
        finally:
            db.close()

    return render_template("signup.html")


# LOGIN Page
@app.route("/login", methods=["GET", "POST"])
def login():
    if "user" in session:
        return redirect("/dashboard")

    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "").strip()

        db = Sessionlocal()
        try:
            user = db.query(models.User).filter_by(email=email, password=password).first()
            if user:
                session["user"] = user.email
                return redirect("/dashboard")
            else:
                return render_template("login.html", error="Invalid email or password.")
        finally:
            db.close()

    return render_template("login.html")


# DASHBOARD
@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    if "user" not in session:
        return redirect("/login")

    result = None

    if request.method == "POST":
        user_goal = request.form.get("role", "").strip()
        resume_text = request.form.get("resume", "").strip()
        file = request.files.get("file")

        # FILE HANDLING
        if file and file.filename != "":
            if file.filename.lower().endswith(".pdf"):
                try:
                    pdf_reader = PyPDF2.PdfReader(file)
                    text = ""
                    for page in pdf_reader.pages:
                        extracted = page.extract_text()
                        if extracted:
                            text += extracted + "\n"
                    if text.strip():
                        resume_text = text.strip()
                except Exception as e:
                    result = {"error": f"PDF parsing error: {str(e)}"}

            elif file.filename.lower().endswith((".docx", ".doc")):
                try:
                    doc = docx.Document(file)
                    text = ""
                    for para in doc.paragraphs:
                        text += para.text + "\n"
                    if text.strip():
                        resume_text = text.strip()
                except Exception as e:
                    result = {"error": f"Docx parsing error: {str(e)}"}

        if not resume_text:
            result = {"error": "Please provide a resume by pasting text or uploading a file (.pdf / .docx)."}
        elif not user_goal:
            result = {"error": "Please specify your target role / goal."}
        else:
            try:
                result = analyze_resume(resume_text, user_goal)

                # Save to DB
                db = Sessionlocal()
                try:
                    user = db.query(models.User).filter_by(email=session["user"]).first()
                    if user:
                        report = models.Reports(
                            user_id=user.id,
                            resume_text=resume_text,
                            result=json.dumps(result),
                        )
                        db.add(report)
                        db.commit()
                except Exception as e:
                    db.rollback()
                finally:
                    db.close()

            except Exception as e:
                result = {"error": f"AI error: {str(e)}"}

    return render_template(
        "dashboard.html",
        user=session["user"],
        result=result
    )


# HISTORY
@app.route("/history")
def history():
    if "user" not in session:
        return redirect("/login")

    db = Sessionlocal()
    try:
        user = db.query(models.User).filter_by(email=session["user"]).first()
        reports = db.query(models.Reports).filter_by(user_id=user.id).all() if user else []

        parsed_reports = []
        for r in reports:
            try:
                parsed_result = json.loads(r.result) if r.result else {}
            except Exception:
                parsed_result = {}

            parsed_reports.append({
                "resume": r.resume_text,
                "result": parsed_result
            })
    finally:
        db.close()

    return render_template("history.html", reports=parsed_reports)


# LOGOUT
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/login")


if __name__ == "__main__":
    app.run(debug=True)

