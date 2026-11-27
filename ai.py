import os

MODEL = "gemini-3.5-flash-lite"


def ai_javob(savol):
    kalit = os.getenv("GEMINI_API_KEY")
    if not kalit:
        return "AI hali ulanmagan: .env fayliga GEMINI_API_KEY yozing."
    try:
        from google import genai
        mijoz = genai.Client(api_key=kalit)
        javob = mijoz.models.generate_content(
            model=MODEL,
            contents="Sen Python o'qituvchisisan. O'zbek tilida qisqa "
                     f"javob ber. Savol: {savol[:500]}",
        )
        return javob.text or "AI bo'sh javob qaytardi."
    except Exception as xato:
        print("AI xatosi:", xato)
        return "AI hozir javob bera olmadi. Birozdan keyin urinib ko'ring."
