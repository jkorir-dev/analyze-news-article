import re
from collections import Counter


def _extract_words(text: str) -> list[str]:
    """Helper to extract lowercase alphanumeric words without punctuation."""
    if not text or not text.strip():
        return []
    return re.findall(r"\b[a-zA-Z0-9]+\b", text.lower())


def count_specific_word(text: str, search_word: str) -> int:
    """Count occurrences of search_word in text (case-insensitive) using a for loop."""
    if not text or not search_word:
        return 0
    words = _extract_words(text)
    target = re.sub(r"[^a-zA-Z0-9]", "", search_word.lower())
    if not target:
        return 0

    count = 0
    for word in words:
        if word == target:
            count += 1
        else:
            continue
    return count


def identify_most_common_word(text: str) -> str | None:
    """Return the most common word in text, or None if text is empty."""
    words = _extract_words(text)
    if not words:
        return None
    most_common, _ = Counter(words).most_common(1)[0]
    return most_common


def calculate_average_word_length(text: str) -> float:
    """Calculate the average word length excluding punctuation, or 0 if empty."""
    words = _extract_words(text)
    if not words:
        return 0

    total_length = 0
    index = 0
    while index < len(words):
        total_length += len(words[index])
        index += 1

    return total_length / len(words)


def count_paragraphs(text: str) -> int:
    """Count paragraphs separated by empty lines. Empty string returns 1."""
    if text == "" or not text.strip():
        return 1
    paragraphs = [p for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]
    return len(paragraphs) if paragraphs else 1


def count_sentences(text: str) -> int:
    """Count sentences based on '.', '!', and '?'. Empty string returns 1."""
    if text == "" or not text.strip():
        return 1
    sentences = [s for s in re.split(r"[.!?]+", text.strip()) if s.strip()]
    return len(sentences) if sentences else 1


if __name__ == "__main__":
    try:
        with open("news_article.txt", "r", encoding="utf-8") as file:
            article_text = file.read()
    except FileNotFoundError:
        article_text = ""

    if article_text:
        while True:
            word_to_find = input("Enter a word to count (or 'quit' to exit): ").strip()
            if word_to_find.lower() == "quit":
                break
            elif word_to_find:
                print(f"Count of '{word_to_find}': {count_specific_word(article_text, word_to_find)}")
            else:
                print("Please enter a valid word.")

        print(f"Most common word: {identify_most_common_word(article_text)}")
        print(f"Average word length: {calculate_average_word_length(article_text):.2f}")
        print(f"Number of paragraphs: {count_paragraphs(article_text)}")
        print(f"Number of sentences: {count_sentences(article_text)}")
