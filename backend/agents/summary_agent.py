import re


def summarize_text(text):

    if not text:
        return "No content found"

    text = re.sub(r"\[\d+\]", "", text)

    lines = text.split("\n")

    cleaned = []

    for line in lines:

        line = line.strip()

        if not line:
            continue

        if "|" in line:
            continue

        if len(line) < 40:
            continue

        cleaned.append(line)

    text = " ".join(cleaned)

    sentences = re.split(
        r'(?<=[.!?])\s+',
        text
    )

    unique = []

    seen = set()

    for sentence in sentences:

        sentence = sentence.strip()

        if len(sentence) < 50:
            continue

        if sentence in seen:
            continue

        seen.add(sentence)

        unique.append(sentence)

    important = unique[:5]

    return {
        "overview": important[0] if len(important) > 0 else "",
        "details": important[1:5]
    }