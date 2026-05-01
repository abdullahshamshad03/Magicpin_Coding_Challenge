import os
import json
from fastapi import FastAPI, Request
from langchain_google_genai import ChatGoogleGenerativeAI

app = FastAPI()

# Replace with your key
os.environ["GOOGLE_API_KEY"] = "AIzaSyAmqlVS3-dCDzlRf1JN-NicCLLvs1bhgiw"

# Using flash because it's fast (important for the challenge)
model = ChatGoogleGenerativeAI(model="gemini-1.5-flash")

# This stores the info magicpin sends us
storage = {}

@app.get("/v1/healthz")
def healthz():
    return {"status": "ok"}

@app.post("/v1/context")
async def receive_context(request: Request):
    data = await request.json()
    c_id = data.get("context_id", "default")
    storage[c_id] = data.get("payload", {})
    return {"accepted": True}

@app.post("/v1/reply")
async def give_reply(request: Request):
    data = await request.json()
    c_id = data.get("context_id", "default")
    
    merchant = storage.get(c_id, {})
    trigger = data.get("trigger", "a special update")
    
    prompt = f"""
You are Vera, an AI marketing assistant for magicpin merchants.
Your job is to send the merchant a smart, personalized, actionable message.

MERCHANT PROFILE:
- Name: {merchant.get('identity', {}).get('name', 'the business')}
- Owner: {merchant.get('identity', {}).get('owner_first_name', '')}
- City: {merchant.get('identity', {}).get('city', '')}
- Category: {merchant.get('category_slug', '')}

PERFORMANCE (last 30 days):
- Views: {merchant.get('performance', {}).get('views')}
- CTR: {merchant.get('performance', {}).get('ctr')}
- Calls: {merchant.get('performance', {}).get('calls')}
- Leads: {merchant.get('performance', {}).get('leads')}

KEY SIGNALS (act on these):
{merchant.get('signals', [])}

ACTIVE OFFERS:
{[o for o in merchant.get('offers', []) if o.get('status') == 'active']}

RECENT REVIEWS:
{merchant.get('review_themes', [])}

TRIGGER: {trigger}

INSTRUCTIONS:
- Address the owner by first name
- Reference 1-2 specific signals or data points
- Be concise, warm, and actionable
- Do NOT be generic

Return ONLY this JSON:
{{
  "message": "The message text here",
  "cta": "Button text",
  "rationale": "Why you wrote this based on the data"
}}
"""
    
    try:
        response = model.invoke(prompt)
        clean_content = response.content.replace("```json", "").replace("```", "").strip()
        return json.loads(clean_content)
    except:
        return {
            "message": "We have a special offer waiting for you! Visit us today.",
            "cta": "Check Offer",
            "rationale": "Fallback message used."
        }