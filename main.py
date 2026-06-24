from fastapi import FastAPI
from api.v1.router import router_api


def create_app() -> FastAPI:
    app = FastAPI(title="Interview Backend APP", version="1.0.0")
    app.include_router(router_api, prefix="/api/v1")

    @app.get("/health", tags=["Health"])
    async def health_check()-> dict[str, str]:
        """
        Health check endpoint to verify if the application is running.
        """
        return {"status": "ok"}


    return app

app=create_app()