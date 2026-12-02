from flask import Flask, render_template, request, jsonify, session
from google import genai
from dotenv import load_dotenv
import os
import json
from datetime import datetime
import uuid

load_dotenv()
app = Flask(__name__)
app.secret_key = 'Neuro-ai-secret-key-2024'

# Mock data
subjects_data = [
    {"name": "Mathematics", "hours": 12, "topics": ["Calculus", "Algebra", "Geometry"]},
    {"name": "Physics", "hours": 8, "topics": ["Mechanics", "Thermodynamics", "Electromagnetism"]},
    {"name": "Computer Science", "hours": 15, "topics": ["Python", "Data Structures", "Algorithms"]},
    {"name": "Chemistry", "hours": 10, "topics": ["Organic", "Inorganic", "Physical"]},
]

stats_data = {
    "total_subjects": 4,
    "study_sessions": 23,
    "focus_hours": 47
}

@app.route('/')
def dashboard():
    return render_template('dashboard.html', stats=stats_data)

@app.route('/subjects')
def subjects():
    return render_template('subjects.html', subjects=subjects_data)

@app.route('/planner', methods=['GET', 'POST'])
def planner():
    if request.method == 'POST':
        data = request.json
        study_plan = generate_ai_study_plan(data)
        recommendations = generate_ai_recommendations(data)
        
        return jsonify({
            'study_plan': study_plan,
            'recommendations': recommendations
        })
    
    return render_template('planner.html')

@app.route('/focus')
def focus():
    return render_template('focus.html')

def generate_ai_study_plan(data):
    prompt = f"""
    Create a realistic weekly study plan.

    Subjects: {data.get('subjects', 'Not specified')}
    Available study time: {data.get('hours', 5)} hours per week
    Focus level: {data.get('focus', 'Medium')}

    Include:
    - Daily study schedule
    - Topics to cover
    - Break times
    - Revision sessions

    Keep the plan practical and easy to follow.
    """

    try:
        client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY")
        )

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return response.text

    except Exception as e:
        print("Gemini Study Plan Error:", e)
        return "Unable to generate study plan. Please check your API key or try again."

def generate_ai_recommendations(data):
    prompt = f"""
    Give study productivity recommendations for:

    Subjects: {data.get('subjects', 'Not specified')}
    Study hours: {data.get('hours', 5)}
    Focus level: {data.get('focus', 'Medium')}

    Include:
    - 3 practical productivity tips
    - 2 motivational quotes
    - Study environment suggestions
    - Focus techniques

    Keep the response simple and useful.
    """

    try:
        client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY")
        )

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return response.text

    except Exception as e:
        print("Gemini Recommendations Error:", e)
        return "Unable to generate recommendations. Please check your API key or try again."
if __name__ == '__main__':
    app.run(debug=True)
   