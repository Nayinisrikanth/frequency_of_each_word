#!/usr/bin/env python3
"""
Word Frequency Finder
- Paste a paragraph (multi-line). Press Enter on an empty line to finish.
- Program cleans punctuation, lowercases, counts words, and shows results.
- Optional: export to .txt or .csv, show histogram, choose sort order.
"""

import re
import csv
from collections import Counter

def read_paragraph():
    print("Paste your paragraph below. Press Enter on an empty line to finish:")
    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line.strip() == "":
            break
        lines.append(line)
    return "\n".join(lines)

def clean_text(text):
    # Lowercase for uniformity
    text = text.lower()
    # Remove punctuation (keep apostrophes inside words if desired; here we remove all non-word spaces)
    # Using \w will keep letters, digits and underscore. Replace non-word/non-space with space.
    text = re.sub(r"[^\w\s']", " ", text)  # keep apostrophes so contractions like don't => don't (optional)
    # Optional: normalize multiple spaces/newlines into single space
    text = re.sub(r"\s+", " ", text).strip()
    return text

def get_word_counts(cleaned_text):
    if not cleaned_text:
        return Counter()
    words = cleaned_text.split()
    # Optionally remove words that are just apostrophes or underscores
    words = [w.strip("'").strip("_") for w in words if w.strip("'_")]
    return Counter(words)

def display_counts(counter, sort_by='frequency', top_n=None, show_histogram=False):
    if not counter:
        print("(No words found)")
        return

    items = list(counter.items())
    if sort_by == 'alpha':
        items.sort(key=lambda x: x[0])  # alphabetical
    else:
        # sort by frequency desc, then alphabetically
        items.sort(key=lambda x: (-x[1], x[0]))

    if top_n:
        items = items[:top_n]

    # Find the maximum frequency for histogram scaling
    max_freq = max(counter.values())
    max_word_len = max(len(w) for w, _ in items)

    # Find most frequent words
    highest = max_freq
    most_freq_words = [w for w, c in counter.items() if c == highest]

    print("\nWord Frequency Results:")
    print(f"Most frequent word count: {highest} -> {', '.join(most_freq_words)}\n")
    for word, count in items:
        # Mark most frequent words with an asterisk
        mark = " <-- most frequent" if count == highest else ""
        print(f"{word.rjust(max_word_len)} : {count}{mark}")
    if show_histogram:
        print("\nHistogram (text-based):")
        # scale histogram to max width of ~40 chars
        max_width = 40
        for word, count in items:
            bar_len = int((count / max_freq) * max_width) if max_freq else 0
            bar = '*' * max(1, bar_len)  # ensure at least 1 star for visibility
            print(f"{word.rjust(max_word_len)} | {bar} ({count})")

def save_to_txt(counter, filename):
    with open(filename, 'w', encoding='utf-8') as f:
        for w, c in counter.most_common():
            f.write(f"{w}\t{c}\n")
    print(f"Saved results to {filename}")

def save_to_csv(counter, filename):
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['word', 'count'])
        for w, c in counter.most_common():
            writer.writerow([w, c])
    print(f"Saved results to {filename}")

def main():
    paragraph = read_paragraph()
    cleaned = clean_text(paragraph)
    counts = get_word_counts(cleaned)

    # Ask user's display preferences (simple interactive choices)
    print("\nChoose sort order: (1) By frequency (default)  (2) Alphabetical")
    choice = input("Enter 1 or 2 [1]: ").strip()
    sort_by = 'alpha' if choice == '2' else 'frequency'

    print("Show histogram? (y/N): ", end="")
    show_hist = input().strip().lower() == 'y'

    # Optional: top N
    top_n = None
    print("Show top N results? Enter a number or press Enter for all:")
    tn = input().strip()
    if tn.isdigit() and int(tn) > 0:
        top_n = int(tn)

    display_counts(counts, sort_by=sort_by, top_n=top_n, show_histogram=show_hist)

    # Export options
    print("\nExport results? (t)xt / (c)sv / (n)o  [n]: ", end="")
    exp = input().strip().lower()
    if exp == 't':
        fname = input("Enter filename (default word_counts.txt): ").strip() or "word_counts.txt"
        save_to_txt(counts, fname)
    elif exp == 'c':
        fname = input("Enter filename (default word_counts.csv): ").strip() or "word_counts.csv"
        save_to_csv(counts, fname)
    else:
        print("No export selected. Done.")

if __name__ == "__main__":
    main()