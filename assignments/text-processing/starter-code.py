import re
from collections import Counter


def read_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def write_file(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def get_metrics(text):
    lines = text.splitlines()
    words = re.findall(r"\b\w+\b", text)
    chars = len(text)
    return len(lines), len(words), chars


def replace_text(text, replacements):
    def repl(match):
        term = match.group(0)
        key = term.lower()
        if key in replacements:
            replacement = replacements[key]
            if term.isupper():
                return replacement.upper()
            if term[0].isupper():
                return replacement.capitalize()
            return replacement
        return term

    pattern = re.compile("|".join(re.escape(k) for k in replacements), re.IGNORECASE)
    return pattern.sub(repl, text)


def get_top_words(text, top_n=5):
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())
    counts = Counter(words)
    return counts.most_common(top_n)


if __name__ == "__main__":
    input_path = "input.txt"
    output_path = "output.txt"

    content = read_file(input_path)
    lines, words, chars = get_metrics(content)
    print(f"Lines: {lines}, Words: {words}, Characters: {chars}")

    mapping = {"python": "Py", "data": "info"}
    transformed = replace_text(content, mapping)
    write_file(output_path, transformed)

    print("Top words:", get_top_words(content))
