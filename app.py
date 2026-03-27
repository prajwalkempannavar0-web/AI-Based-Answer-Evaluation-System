from flask import Flask, render_template, request
import os, re
from pdf_reader import extract_text, extract_questions_and_marks
from evaluator import evaluate_answer

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/evaluate", methods=["POST"])
def evaluate():
    q_pdf = request.files["question"]
    k_pdf = request.files["key"]
    s_pdf = request.files["student"]

    q_path = os.path.join(UPLOAD_FOLDER, q_pdf.filename)
    k_path = os.path.join(UPLOAD_FOLDER, k_pdf.filename)
    s_path = os.path.join(UPLOAD_FOLDER, s_pdf.filename)

    q_pdf.save(q_path)
    k_pdf.save(k_path)
    s_pdf.save(s_path)

    q_text = extract_text(q_path)
    k_text = extract_text(k_path)
    s_text = extract_text(s_path)

    questions = extract_questions_and_marks(q_text)
    key_answers = re.split(r"Q\d+\.", k_text)[1:]
    student_answers = re.split(r"Q\d+\.", s_text)[1:]

    result = []
    total_marks = 0
    obtained = 0

    for i, (q, max_m) in enumerate(questions):
        sim, score = evaluate_answer(
            key_answers[i], student_answers[i], max_m
        )
        result.append({
            "question": q,
            "max_marks": max_m,
            "marks_awarded": score
        })
        total_marks += max_m
        obtained += score

    return render_template(
        "index.html",
        result=result,
        total=f"{round(obtained,2)} / {total_marks}"
    )

app.run(debug=True)

