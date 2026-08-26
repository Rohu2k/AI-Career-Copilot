from groq import Groq
import json
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
def analyze_resume(resume_text, user_goal):
    prompt = f"""
You are an expert technical recruiter and hiring manager.
Evaluate the resume for the target role: {user_goal}

STRICT REQUIREMENTS:
- Provide concise, actionable bullet points.
- Extract relevant skills found in the resume.
- Identify critical missing skills for this role.
- Provide a clear 4-6 step learning roadmap.
- Provide 4-6 key technical interview questions.

Return STRICTLY a JSON object matching this schema:
{{
    "skills": ["Skill 1", "Skill 2"],
    "missing_skills": ["Missing Skill 1", "Missing Skill 2"],
    "roadmap": ["Step 1: Learn X", "Step 2: Build Y"],
    "interview_questions": ["Question 1?", "Question 2?"]
}}

Candidate Resume:
{resume_text}
"""
    try:
        api_key = os.environ.get("GROQ_API_KEY")
        if not api_key:
            return {
                "skills": [],
                "missing_skills": [],
                "roadmap": [],
                "interview_questions": [],
                "error": "GROQ_API_KEY is not set in environment variables."
            }

        model = os.environ.get("GROQ_MODEL", "qwen/qwen3.6-27b")
        client = Groq(api_key=api_key)
        response = client.chat.completions.create(
            model=model,
            temperature=0.3,
            max_tokens=4096,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": "You are a helpful tech career advisor. You always return valid, concise JSON matching the requested structure."},
                {"role": "user", "content": prompt}
            ]
        )

        content = response.choices[0].message.content.strip()
        
        # Robust JSON extraction in case of markdown formatting
        if "```json" in content:
            content = content.split("```json")[1].split("```")[0].strip()
        elif "```" in content:
            content = content.split("```")[1].split("```")[0].strip()

        result = json.loads(content)
        return result

    except Exception as e:
        return {
            "skills": [],
            "missing_skills": [],
            "roadmap": [],
            "interview_questions": [],
            "error": str(e)
        }


