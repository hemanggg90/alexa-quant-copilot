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
    try:
        data = await request.json()
    except:
        return build_response("Invalid request")

    request_type = data.get("request", {}).get("type")

    # When user says: "Alexa open quant copilot"
    if request_type == "LaunchRequest":
        return build_response("Welcome to Quant Copilot. Ask me about any stock.")

    intent = data.get("request", {}).get("intent", {}).get("name")

    if intent == "GetStockIntent":
        stock = data["request"]["intent"]["slots"]["stock"]["value"]
        text = f"{stock} is looking stable today."

    elif intent == "BuySellIntent":
        stock = data["request"]["intent"]["slots"]["stock"]["value"]
        text = f"{stock} shows neutral trend."

    elif intent == "MarketMoodIntent":
        text = "The market is slightly bullish today."

    else:
        text = "Sorry, I didn’t understand that."

    return build_response(text)