from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import uvicorn

app = FastAPI()
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "result": None, "input_text": ""})


@app.post("/reverse", response_class=HTMLResponse)
async def reverse(request: Request, text: str = Form(...)):
    reversed_text = text[::-1]
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "result": reversed_text, "input_text": text},
    )


if __name__ == "__main__":
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
