from flask import Flask, render_template, request, jsonify
import os
import json
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['ALLOWED_EXTENSIONS'] = {'pdf', 'docx'}

# Mock AI analysis function (replace with Gemini API later)
def analyze_resume(file_path):
    # Placeholder response
    return {
        "match_score": 78,
        "strengths": ["Python", "Data Analysis", "Problem Solving"],
        "improvements": ["Communication Skills", "Leadership Experience"],
        "skills_matrix": {
            "Required Skills": 80,
            "Bonus Skills": 50,
            "Missing Skills": 20
        }
    }

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

@app.route('/')
def home():
    return render_template('candidate.html')

@app.route('/hr')
def hr_dashboard():
    with open('data/mock_resumes.json') as f:
        resumes = json.load(f)
    return render_template('hr.html', resumes=resumes)

@app.route('/upload_resume', methods=['POST'])
def upload_resume():
    if 'resume' not in request.files:
        return jsonify({"error": "No file part"}), 400
    file = request.files['resume']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(path)
        analysis = analyze_resume(path)
        return jsonify(analysis)
    else:
        return jsonify({"error": "File type not allowed"}), 400

if __name__ == '__main__':
    app.run(debug=True)
