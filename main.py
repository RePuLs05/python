import re
from collections import Counter

def normalize_text(s):
    s = s.lower()
    s = re.sub(r"[^\w\s]", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

def contains_word(s, word):
    return re.search(rf"\b{re.escape(word)}\b", s, flags=re.IGNORECASE) is not None

def top_n_words(text, n=10):
    cnt = Counter(normalize_text(text).split())
    return cnt.most_common(n)

if __name__ == "__main__":
    sample_text = """Hello world! This is a test. Hello again, world. Testing, one, two, three."""
    
    print("Normalized Text:")
    print(normalize_text(sample_text))
    
    word_to_check = "hello"
    print(f"\nContains the word '{word_to_check}': {contains_word(sample_text, word_to_check)}")
    
    print("\nTop 3 Words:")
    for word, count in top_n_words(sample_text, 3):
        print(f"{word}: {count}")