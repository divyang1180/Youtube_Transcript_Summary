from transformers import pipeline

# Local summarization model (tiny, fast, no API keys)
summarizer = pipeline(
    "summarization",
    model="t5-small",
    tokenizer="t5-small",
    framework="pt"  # force PyTorch, avoid TensorFlow/Keras
)

def make_summary(text: str) -> str:
    """
    Takes the full transcript text and returns a formatted summary string.
    """

    if not text or not text.strip():
        return "No transcript text provided for summarization."

    text = text.strip()

    # Limit length to keep it within model limits
    if len(text) > 1500:
        text = text[:1500]

    # T5 expects a task prefix
    t5_input = "summarize: " + text

    result = summarizer(
        t5_input,
        max_length=150,   # tokens in summary
        min_length=40,
        do_sample=False,
    )

    base_summary = result[0]["summary_text"]

    formatted = f"""
Summary:
{base_summary}

Bullet Points:
- {base_summary}

Key Takeaways:
- {base_summary}

Actionable Insights:
- {base_summary}
""".strip()

    return formatted
