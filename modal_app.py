from fastapi import FastAPI

try:
    import modal
except ImportError:
    modal = None


if modal is not None:
    modal_app = modal.App("tagwuid-ai")
    image = modal.Image.debian_slim(python_version="3.12").pip_install_from_requirements(
        "requirements.txt"
    )

    @modal_app.function(image=image, cpu=1)
    @modal.asgi_app()
    def serve() -> FastAPI:
        from app.main import app

        return app
