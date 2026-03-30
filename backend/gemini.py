import os
import httpx
from dotenv import load_dotenv

load_dotenv()

async def chat_with_gemini(prompt: str, context: str, model_name: str = "gemini-flash-latest", api_key: str = None) -> str:
    """
    Sends a custom user prompt to Gemini REST API, completely isolating user API Keys.
    """
    key = api_key if api_key else os.getenv("GEMINI_API_KEY")
    if not key:
        return "Lỗi: Vui lòng cấu hình Gemini API Key trong ⚙ Cài đặt."
        
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={key}"
    
    if context.strip():
        full_prompt = f"""Bạn là một trợ lý AI hữu ích làm việc dựa trên tài liệu. Dưới đây là nội dung tài liệu ngữ cảnh được cung cấp:
--- BẮT ĐẦU NGỮ CẢNH ---
{context}
--- KẾT THÚC NGỮ CẢNH ---

Dựa trên tài liệu trên (và kiến thức của bạn nếu nội dung tài liệu không đủ hoặc yêu cầu kiến thức chung), hãy trả lời yêu cầu sau của người dùng bằng tiếng Việt, trình bày markdown rõ ràng dễ hiểu.
Yêu cầu của người dùng: {prompt}"""
    else:
        full_prompt = f"Bạn là trợ lý AI. Trình bày bằng tiếng Việt, dạng markdown rõ ràng.\nYêu cầu: {prompt}"
        
    payload = {
        "contents": [{"parts": [{"text": full_prompt}]}]
    }
    
    try:
        async with httpx.AsyncClient() as client:
            resp = await client.post(url, json=payload, timeout=60.0)
            if resp.status_code == 200:
                data = resp.json()
                return data['candidates'][0]['content']['parts'][0]['text']
            elif resp.status_code == 429:
                return "Lỗi 429: API Key của bạn bị giới hạn (Hết Quota cấp phát cho model này). Vui lòng cấu hình Key mới hoặc đổi sang mô hình khác (Ví dụ: ChatGPT hoặc Gemini Flash)."
            elif resp.status_code == 400:
                return "Lỗi 400: API Key không đúng định dạng hoặc Key bị vô hiệu hóa."
            else:
                return f"Lỗi gọi API: {resp.text}"
    except Exception as e:
        return f"Lỗi kết nối Gemini: {str(e)}"
