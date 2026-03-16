from fastapi import FastAPI

app = FastAPI()

@app.post("/analyze")
def analyze(data: dict):

    text = data["text"]

    if "피곤" in text:
        emotion = "negative"
    else:
        emotion = "positive"

    return {
        "emotion": emotion,
        "comment": "오늘 하루 수고했어요"
    }