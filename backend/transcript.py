from faster_whisper import WhisperModel

# Load a small + fast model (optimized for CPU)
model = WhisperModel("small", device="cpu", compute_type="int8")

def generate_transcript(audio_file, return_segments=False):
    """
    Generate transcript using faster-whisper.
    If return_segments=True → returns (full_text, segments_with_timestamps)
    Else → returns only full_text.
    """

    segments, info = model.transcribe(audio_file)

    full_text = ""
    segment_list = []

    for seg in segments:
        text = seg.text.strip()
        start = float(seg.start)
        end = float(seg.end)

        full_text += text + " "

        # add formatted segment for UI
        segment_list.append({
            "start": start,
            "end": end,
            "text": text
        })

    full_text = full_text.strip()

    if return_segments:
        return full_text, segment_list

    return full_text

