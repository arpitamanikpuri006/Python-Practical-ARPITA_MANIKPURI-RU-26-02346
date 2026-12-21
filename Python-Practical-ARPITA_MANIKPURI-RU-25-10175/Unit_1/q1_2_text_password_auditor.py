# Name: ARPITA MANIKPURI | ERP/Roll No: RU-25-10175 | Unit: 1 | Question: 1.2
# Text Forensics & Password Policy Auditor
import re

PUNCT = ".,!?;:\"'()[]{}"

def mask_email(email):
    user, _, domain = email.partition("@")
    return user[:1] + "*" * max(len(user) - 2, 1) + user[-1:] + "@" + domain

def mask_phone(phone):
    digits = re.sub(r"\D", "", phone)
    return "*" * (len(digits) - 4) + digits[-4:]

def text_report(paragraph):
    words = paragraph.split()
    sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]
    upper = sum(ch.isupper() for ch in paragraph)
    lower = sum(ch.islower() for ch in paragraph)
    digits = sum(ch.isdigit() for ch in paragraph)
    spaces = sum(ch.isspace() for ch in paragraph)
    symbols = len(paragraph) - upper - lower - digits - spaces

    clean = [w.strip(PUNCT).lower() for w in words]
    clean = [w for w in clean if w]
    palindromes = sorted({w for w in clean if len(w) > 1 and w == w[::-1]})
    reversed_words = [w[::-1] for w in words]

    print(f"\nWords: {len(words)}   Sentences: {len(sentences)}")
    print(f"Uppercase: {upper} | Lowercase: {lower} | Digits: {digits} | Special: {symbols} | Spaces: {spaces}")
    print("Palindrome words:", palindromes or "None")
    print("Reversed words:", " ".join(reversed_words))

    masked = paragraph
    for e in re.findall(r"[\w.+-]+@[\w-]+\.\w+", paragraph):
        masked = masked.replace(e, mask_email(e))
    for p in re.findall(r"\b\d{10}\b", paragraph):
        masked = masked.replace(p, mask_phone(p))
    print("Masked preview:", masked)

def password_score(pw):
    rules = {
        "Length >= 10": len(pw) >= 10,
        "Mixed case": any(c.islower() for c in pw) and any(c.isupper() for c in pw),
        "Contains digit": any(c.isdigit() for c in pw),
        "Contains symbol": any(not c.isalnum() and not c.isspace() for c in pw),
        "No spaces": not any(c.isspace() for c in pw),
    }
    print("\nPassword policy check:")
    for rule, ok in rules.items():
        print(f"  [{'PASS' if ok else 'FAIL'}] {rule}")
    score = sum(rules.values())
    print(f"Strength score: {score}/5")

def main():
    paragraph = input("Enter a paragraph: ")
    text_report(paragraph)
    password_score(input("\nEnter a candidate password: "))

if __name__ == "__main__":
    main()
