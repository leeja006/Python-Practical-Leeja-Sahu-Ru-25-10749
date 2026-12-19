"""
Name: Leeja Sahu
Roll Number: Ru-25-10749
Unit: Unit 1
Question: 1.2 - Text Forensics & Password Policy Auditor
"""
import re

def mask_preview(text: str) -> str:
    def _mask_email(match):
        user, domain = match.group(1), match.group(2)
        return (user[0] + "***@" + domain) if len(user) > 1 else ("*@" + domain)
    masked = re.sub(r"([\w.+-]+)@([\w.-]+)", _mask_email, text)
    masked = re.sub(r"\b(\d{2})\d{6,}(\d{2})\b", r"\1******\2", masked)
    return masked

def audit_password(pwd: str):
    rules = {
        "length_ge_10": len(pwd) >= 10,
        "mixed_case": any(c.islower() for c in pwd) and any(c.isupper() for c in pwd),
        "has_digit": any(c.isdigit() for c in pwd),
        "has_symbol": any(not c.isalnum() and not c.isspace() for c in pwd),
        "no_spaces": " " not in pwd,
    }
    return sum(rules.values()), rules

def analyze_text(paragraph: str, password: str):
    words = paragraph.split()
    sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]
    upper = sum(1 for c in paragraph if c.isupper())
    lower = sum(1 for c in paragraph if c.islower())
    digits = sum(1 for c in paragraph if c.isdigit())
    spaces = sum(1 for c in paragraph if c.isspace())
    symbols = sum(1 for c in paragraph if not c.isalnum() and not c.isspace())
    cleaned_words = [re.sub(r"^[^\w]+|[^\w]+$", "", w).lower() for w in words]
    palindromes = [w for w in cleaned_words if len(w) > 1 and w == w[::-1]]
    reversed_words = [w[::-1] for w in words]
    score, rules = audit_password(password)
    return {
        "words": len(words),
        "sentences": len(sentences),
        "upper": upper,
        "lower": lower,
        "digits": digits,
        "symbols": symbols,
        "spaces": spaces,
        "palindromes": palindromes,
        "reversed_words": reversed_words,
        "masked": mask_preview(paragraph),
        "score": score,
        "rules": rules,
    }

def main():
    paragraph = input("Enter paragraph: ").strip()
    password = input("Enter candidate password: ")
    report = analyze_text(paragraph, password)
    print(f"Words: {report['words']}, Sentences: {report['sentences']}")
    print(f"Upper: {report['upper']}, Lower: {report['lower']}, Digits: {report['digits']}, Symbols: {report['symbols']}, Spaces: {report['spaces']}")
    print(f"Palindromes: {report['palindromes']}")
    print(f"Reversed words: {' '.join(report['reversed_words'])}")
    print(f"Masked preview: {report['masked']}")
    print(f"Password score: {report['score']}/5 -> {report['rules']}")

if __name__ == "__main__":
    sample = "Madam saw racecar at noon. Contact alice@example.com or 9876543210."
    res = analyze_text(sample, "Str0ng!Pass1")
    print("Report summary:", res["words"], res["sentences"], res["palindromes"], res["masked"], f"{res['score']}/5")
