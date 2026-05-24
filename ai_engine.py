import cohere
import os


co = cohere.Client(os.getenv("COHERE_API_KEY"))
# -------------------------
# MESSAGE CLASSIFIER
# -------------------------

def classify_message(message):

    # SHORT MEDICAL WORDS (medicine related, give short answer)
    medicine_keywords = ["medicine", "tablet", "dose"]

    # FULL MEDICAL (give long daily plan)
    medical_keywords = [
        "pain", "fever", "cough", "cold", "treatment",
        "doctor", "bp", "sugar", "injury", "symptom",
        "health", "ill"
    ]

    msg = message.lower()

    # medicine words → short
    for w in medicine_keywords:
        if w in msg:
            return "medical_short"

    # full medical → long plan
    for w in medical_keywords:
        if w in msg:
            return "medical_plan"

    # else normal
    return "normal"


# -------------------------
# AI RESPONSE GENERATOR
# -------------------------

def generate_ai(message, mode):

    # ---------------------- SHORT REPLY MODES ----------------------
    if mode in ["normal", "medical_short"]:
        prompt = (
            "You are a friendly Indian chatbot. "
            "Reply in 1–2 lines only. Keep it simple and helpful.\n"
            f"User: {message}"
        )

    # ---------------------- FULL MEDICAL PLAN ----------------------
    else:
        prompt = (
            "SYSTEM: You are a personal health and habit coach AI.\n"
            "Give a structured daily plan.\n"
            "- Use bullet points\n"
            "- Each point on a new line\n"
            "- Beginner-friendly\n"
            "- Indian lifestyle examples\n\n"
            f"User: {message}\n"
            "Generate the plan."
        )

    response = co.chat(
        model="command-a-03-2025",
        message=prompt,
        temperature=0.4
    )

    return response.text.strip()
