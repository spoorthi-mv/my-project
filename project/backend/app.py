from flask import Flask, render_template, request, jsonify
import pdfplumber
from nlp_model import answer_question_from_pdf_text
import os

app = Flask(__name__)

# Ensure uploads folder exists
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def extract_text_from_pdf(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/ask', methods=['POST'])
def ask_question():
    if 'pdf' not in request.files or 'question' not in request.form:
        return jsonify({"error": "PDF file and question are required."}), 400

    pdf_file = request.files['pdf']
    question = request.form['question']
    
    pdf_text = extract_text_from_pdf(pdf_file)
    answer = answer_question_from_pdf_text(pdf_text, question)
    
    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(debug=True)
