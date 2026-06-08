import boto3

from fastapi import FastAPI, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from config.settings import S3_BUCKET_NAME
from services.s3_manager import s3_client
from graph.workflow import graph

app = FastAPI()

# Static Files
app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

# Templates
templates = Jinja2Templates(
    directory="templates"
)

# Home Page
@app.get("/")
async def home(request: Request):

    return templates.TemplateResponse(
        name="index.html",
        request=request,
        context={}
    )

# Chat Endpoint
@app.post("/chat")
async def chat(data: dict):

    result = graph.invoke(
        {
            "question": data["question"]
        }
    )

    return {
        "answer": result["answer"],
        "citations": result["citations"]
    }

# Open Original PDF
@app.get("/document/{file_name}")
def open_document(file_name: str):

    url = s3_client.generate_presigned_url(
        "get_object",
        Params={
            "Bucket": S3_BUCKET_NAME,
            "Key": file_name
        },
        ExpiresIn=3600
    )

    return RedirectResponse(url)
