from flask import Flask, render_template, request
import PyPDF2

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():

    file = request.files['resume']

    try:
        pdf_reader = PyPDF2.PdfReader(file)
    except:
        return "Please upload a valid PDF file."

    text = ""

    for page in pdf_reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    skills_list = [
        "Python",
        "Java",
        "SQL",
        "Machine Learning",
        "Deep Learning",
        "TensorFlow",
        "PyTorch",
        "Flask",
        "HTML",
        "CSS",
        "JavaScript",
        "Pandas",
        "NumPy",
        "Scikit-learn",
        "Git",
        "GitHub"
    ]

    found_skills = []

    for skill in skills_list:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    score = int((len(found_skills) / len(skills_list)) * 100)

    missing_skills = []

    for skill in skills_list:
        if skill not in found_skills:
            missing_skills.append(skill)

    job_role = "General Candidate"

    if "Machine Learning" in found_skills or "Deep Learning" in found_skills:
        job_role = "Machine Learning Engineer"

    elif "SQL" in found_skills and "Pandas" in found_skills:
        job_role = "Data Analyst"

    elif "HTML" in found_skills and "CSS" in found_skills and "JavaScript" in found_skills:
        job_role = "Web Developer"

    elif "Python" in found_skills and "Flask" in found_skills:
        job_role = "Python Developer"

    return render_template(
        'result.html',
        text=text,
        skills=found_skills,
        score=score,
        missing_skills=missing_skills,
        job_role=job_role
    )

if __name__ == '__main__':
    app.run(debug=True)