from flask import Flask, render_template, request
import google.generativeai as genai

app = Flask(__name__)

# Replace with your Gemini API Key
genai.configure(api_key="YOUR_GEMINI_API_KEY")

model = genai.GenerativeModel("gemini-2.5-flash")

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/generate', methods=['POST'])
def generate():

    name = request.form['name']
    email = request.form['email']
    phone = request.form['phone']
    education = request.form['education']
    skills = request.form['skills']
    projects = request.form['projects']
    internships = request.form['internships']
    certifications = request.form['certifications']
    job_role = request.form['job_role']
    linkedin = request.form['linkedin']
    github = request.form['github']

    prompt = f"""
    Create a professional ATS-friendly resume and portfolio.

    Name: {name}
    Email: {email}
    Phone: {phone}
    Target Role: {job_role}

    Education:
    {education}

    Skills:
    {skills}

    Projects:
    {projects}

    Internships:
    {internships}

    Certifications:
    {certifications}

    LinkedIn:
    {linkedin}

    GitHub:
    {github}

    Generate:

    1. Professional Summary
    2. Career Objective
    3. Technical Skills
    4. Project Descriptions
    5. Internship Experience
    6. Certifications Section
    7. Portfolio About Me Section
    8. ATS-Friendly Resume Content
    """

    response = model.generate_content(prompt)

    return render_template(
        "resume.html",
        name=name,
        email=email,
        phone=phone,
        linkedin=linkedin,
        github=github,
        result=response.text
    )


@app.route('/project')
def project():
    return render_template('project.html')


@app.route('/generate-project', methods=['POST'])
def generate_project():

    domain = request.form['domain']
    level = request.form['level']
    project_type = request.form['project_type']

    prompt = f"""
    Generate a professional software project.

    Domain: {domain}
    Difficulty: {level}
    Type: {project_type}

    Provide:

    1. Project Title
    2. Problem Statement
    3. Objectives
    4. Features
    5. Technology Stack
    6. Folder Structure
    7. Database Design
    8. Step-by-Step Development Plan
    9. Future Scope
    10. Resume Description
    """

    response = model.generate_content(prompt)

    return render_template(
        'project_result.html',
        result=response.text
    )


if __name__ == '__main__':
    app.run(debug=True)