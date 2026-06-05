# LLM Tabanlı Doktor Asistanı

Google Gemini 2.5 Flash modeli kullanılarak geliştirilmiş, sağlık soruları için kişiselleştirilmiş yanıtlar veren bir yapay zeka asistanı. İki farklı çalışma ortamı sunar: terminal ve REST API.

## Özellikler

- Kullanıcının adı, yaşı ve hasta geçmişine göre kişiselleştirilmiş yanıtlar
- Sohbet geçmişini hafızada tutarak bağlamlı diyalog
- Terminal üzerinden tek kullanıcılı kullanım
- FastAPI ile çok kullanıcılı web servisi

## Proje Yapısı

```
doctor-assistant-terminal.py   # Terminal tabanlı chatbot
doctor-assistant-api.py        # FastAPI web servisi
requirements.txt               # Bağımlılıklar
```

## Kurulum

```bash
python -m venv venv
venv\Scripts\activate        # Windows
pip install langchain-google-genai python-dotenv langchain langchain-core fastapi uvicorn
```

`.env` dosyası oluştur ve Google API anahtarını ekle:

```
GOOGLE_API_KEY=your_api_key_here
```

## Kullanım

### Terminal

```bash
python doctor-assistant-terminal.py
```

Başlatıldığında adınız, yaşınız ve hasta geçmişiniz sorulur. Çıkmak için `q` veya `quit` yazın.

### API

```bash
uvicorn doctor-assistant-api:app --reload
```

`POST /chat` endpointine istek gönder:

```json
{
  "name": "Ayşe",
  "age": 35,
  "message": "Baş ağrısı için ne yapmalıyım?"
}
```

Swagger arayüzü: `http://127.0.0.1:8000/docs`

## Teknolojiler

| Teknoloji | Versiyon | Kullanım |
|-----------|----------|----------|
| Google Gemini 2.5 Flash | - | LLM modeli |
| LangChain | 1.3.1 | LLM entegrasyonu |
| LangChain Core | 1.4.0 | Mesaj şemaları |
| FastAPI | 0.136.1 | Web servisi |
| Uvicorn | 0.47.0 | ASGI sunucusu |
