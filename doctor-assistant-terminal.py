"""
Problem tanımı:
 -Akıllı doktor asistanı: Kullanıcının sağlıkla ilgili sorularını anlayan ve yanıtlayan bir LLM tabanlı doktor asistanı (chatbot)
 -LLM: Google Gemini API
 -Kişiselleştirme: Kullanıcının adını ve yaşını bilerek cevap verecek
 Hafıza: Mesaj geçmişini hatırlayarak diyaloğu ona göre sürdürmeli

Çalışma ortamı:
 - ilk olarak terminal ortamı : doctor_asistant_terminal.py
 - fastapi ile web servisi : doctor_asistant_api.py

Veri Seti:
 - Prompt engineering 

Model: 
 -Google gemini 2.5 flash
 -API üzerinden iletişim ve gerçek zamanlı sağlık önerileri

Kütüphaneler:
 -langchain
 -fastapi
 -uvicorn

Kurulumlar:
pip install langchain-google-genai python-dotenv langchain fastapi uvicorn  


"""
# gerekli kütüphanelerin içeriye aktarılması
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage  # mesaj tipleri

# ortam değişkenlerini yükle (api key yükle)
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
   raise ValueError("Google api key bulunamadı.")

# llm tanımla
llm = ChatGoogleGenerativeAI(
   model="gemini-2.5-flash",
   temperature=0.7,  # cevap çeşitliliği (0: garantici, 1: yaratıcı)
   google_api_key=api_key
)

# kullanıcı bilgileri tanımla (kişiselleştirme)
name = input("Adınız: ")
age = input("Yaşınız: ")
history = input("Hasta geçmişi: ")

# sistem promptu — hafızanın ilk mesajı
intro = (
   f"Sen bir doktor asistanısın. Hasta {name}, {age} yaşında. Hasta geçmişi: {history}. "
   "Sağlık sorunları hakkında konuşmak istiyor. "
   "Yaşına uygun, dikkatli ve nazik tavsiyeler ver. İsmiyle hitap et. Maksimum 3-5 cümle ile cevap ver."
)

# hafıza: mesaj listesi (SystemMessage geçmişi taşır)
messages = [SystemMessage(content=intro)]

print("Merhaba, ben bir doktor asistanıyım. Nasıl yardımcı olabilirim?")

# chatbot diyalog döngüsü
while True:
   user_msg = input(f"{name}: ")

   if user_msg.lower() in ["quit", "q"]:
      print("Sana yardımcı olabildiğime sevindim. Görüşmek üzere.")
      break

   # kullanıcı mesajını hafızaya ekle
   messages.append(HumanMessage(content=user_msg))

   # llm'e tüm geçmişi gönder ve cevap al
   response = llm.invoke(messages)

   # asistan cevabını hafızaya ekle (bir sonraki turda bağlam olarak gidecek)
   messages.append(AIMessage(content=response.content))

   print(f"Doktor Asistanı: {response.content}")
