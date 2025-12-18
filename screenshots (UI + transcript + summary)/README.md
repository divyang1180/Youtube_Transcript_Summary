# 🎥 YouTube → Transcript → AI Summary

A small full-stack app that:

1. Takes a **YouTube URL**
2. **Downloads audio** using `yt-dlp`
3. Generates a **transcript** with `faster-whisper`
4. Shows **clickable timestamp segments**
5. Fetches **video title & thumbnail**
6. Uses **Gemini** to generate an **AI summary**

Built with **FastAPI + vanilla JS** and runs locally on your machine.

---

## ✨ Features

- 🎬 **Paste any YouTube link** (video or Shorts)
- 🎧 Audio is automatically **downloaded with `yt-dlp`**
- 🧠 **Transcription** using `faster-whisper` (`small` model, CPU-friendly)
- ⏱ **Clickable timestamps** – each transcript line has a time chip that opens YouTube at that exact moment
- 🖼 **Video meta info** – title + thumbnail preview
- 🤖 **AI summary** using **Google Gemini**
- 🧴 Clean, **light UI** in a single HTML page
- ⚡ FastAPI backend with `/get_transcript` & `/get_summary` APIs

---

## 🧱 Tech Stack

**Backend**

- Python 3.10+
- [FastAPI](https://fastapi.tiangolo.com/)
- [Uvicorn](https://www.uvicorn.org/)
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) – YouTube download
- [faster-whisper](https://github.com/SYSTRAN/faster-whisper) – speech to text
- [google-generativeai](https://github.com/google-gemini/generative-ai-python) – Gemini API

**Frontend**

- Plain HTML + CSS + vanilla JavaScript
- Served directly from FastAPI using `HTMLResponse`

---

## 📁 Project Structure

Example layout (you can adjust):

```bash
Youtube_Transcript_Summary/
├─ backend/
│  ├─ app.py              # FastAPI app (UI + API routes)
│  ├─ downloader.py       # yt-dlp logic (download audio + fetch title/thumbnail)
│  ├─ transcript.py       # faster-whisper transcription + segments
│  ├─ summary.py          # Gemini AI summary logic
│  ├─ requirements.txt    # Python dependencies
│        
└─ README.md 
