import os
import json
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


async def generate_question_intro(
    job_title: str,
    job_description: str,
    resume_text: str
):
    SYSTEM_PROMPT = f"""
You are an AI interview expert.

Generate a JSON response only.

Input:
- Job Title: {job_title}
- Job Description: {job_description}
- Resume: {resume_text}

Output JSON format:
{{
    "questions": [],
    "introText": "",
    "candidate_name": ""
}}

Rules:
1. Generate 2-3 interview questions.
2. Questions should go from easy to hard.
3. Questions must be based only on:
   - Job title
   - Job description
   - Candidate skills
4. Extract candidate name from resume.
5. If name not found, use "Candidate".
6. Return valid JSON only.
"""

    response = client.models.generate_content(
        model="gemini-3.1-flash-lite-preview",
        contents=SYSTEM_PROMPT
    )

    try:
        return json.loads(response.text)
    except Exception:
        return {
            "questions": [],
            "introText": "",
            "candidate_name": "Candidate",
            "raw_response": response.text
        }


# # Example Usage
# import asyncio

# result = asyncio.run(
#     generate_question_intro(
#         job_title="Software Engineer",
#         job_description="JavaScript, React, Node.js",
#         resume_text="""
#         Name: John Doe
#         Skills: JavaScript, React, Node.js
#         Experience: 3 years
#         """
#     )
# )

# print(result)