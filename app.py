from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "quiz_secret_key"

# Quiz Questions
questions = [
    {
        "question": "What is the capital of France?",
        "options": ["Berlin", "Madrid", "Paris", "Rome"],
        "answer": "Paris"
    },
    {
        "question": "Which programming language is used for web apps?",
        "options": ["Python", "Java", "HTML", "All of the above"],
        "answer": "All of the above"
    },
    {
        "question": "Who created Python?",
        "options": ["Guido van Rossum", "Dennis Ritchie", "James Gosling", "Bjarne Stroustrup"],
        "answer": "Guido van Rossum"
    },
    {
        "question": "Which data type stores key-value pairs?",
        "options": ["List", "Tuple", "Dictionary", "Set"],
        "answer": "Dictionary"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["#", "//", "/* */", "--"],
        "answer": "#"
    }
]


@app.route("/")
def home():
    session["score"] = 0
    session["current_question"] = 0
    return render_template("index.html")


@app.route("/quiz", methods=["GET", "POST"])
def quiz():

    if "current_question" not in session:
        return redirect(url_for("home"))

    q_index = session["current_question"]

    if request.method == "POST":
        selected = request.form.get("answer")

        if selected:
            if selected == questions[q_index]["answer"]:
                session["score"] += 1

        session["current_question"] += 1
        q_index = session["current_question"]

    if q_index >= len(questions):
        return redirect(url_for("result"))

    question = questions[q_index]

    return render_template(
        "quiz.html",
        question=question,
        q_num=q_index + 1,
        total=len(questions)
    )


@app.route("/result")
def result():
    score = session.get("score", 0)
    total = len(questions)
    return render_template("result.html", score=score, total=total)


@app.route("/restart")
def restart():
    session.clear()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)