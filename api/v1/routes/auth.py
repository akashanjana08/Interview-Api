from fastapi import APIRouter

authrouter = APIRouter()

@authrouter.get("/login", tags=["Authentication"])
async def login() -> dict[str, str]:
    """
    Endpoint to log in a user.
    """
    return {"message": "User logged in successfully"}