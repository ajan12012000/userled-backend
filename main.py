from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
import json, time

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://userled-demo.vercel.app"],
    allow_methods=["GET"],
    allow_headers=["*"],
)


def scrape_and_stream(source: str, target: str):
    # 1) Source scrape + summary
    summary_src = f"Summary of {source}"  # replace with your LangGraph call
    yield f"event: sourceSummary\ndata: {json.dumps({'summary': summary_src})}\n\n"

    # simulate delay
    time.sleep(1)

    # 2) Target scrape + summary
    summary_tgt = f"Summary of {target}"
    yield f"event: targetSummary\ndata: {json.dumps({'summary': summary_tgt})}\n\n"

    time.sleep(1)

    # 3) Emails scrape
    emails = [f"contact@{source}", f"info@{target}"]
    yield f"event: emails\ndata: {json.dumps({'emails': emails})}\n\n"

@app.get("/stream-scrape")
async def stream_scrape(request: Request, source: str, target: str):
    return StreamingResponse(
        scrape_and_stream(source, target),
        media_type="text/event-stream",
    )
