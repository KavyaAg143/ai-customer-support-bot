from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from transformers import pipeline
import uuid
from database import init_db, save_message, get_session_history


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


init_db()
generator = pipeline("text-generation", model="microsoft/DialoGPT-small")


class ChatRequest(BaseModel):
    query: str
    session_id: str | None = None


@app.get("/")
def root():
    return {"message": "Backend OK ✅"}


@app.post("/chat")
def chat(req: ChatRequest):
    user_query = req.query.lower()
    session_id = req.session_id or str(uuid.uuid4())

    # saving user msg first
    save_message(session_id, "user", user_query)
    memory = get_session_history(session_id)

    faqs = {
    "cancel my order": "Orders can be cancelled within 24 hours of purchase.",
    "track my order": "You can track your order from the 'My Orders' section using your order ID.",
    "refund": "Refunds are processed within 5–7 business days after approval.",
    "return": "Returns are accepted within 10 days if the item is unused and in original packaging.",
    "replace": "You can request a replacement for defective or damaged items under the 'My Orders' section.",
    "payment": "If your payment failed, please check with your bank or retry using another payment method.",
    "delivery": "Deliveries usually take 3–5 business days. Please allow extra time during peak seasons.",
    "offer": "You can view all current offers and discounts on our website's 'Deals & Offers' page.",
    "account": "If you forgot your password, click 'Forgot Password' on the login page to reset it.",
    "product availability": "Please specify the product name or ID so I can check its availability for you.",
    "feedback": "Thank you for your feedback! We truly appreciate your input to improve our services.",
    "shipping": "Shipping is free for orders above ₹499. For smaller orders, a ₹40 delivery fee applies.",
    "store timing": "Our physical stores are open from 10 AM to 8 PM, Monday through Saturday.",
    "contact": "You can contact us anytime at support@aibot.com or call our toll-free number 1800-000-000.",
    "help": "Sure! Let me connect you to a human support agent... 👩‍💼",
    "privacy policy": "We take your privacy seriously. Your data is encrypted and never shared with third parties.",
    "warranty": "All electronic items come with a 1-year manufacturer warranty unless mentioned otherwise.",
    "membership": "Our loyalty membership gives you early access to sales and exclusive discounts.",
    "order confirmation": "Once your order is placed, you’ll receive an email and SMS confirmation instantly.",
    "invoice": "You can download your invoice anytime from the 'My Orders' page under order details.",
    "address change": "You can update your delivery address before dispatch from your account settings.",
    "customer support": "Our customer support is available 24×7 via chat, call, or email.",
    "emi": "EMI options are available on select products. You can check eligibility at checkout.",
    "gst": "Yes, we provide GST invoices for all eligible purchases. Please enter your GST details during checkout."
}


    reply = None
    for k, v in faqs.items():
        if k in user_query:
            reply = v
            break

    if not reply and ("previous" in user_query or "what did i ask" in user_query):
        past = [m["content"] for m in memory if m["role"] == "user"]
        if len(past) >= 2:
            reply = f"You previously asked about '{past[-2]}'."
        else:
            reply = "You haven't asked anything yet."

    if not reply:
        prompt = f"Customer: {user_query}\nAgent:"
        gen = generator(prompt, max_length=80, num_return_sequences=1,
                        do_sample=True, temperature=0.7, pad_token_id=50256)
        llm_reply = gen[0]["generated_text"]
        reply = llm_reply.split("Agent:")[-1].strip() if "Agent:" in llm_reply else llm_reply.strip()
        if len(reply) < 10:
            reply = "I'm here to help you with your order, delivery, or account information."

    save_message(session_id, "assistant", reply)
    return {"reply": reply, "session_id": session_id, "memory": memory}


