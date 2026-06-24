from fastapi import APIRouter,Form, UploadFile,File
from utill.file_utill import validate_file, extract_text_from_pdf
from services.ai_services import generate_question_intro

router = APIRouter()

@router.post("/questions", tags=["Interview"])
async def get_questions(
    job_role: str = Form(..., description="The role for which the interview questions are being requested."),
    job_description: str = Form(..., description="A brief description of the job role."),
    resume: UploadFile = File(..., description="A summary of the candidate's resume.")
):
    """
    Endpoint to retrieve a list of interview questions.
    """
    print(f"Job Role: {job_role} JOB Description: {job_description} Resume: {resume.filename}")
    # Validate the uploaded file
    validate_file(resume)

    # Extract text from the uploaded file
    resume_text = extract_text_from_pdf(resume)
    # print(f"Extracted Resume Text: {resume_text}")

    result = await generate_question_intro(job_role, job_description, resume_text)
    print(f"Result from AI Service: {result}")
    return {"result": result}