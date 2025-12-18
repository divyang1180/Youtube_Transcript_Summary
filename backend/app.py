from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel

from downloader import download_audio
from transcript import generate_transcript
from summary import make_summary

app = FastAPI()


@app.get("/", response_class=HTMLResponse)
async def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>YouTube → Transcript → AI Summary</title>
        <meta charset="UTF-8" />
        <style>
            * {
                box-sizing: border-box;
            }

            body {
                font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
                background: linear-gradient(135deg, #eef2ff, #f9fafb);
                color: #111827;
                margin: 0;
                padding: 0;
            }

            .page-wrapper {
                min-height: 100vh;
                display: flex;
                align-items: flex-start;
                justify-content: center;
                padding: 32px 16px;
            }

            .container {
                width: 100%;
                max-width: 980px;
                background: #ffffff;
                padding: 28px 32px 32px;
                border-radius: 18px;
                box-shadow:
                    0 10px 30px rgba(15, 23, 42, 0.08),
                    0 2px 6px rgba(15, 23, 42, 0.04);
                border: 1px solid #e5e7eb;
            }

            .header {
                display: flex;
                align-items: center;
                justify-content: space-between;
                gap: 16px;
                margin-bottom: 18px;
            }

            .title-group h1 {
                margin: 0;
                font-size: 1.6rem;
                display: flex;
                align-items: center;
                gap: 8px;
                color: #1d4ed8;
            }

            .title-group p {
                margin: 4px 0 0;
                color: #4b5563;
                font-size: 0.95rem;
            }

            .badge {
                font-size: 0.75rem;
                padding: 6px 10px;
                border-radius: 999px;
                background: #eff6ff;
                color: #1d4ed8;
                border: 1px solid #bfdbfe;
                font-weight: 500;
                white-space: nowrap;
            }

            h2 {
                margin: 0 0 8px;
                font-size: 1.1rem;
                color: #111827;
            }

            label {
                font-weight: 600;
                font-size: 0.95rem;
                color: #111827;
            }

            input[type="text"] {
                width: 100%;
                padding: 10px 12px;
                margin-top: 6px;
                margin-bottom: 12px;
                border-radius: 10px;
                border: 1px solid #d1d5db;
                background: #f9fafb;
                color: #111827;
                font-size: 0.95rem;
                transition: border-color 0.18s ease, box-shadow 0.18s ease, background 0.18s ease;
            }

            input[type="text"]::placeholder {
                color: #9ca3af;
            }

            input[type="text"]:focus {
                outline: none;
                border-color: #2563eb;
                background: #ffffff;
                box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.15);
            }

            .button-row {
                display: flex;
                flex-wrap: wrap;
                gap: 8px;
                margin-top: 4px;
                align-items: center;
            }

            button {
                padding: 10px 16px;
                border-radius: 999px;
                border: none;
                cursor: pointer;
                font-weight: 600;
                font-size: 0.9rem;
                display: inline-flex;
                align-items: center;
                gap: 6px;
                transition: transform 0.12s ease, box-shadow 0.12s ease, background 0.12s ease, opacity 0.12s ease;
            }

            .btn-primary {
                background: linear-gradient(135deg, #2563eb, #1d4ed8);
                color: #ffffff;
                box-shadow: 0 6px 14px rgba(37, 99, 235, 0.35);
            }

            .btn-primary:hover:not(:disabled) {
                transform: translateY(-1px);
                box-shadow: 0 8px 18px rgba(37, 99, 235, 0.4);
            }

            .btn-secondary {
                background-color: #e5e7eb;
                color: #111827;
            }

            .btn-secondary:hover:not(:disabled) {
                background-color: #d1d5db;
            }

            .btn-primary:disabled,
            .btn-secondary:disabled {
                opacity: 0.6;
                cursor: not-allowed;
                box-shadow: none;
                transform: none;
            }

            .section {
                margin-top: 22px;
            }

            .section-header {
                display: flex;
                align-items: center;
                justify-content: space-between;
                gap: 8px;
                margin-bottom: 6px;
            }

            .tag {
                font-size: 0.75rem;
                padding: 3px 8px;
                border-radius: 999px;
                background: #f3f4f6;
                color: #4b5563;
            }

            .box {
                background: #f9fafb;
                border-radius: 12px;
                border: 1px solid #e5e7eb;
                padding: 12px 14px;
                white-space: pre-wrap;
                max-height: 320px;
                overflow-y: auto;
                font-size: 0.9rem;
                line-height: 1.5;
            }

            .status {
                margin-top: 6px;
                font-size: 0.8rem;
                color: #2563eb;
                display: flex;
                align-items: center;
                gap: 6px;
            }

            .status::before {
                content: "";
                width: 8px;
                height: 8px;
                border-radius: 999px;
                background-color: #2563eb;
            }

            .status.error {
                color: #b91c1c;
            }

            .status.error::before {
                background-color: #dc2626;
            }

            .summary-block h3 {
                margin: 4px 0 4px;
                font-size: 0.95rem;
                color: #1d4ed8;
            }

            .summary-block ul {
                padding-left: 20px;
                margin: 4px 0 0;
            }

            .summary-block p {
                margin: 4px 0 0;
                color: #374151;
            }

            #summaryBox {
                display: grid;
                gap: 8px;
            }

            /* Video info styles */
            .video-info {
                display: flex;
                gap: 16px;
                align-items: center;
                margin-top: 10px;
            }

            .video-thumb-wrapper {
                width: 150px;
                flex-shrink: 0;
                border-radius: 12px;
                overflow: hidden;
                border: 1px solid #e5e7eb;
                background: #f3f4f6;
            }

            .video-thumb-wrapper img {
                width: 100%;
                height: auto;
                display: block;
            }

            .video-meta {
                display: flex;
                flex-direction: column;
                gap: 6px;
            }

            .video-title {
                font-weight: 600;
                font-size: 1rem;
                color: #111827;
            }

            .video-url-preview {
                font-size: 0.8rem;
                color: #6b7280;
                word-break: break-all;
            }

            /* Transcript segments with timestamps */
            .segment {
                display: flex;
                align-items: flex-start;
                gap: 8px;
                padding: 6px 4px;
                border-bottom: 1px dashed #e5e7eb;
            }

            .segment:last-child {
                border-bottom: none;
            }

            .timestamp-btn {
                padding: 4px 8px;
                border-radius: 999px;
                border: 1px solid #d1d5db;
                background: #ffffff;
                font-size: 0.75rem;
                cursor: pointer;
                flex-shrink: 0;
                transition: background 0.12s ease, border-color 0.12s ease, transform 0.1s ease;
            }

            .timestamp-btn:hover {
                background: #eff6ff;
                border-color: #2563eb;
                transform: translateY(-1px);
            }

            .segment-text {
                font-size: 0.88rem;
                color: #374151;
            }

            @media (max-width: 640px) {
                .container {
                    padding: 20px 16px 22px;
                    border-radius: 14px;
                }
                .header {
                    flex-direction: column;
                    align-items: flex-start;
                }
                .video-info {
                    flex-direction: column;
                    align-items: flex-start;
                }
                .video-thumb-wrapper {
                    width: 100%;
                    max-width: 260px;
                }
            }
        </style>
    </head>
    <body>
        <div class="page-wrapper">
            <div class="container">
                <div class="header">
                    <div class="title-group">
                        <h1>🎥 YouTube → Transcript → AI Summary</h1>
                        <p>Paste a YouTube URL, auto-generate the transcript, then let AI summarize it for you.</p>
                    </div>
                    <span class="badge">✨ Powered by AI</span>
                </div>

                <div class="section">
                    <label for="ytUrl">YouTube Video URL</label>
                    <input id="ytUrl" type="text" placeholder="https://www.youtube.com/watch?v=..." />
                    <div class="button-row">
                        <button class="btn-primary" id="btnTranscript" onclick="getTranscript()">
                            ⬇️ Extract Transcript
                        </button>
                        <button class="btn-secondary" id="btnSummary" onclick="getSummary()" disabled>
                            🤖 Generate Summary
                        </button>
                        <div id="status" class="status"></div>
                    </div>

                    <!-- Video title & thumbnail -->
                    <div class="video-info" id="videoInfo" style="display:none;">
                        <div class="video-thumb-wrapper">
                            <img id="videoThumbnail" alt="Video thumbnail" />
                        </div>
                        <div class="video-meta">
                            <div class="video-title" id="videoTitle"></div>
                            <div class="video-url-preview" id="videoUrlPreview"></div>
                        </div>
                    </div>
                </div>

                <div class="section">
                    <div class="section-header">
                        <h2>📝 Transcript</h2>
                        <span class="tag">Raw speech → text with timestamps</span>
                    </div>
                    <div id="transcriptBox" class="box">Transcript will appear here...</div>
                </div>

                <div class="section">
                    <div class="section-header">
                        <h2>🤖 AI Summary</h2>
                        <span class="tag">Condensed insights</span>
                    </div>
                    <div id="summaryBox" class="box">
                        <div class="summary-block" id="summaryParagraph"></div>
                        <div class="summary-block" id="summaryBullets"></div>
                        <div class="summary-block" id="summaryInsights"></div>
                    </div>
                </div>
            </div>
        </div>

        <script>
            // store the current video URL globally so timestamps can open it
            window.currentVideoUrl = "";

            function formatTime(seconds) {
                seconds = Math.floor(seconds || 0);
                const h = Math.floor(seconds / 3600);
                const m = Math.floor((seconds % 3600) / 60);
                const s = seconds % 60;

                const mm = m.toString().padStart(2, "0");
                const ss = s.toString().padStart(2, "0");

                if (h > 0) {
                    const hh = h.toString().padStart(2, "0");
                    return `${hh}:${mm}:${ss}`;
                }
                return `${mm}:${ss}`;
            }

            function openAt(seconds) {
                const baseUrl = window.currentVideoUrl;
                if (!baseUrl) return;

                const hasQuery = baseUrl.includes("?");
                const sep = hasQuery ? "&" : "?";
                const target = baseUrl + sep + "t=" + Math.floor(seconds) + "s";
                window.open(target, "_blank");
            }

            function escapeHtml(str) {
                if (!str) return "";
                return str
                    .replace(/&/g, "&amp;")
                    .replace(/</g, "&lt;")
                    .replace(/>/g, "&gt;")
                    .replace(/"/g, "&quot;")
                    .replace(/'/g, "&#039;");
            }

            async function getTranscript() {
                const urlInput = document.getElementById("ytUrl");
                const url = urlInput.value.trim();
                const statusEl = document.getElementById("status");
                const transcriptBox = document.getElementById("transcriptBox");
                const btnTranscript = document.getElementById("btnTranscript");
                const btnSummary = document.getElementById("btnSummary");
                const videoInfo = document.getElementById("videoInfo");
                const videoTitle = document.getElementById("videoTitle");
                const videoThumb = document.getElementById("videoThumbnail");
                const videoUrlPreview = document.getElementById("videoUrlPreview");

                if (!url) {
                    statusEl.textContent = "Please enter a YouTube URL.";
                    statusEl.classList.add("error");
                    return;
                }

                statusEl.textContent = "Downloading audio & generating transcript... this may take a while for long videos.";
                statusEl.classList.remove("error");
                btnTranscript.disabled = true;
                btnSummary.disabled = true;
                transcriptBox.textContent = "Working on the transcript...";

                try {
                    const res = await fetch(`/get_transcript?url=${encodeURIComponent(url)}`);
                    if (!res.ok) {
                        throw new Error("Backend error: " + res.status);
                    }
                    const data = await res.json();

                    // save current URL for timestamp clicks
                    window.currentVideoUrl = url;

                    // Show video info
                    if (data.title || data.thumbnail) {
                        videoInfo.style.display = "flex";
                        videoTitle.textContent = data.title || "Untitled video";
                        videoUrlPreview.textContent = url;

                        if (data.thumbnail) {
                            videoThumb.src = data.thumbnail;
                        } else {
                            videoThumb.removeAttribute("src");
                        }
                    } else {
                        videoInfo.style.display = "none";
                    }

                    const transcript = data.transcript || "";
                    const segments = data.segments || [];

                    if (segments.length === 0) {
                        transcriptBox.textContent = transcript || "No transcript returned.";
                    } else {
                        // Build clickable timestamp transcript
                        const html = segments
                            .map(seg => {
                                const ts = formatTime(seg.start);
                                const text = escapeHtml(seg.text);
                                return `
                                    <div class="segment">
                                        <button class="timestamp-btn" onclick="openAt(${Math.floor(seg.start)})">
                                            ${ts}
                                        </button>
                                        <div class="segment-text">${text}</div>
                                    </div>
                                `;
                            })
                            .join("");
                        transcriptBox.innerHTML = html;
                    }

                    statusEl.textContent = "Transcript generated successfully!";
                    btnSummary.disabled = false;
                } catch (err) {
                    console.error(err);
                    statusEl.textContent = "Failed to generate transcript. Check console / backend logs.";
                    statusEl.classList.add("error");
                    transcriptBox.textContent = "Error while generating transcript.";
                } finally {
                    btnTranscript.disabled = false;
                }
            }

            async function getSummary() {
                const transcriptBox = document.getElementById("transcriptBox");
                const statusEl = document.getElementById("status");
                const btnSummary = document.getElementById("btnSummary");

                const summaryParagraph = document.getElementById("summaryParagraph");
                const summaryBullets = document.getElementById("summaryBullets");
                const summaryInsights = document.getElementById("summaryInsights");

                const transcript = transcriptBox.textContent.trim();

                if (!transcript || transcript === "Transcript will appear here...") {
                    statusEl.textContent = "Please generate a transcript first.";
                    statusEl.classList.add("error");
                    return;
                }

                statusEl.textContent = "Generating AI summary...";
                statusEl.classList.remove("error");
                btnSummary.disabled = true;

                try {
                    const res = await fetch("/get_summary", {
                        method: "POST",
                        headers: { "Content-Type": "application/json" },
                        body: JSON.stringify({ transcript })
                    });
                    if (!res.ok) {
                        throw new Error("Backend error: " + res.status);
                    }
                    const data = await res.json();
                    const summaryText = data.summary || "";

                    summaryParagraph.innerHTML = "<h3>📄 Summary</h3><p>" + summaryText + "</p>";
                    summaryBullets.innerHTML = "";
                    summaryInsights.innerHTML = "";

                    statusEl.textContent = "Summary generated!";
                } catch (err) {
                    console.error(err);
                    statusEl.textContent = "Failed to generate summary.";
                    statusEl.classList.add("error");
                } finally {
                    btnSummary.disabled = false;
                }
            }
        </script>
    </body>
    </html>
    """


# ---------- TRANSCRIPT ENDPOINT ----------
@app.get("/get_transcript")
async def get_transcript(url: str):
    try:
        audio_path, title, thumbnail = download_audio(url)
        # ask for segments also
        transcript, segments = generate_transcript(audio_path, return_segments=True)

        return {
            "transcript": transcript,
            "segments": segments,
            "title": title,
            "thumbnail": thumbnail,
        }

    except Exception as e:
        print("\n===== TRANSCRIPT ERROR BELOW =====")
        import traceback
        traceback.print_exc()
        print("===== END TRANSCRIPT ERROR =====\n")

        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to generate transcript: {str(e)}"}
        )



# ---------- SUMMARY REQUEST BODY ----------
class SummaryRequest(BaseModel):
    transcript: str


# ---------- SUMMARY ENDPOINT ----------
@app.post("/get_summary")
async def get_summary(request: SummaryRequest):
    try:
        summary = make_summary(request.transcript)
        return {"summary": summary}
    except Exception as e:
        import traceback
        print("\n\n===== SUMMARY ERROR BELOW =====")
        traceback.print_exc()
        print("===== END SUMMARY ERROR =====\n\n")
        return JSONResponse(status_code=500, content={"error": str(e)})


