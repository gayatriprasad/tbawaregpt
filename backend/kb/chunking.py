from typing import List


def simple_chunk_text(text: str, max_chars: int = 800) -> List[str]:
    """
    Naive but effective: split on paragraphs and group them into chunks
    up to max_chars. Good enough for Phase 1B.
    """
    paragraphs = [p.strip() for p in text.split("\n") if p.strip()]
    chunks: List[str] = []
    current = ""

    for p in paragraphs:
        candidate = (current + " " + p).strip() if current else p
        if len(candidate) <= max_chars:
            current = candidate
        else:
            if current:
                chunks.append(current)
            current = p

    if current:
        chunks.append(current)

    return chunks
