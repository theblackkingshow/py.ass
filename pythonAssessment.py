import os
import re
import sys


def load_article_text(file_path="article.txt"):
    """Read the article text from a file and return it as a string."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Article file not found: {file_path}")

    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def count_specific_word(text, search_word):
    """Count occurrences of a specific word in the text, case-insensitive."""
    if not text or not search_word:
        return 0

    pattern = re.compile(rf"\b{re.escape(search_word)}\b", re.IGNORECASE)
    matches = pattern.findall(text)
    return len(matches)


def identify_most_common_word(text):
    """Identify the most common word in the text, returning the word or None."""
    if not text or not text.strip():
        return None

    words = re.findall(r"\b[a-zA-Z']+\b", text.lower())
    if not words:
        return None

    frequency = {}
    for word in words:
        frequency[word] = frequency.get(word, 0) + 1

    most_common = max(frequency, key=frequency.get)
    return most_common


def calculate_average_word_length(text):
    """Calculate the average word length, excluding punctuation."""
    if not text or not text.strip():
        return 0.0

    words = re.findall(r"\b[a-zA-Z']+\b", text)
    if not words:
        return 0.0

    total_chars = sum(len(word) for word in words)
    return total_chars / len(words)


def count_paragraphs(text):
    """Count paragraphs based on empty lines separating blocks of text."""
    if not text or not text.strip():
        return 1

    paragraphs = [block for block in re.split(r"\n\s*\n+", text.strip()) if block.strip()]
    return len(paragraphs) if paragraphs else 1


def count_sentences(text):
    """Count sentences based on ., !, and ? punctuation markers."""
    if not text or not text.strip():
        return 1

    matches = re.findall(r"[.!?]+", text)
    return len(matches) if matches else 0


def display_analysis_results(article_text):
    """Display the results for all supported text analysis functions."""
    print("\n=== Full Article Analysis ===")
    analysis_items = [
        ("Most common word", identify_most_common_word(article_text)),
        ("Average word length", f"{calculate_average_word_length(article_text):.2f}"),
        ("Paragraph count", count_paragraphs(article_text)),
        ("Sentence count", count_sentences(article_text)),
    ]

    for label, value in analysis_items:
        print(f"{label}: {value}")


def main():
    article_file = "article.txt"
    try:
        article_text = load_article_text(article_file)
    except FileNotFoundError as error:
        print(error)
        sys.exit(1)

    print("Python News Article Analyzer")
    print("Article loaded from: {}".format(article_file))

    while True:
        print("\nSelect an option:")
        print("1 - Count a specific word")
        print("2 - Identify the most common word")
        print("3 - Calculate average word length")
        print("4 - Count paragraphs")
        print("5 - Count sentences")
        print("6 - Show full analysis summary")
        print("0 - Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "0":
            print("Exiting the analyzer. Goodbye!")
            break
        elif choice == "1":
            search_word = input("Enter the word to count: ").strip()
            result = count_specific_word(article_text, search_word)
            print(f"The word '{search_word}' appears {result} time(s).")
        elif choice == "2":
            result = identify_most_common_word(article_text)
            if result is None:
                print("No words found in the article.")
            else:
                print(f"The most common word is: {result}")
        elif choice == "3":
            result = calculate_average_word_length(article_text)
            print(f"Average word length: {result:.2f}")
        elif choice == "4":
            result = count_paragraphs(article_text)
            print(f"Paragraph count: {result}")
        elif choice == "5":
            result = count_sentences(article_text)
            print(f"Sentence count: {result}")
        elif choice == "6":
            display_analysis_results(article_text)
        else:
            print("Invalid choice. Please select a valid option.")

    print("Thanks for using the news article analyzer.")


if __name__ == "__main__":
    main()
