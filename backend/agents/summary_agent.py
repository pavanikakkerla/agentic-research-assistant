import re


def summarize_text(text):

    if not text:
        return {
            "overview": "No content found.",
            "details": []
        }

    text = re.sub(r"\[\d+\]", "", text)

    sentences = re.split(
        r'(?<=[.!?])\s+',
        text
    )

    sentences = [
        s.strip()
        for s in sentences
        if len(s.strip()) > 20
    ]

    return {
        "overview": " ".join(sentences[:20]),

        "details": [
            {
                "title": f"Point {i+1}",
                "content": sentence
            }
            for i, sentence in enumerate(sentences[:50])
        ]
    }