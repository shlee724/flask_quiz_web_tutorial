from flask import Flask, render_template, request, redirect, url_for
import random

app = Flask(__name__)

QUIZ = [
    {"question": "사과는 영어로?", "answer": "apple"},
    {"question": "5 + 3 = ?", "answer": "8"},
]

PRIZES = ["스타벅스 쿠폰", "편의점 상품권", "치킨 쿠폰", "에어팟 스티커"]

@app.route("/")
def home():
    return redirect(url_for("quiz"))

@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    if request.method == "POST":
        for i, q in enumerate(QUIZ):
            user_answer = request.form.get(f"q{i}", "").strip().lower()
            if user_answer != q["answer"].lower():
                return render_template("quiz.html", quiz=QUIZ, error=True)
        return redirect(url_for("result"))
    return render_template("quiz.html", quiz=QUIZ, error=False)

@app.route("/result")
def result():
    prize = random.choice(PRIZES)
    return render_template("result.html", prize=prize)

if __name__ == "__main__":
    app.run(debug=True)
