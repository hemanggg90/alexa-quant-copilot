from fastapi import FastAPI, Request
import requests

app = FastAPI()

def build_response(text):
    return {
        "version": "1.0",
        "response": {
            "outputSpeech": {
                "type": "PlainText",
                "text": text
            },
            "shouldEndSession": False
        }
    }

@app.post("/alexa")
async def alexa_webhook(request: Request):
    data = await request.json()

    intent = data["request"].get("intent", {}).get("name")

    if intent == "GetStockIntent":
        stock = data["request"]["intent"]["slots"]["stock"]["value"]

        # Dummy response (replace later with real API)
        text = f"{stock} is looking stable today with moderate movement."

    elif intent == "BuySellIntent":
        stock = data["request"]["intent"]["slots"]["stock"]["value"]

        text = f"{stock} shows neutral trend. Be cautious before investing."

    elif intent == "MarketMoodIntent":
        text = "The market is slightly bullish today with banking stocks leading."

    else:
        text = "Sorry, I didn’t understand that."

    return build_response(text)