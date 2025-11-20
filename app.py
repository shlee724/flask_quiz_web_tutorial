from flask import Flask, render_template, request, redirect, url_for
import random

app = Flask(__name__)

QUIZ = [
    {
        "question": "저희 동아리 이름 'COMET'은 무엇의 약자인지 고르시오",
        "options": [
            "Cool Meet Time",
            "Chill guy Medical Team",
            "Cola Mugggo sippen Time",
            "Coding Medical Technology"
        ],
        "answer": 3  # 4번 (인덱스 3)
    },
    {
        "question": "COMET에서는 무엇을 하나요?",
        "options": [
            "스터디",
            "KMEA 연계 활동",
            "멘토링 및 네트워킹",
            "친목 도모 및 모임 활동",
            "모두"
        ],
        "answer": 4  # 5번 (인덱스 4)
    },
    {
        "question": "어떤 사람이 지원할 수 있나요?",
        "options": [
            "코딩을 잘 모르시는 분",
            "코딩을 이미 잘 하시는 분",
            "의료 창업이나 연구에 관심있는 분",
            "밥만 드시러 오실 분",
            "모두"
        ],
        "answer": 4  # 5번 (인덱스 4)
    },
    {
        "question": "코멧에 지원하려면?",
        "options": [
            "코멧 회장 이승호(010-2870-8710)으로 연락",
            "교수님께 연락",
            "김정란 학장님께 연락",
            "충남대 총장님께 연락"
        ],
        "answer": 0  # 1번 (인덱스 0)
    },
    {
        "question": "코멧은 재미있는 동아리일까요?",
        "options": [
            "네!",
            "아니요"
        ],
        "answer": 0  # 1번 (인덱스 0)
    }
]

PRIZES = ["쌀과자", "막대사탕"]

@app.route("/")
def home():
    return redirect(url_for("quiz"))

@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    if request.method == "POST":
        for i, q in enumerate(QUIZ):
            user_answer = request.form.get(f"q{i}", "").strip()
            try:
                selected_index = int(user_answer)
            except ValueError:
                return render_template("quiz.html", quiz=QUIZ, error=True)
            if selected_index != q["answer"]:
                return render_template("quiz.html", quiz=QUIZ, error=True)
        return redirect(url_for("result"))
    return render_template("quiz.html", quiz=QUIZ, error=False)

@app.route("/result")
def result():
    prize = random.choice(PRIZES)
    return render_template("result.html", prize=prize)

if __name__ == "__main__":
    app.run(debug=True)
