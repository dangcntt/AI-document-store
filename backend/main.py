import os
from fastapi import FastAPI, File, UploadFile, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from database import documents_collection
from document_processor import extract_text_from_pdf, extract_text_from_excel
from gemini import chat_with_gemini
from openai_api import chat_with_openai
from dotenv import load_dotenv
import uvicorn
import hashlib
from datetime import datetime
from bson import ObjectId
from auth import router as auth_router, get_current_user
from pydantic import BaseModel
from typing import List, Optional

load_dotenv()

app = FastAPI(title="AI Document Store Backend - Chatbot Mode")

# Router Auth
app.include_router(auth_router, prefix="/auth", tags=["auth"])

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"status": "ok", "message": "Backend is running!"}

@app.post("/upload")
async def upload_file(file: UploadFile = File(...), current_user: dict = Depends(get_current_user)):
    content = await file.read()
    file_hash = hashlib.sha256(content).hexdigest()
    
    existing_doc = await documents_collection.find_one({"file_hash": file_hash, "owner_id": current_user["_id"]})
    if existing_doc:
        return {
            "status": "success", 
            "message": "File đã tồn tại", 
            "doc_id": str(existing_doc["_id"])
        }
        
    file_ext = file.filename.split(".")[-1].lower()
    text = ""
    if file_ext == "pdf":
        text = extract_text_from_pdf(content)
    elif file_ext in ["xls", "xlsx"]:
        text = extract_text_from_excel(content)
    else:
        raise HTTPException(status_code=400, detail="Chỉ hỗ trợ file PDF và Excel")
        
    doc_data = {
        "filename": file.filename,
        "file_hash": file_hash,
        "raw_text": text,
        "owner_id": current_user["_id"],
        "upload_time": datetime.utcnow()
    }
    result = await documents_collection.insert_one(doc_data)
    
    return {
        "status": "success",
        "message": "Upload file thành công",
        "doc_id": str(result.inserted_id)
    }

@app.get("/documents")
async def get_documents(current_user: dict = Depends(get_current_user)):
    cursor = documents_collection.find({"owner_id": current_user["_id"]}).sort("upload_time", -1)
    docs = await cursor.to_list(length=100)
    
    result = []
    for doc in docs:
        result.append({
            "id": str(doc["_id"]),
            "filename": doc["filename"],
            "upload_time": doc.get("upload_time", datetime.utcnow())
        })
    return result

@app.delete("/documents/{doc_id}")
async def delete_document(doc_id: str, current_user: dict = Depends(get_current_user)):
    try:
        obj_id = ObjectId(doc_id)
    except:
        raise HTTPException(status_code=400, detail="ID không hợp lệ")
        
    result = await documents_collection.delete_one({"_id": obj_id, "owner_id": current_user["_id"]})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Không tìm thấy file")
        
    return {"status": "success", "message": "Đã xóa file"}

class ChatRequest(BaseModel):
    prompt: str
    document_ids: List[str]
    model_id: Optional[str] = "gemini-flash-latest"

@app.post("/chat")
async def chat_api(request: ChatRequest, current_user: dict = Depends(get_current_user)):
    context_texts = []
    for doc_id in request.document_ids:
        try:
            obj_id = ObjectId(doc_id)
            doc = await documents_collection.find_one({"_id": obj_id, "owner_id": current_user["_id"]})
            if doc:
                context_texts.append(f"--- Nội dung file {doc['filename']} ---\n{doc.get('raw_text', '')}")
        except:
            pass # Ignore invalid IDs
            
    combined_context = "\n\n".join(context_texts)
    
    user_gemini_key = current_user.get("gemini_api_key")
    user_openai_key = current_user.get("openai_api_key")
    
    # Route dựa trên model_id
    if request.model_id in ["gpt-3.5-turbo", "gpt-4o"]:
        answer = await chat_with_openai(request.prompt, combined_context, request.model_id, api_key=user_openai_key)
    else:
        target_model = request.model_id if request.model_id else "gemini-flash-latest"
        answer = await chat_with_gemini(request.prompt, combined_context, target_model, api_key=user_gemini_key)
    
    return {"status": "success", "answer": answer}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
