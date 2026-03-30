import openai
from openai import AsyncOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

async def chat_with_openai(prompt: str, context: str, model_name: str = "gpt-3.5-turbo", api_key: str = None) -> str:
    """
    Sends a prompt and document context to OpenAI ChatGPT APIs.
    """
    key = api_key if api_key else os.getenv("OPENAI_API_KEY")
    if not key:
        return "Lỗi: Vui lòng cấu hình OpenAI API Key trong ⚙ Cài đặt."
        
    client = AsyncOpenAI(api_key=key)
    try:
        messages = []
        
        if context.strip():
            system_msg = "Bạn là một trợ lý AI hữu ích làm việc dựa trên tài liệu được cung cấp. Hãy trả lời câu hỏi của người dùng bằng tiếng Việt, trình bày dạng Markdown rõ ràng dễ hiểu."
            user_msg = f"""--- BẮT ĐẦU NGỮ CẢNH ---
{context}
--- KẾT THÚC NGỮ CẢNH ---

Dựa trên tài liệu ngữ cảnh trên, hãy thực hiện yêu cầu sau:
{prompt}"""
        else:
            system_msg = "Bạn là trợ lý AI thông minh. Trả lời bằng tiếng Việt, trình bày dạng Markdown."
            user_msg = prompt
            
        messages.append({"role": "system", "content": system_msg})
        messages.append({"role": "user", "content": user_msg})
        
        response = await client.chat.completions.create(
            model=model_name,
            messages=messages,
        )
        return response.choices[0].message.content
        
    except openai.RateLimitError:
        return "Lỗi OpenAI API: Dịch vụ quá tải hoặc tài khoản hết tiền/quá giới hạn Token (Rate Limit)."
    except openai.AuthenticationError:
        return "Lỗi OpenAI API: API Key bị sai hoặc chưa được cấp quyền truy cập."
    except Exception as e:
        return f"Lỗi không xác định khi gọi OpenAI API: {str(e)}"
