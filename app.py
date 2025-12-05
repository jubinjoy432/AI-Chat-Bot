from flask import Flask, request, render_template, session
from ai_assist_utils import get_response
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
app.secret_key = "your-secret-key"

API_KEY = os.getenv("GEMINI_API_KEY")

@app.route("/", methods=["GET", "POST"])
def home():
    if "history" not in session:
        session["history"] = []

    error = None

    if request.method == "POST":
        user_text = request.form.get("user_input", "").strip()

        if not user_text:
            error = "Please enter a question."
        else:
            ai_output = get_response(user_text, API_KEY)
            session["history"].append({"user": user_text, "bot": ai_output})
            session.modified = True

    return render_template("index.html", history=session["history"], error=error)


if __name__ == "__main__":
    app.run(debug=True)
