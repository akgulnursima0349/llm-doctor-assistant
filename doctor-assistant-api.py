"""
Fast API ile doktor asistanını bir web servise çevir.
Her kullanıcı için ayrı bir sohbet geçmişi(memory) tut.

"""

# gerekli kütüphaneleri import edelim 
import os
from typing import Dict 

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage  # sohbet geçmişi



# ortam değişkenini yükle 
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("Google api key bulunamadı.")


# fast api uygulaması başlat 
app= FastAPI(title= "Gemini 2.5 Doktor Asistanı API ")

# llm tanımla 
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7,  
)


# her kullanıcı için mesaj geçmişi (ad -> mesaj listesi)
user_sessions: Dict[str, list] = {}


# istek ve yanıt şemaları oluştur
class ChatRequest(BaseModel):  # kullanıcının gönderdiği mesaj
    name: str
    age: int
    message: str

class ChatResponse(BaseModel):  # modelin döndürdüğü yanıt
    response: str


# sohbet endpointi oluştur
@app.post("/chat", response_model=ChatResponse)
async def chat_with_doctor(request: ChatRequest):
    try:
        # kullanıcıya özel geçmiş yoksa oluştur (ilk mesajda sistem promptu ekle)
        if request.name not in user_sessions:
            intro = (
                f"Sen bir doktor asistanısın. Hasta {request.name}, {request.age} yaşında. "
                "Sağlık sorunları hakkında konuşmak istiyor. "
                "Yaşına uygun, dikkatli ve nazik tavsiyeler ver. İsmiyle hitap et."
            )
            user_sessions[request.name] = [SystemMessage(content=intro)]

        messages = user_sessions[request.name]

        # kullanıcı mesajını geçmişe ekle
        messages.append(HumanMessage(content=request.message))

        # modelden yanıt al
        response = llm.invoke(messages)

        # asistan cevabını geçmişe ekle (bir sonraki turda bağlam olarak gidecek)
        messages.append(AIMessage(content=response.content))

        # terminale geçmişi yazdır
        print(f"Memory for {request.name}:")
        for idx, m in enumerate(messages, start=1):
            print(f"{idx:02d}. {type(m).__name__.upper()}: {m.content}")
        print("-" * 55)

        # api yanıtını return et
        return ChatResponse(response=response.content)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    



        


        



    

