# Name        : Sameer Kumar
# Roll Number : RU-25-11271
# Unit        : 1 - Python Fundamentals, Strings & Tuples
# Question    : 1.2 - Text Forensics & Password Policy Auditor

PUNCT = ".,;:!?\"'()[]"


def count_sentences(text):
    """Count '.', '!' or '?' only when followed by a space or end of text
    (so the dots inside e-mail addresses are not counted)."""
    count = 0
    for i in range(len(text)):
        if text[i] in ".!?" and (i + 1 == len(text) or text[i + 1].isspace()):
            count += 1
    return count


def char_breakdown(text):
    upper = lower = digits = spaces = special = 0
    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
        elif ch.isdigit():
            digits += 1
        elif ch.isspace():
            spaces += 1
        else:
            special += 1
    return upper, lower, digits, spaces, special


def mask_token(token):
    """Mask e-mail addresses (a***@domain.com) and 10-digit phone numbers (98******21)."""
    core = token.strip(PUNCT)
    if core.count("@") == 1:
        local, domain = core.split("@")
        if local and "." in domain:
            return token.replace(core, local[0] + "*" * (len(local) - 1) + "@" + domain)
    if core.isdigit() and len(core) == 10:
        return token.replace(core, core[:2] + "*" * 6 + core[-2:])
    return token


def password_audit(pwd):
    rules = [
        ("Length >= 10", len(pwd) >= 10),
        ("Has upper AND lower case", any(c.isupper() for c in pwd) and any(c.islower() for c in pwd)),
        ("Has a digit", any(c.isdigit() for c in pwd)),
        ("Has a symbol", any(not c.isalnum() and not c.isspace() for c in pwd)),
        ("Has no spaces", " " not in pwd),
    ]
    score = sum(1 for _, ok in rules if ok)
    return rules, score


def main():
    text = input("Enter a multi-word paragraph: ")
    pwd = input("Enter a candidate password: ")

    words = text.split()
    cleaned = [w.strip(PUNCT).lower() for w in words]

    print("\n" + "=" * 55)
    print("TEXT FORENSICS REPORT")
    print("=" * 55)
    print(f"Word count     : {len(words)}")
    print(f"Sentence count : {count_sentences(text)}")

    up, lo, dg, sp, sy = char_breakdown(text)
    print("\nCharacter breakdown:")
    print(f"  Uppercase : {up}\n  Lowercase : {lo}\n  Digits    : {dg}\n  Spaces    : {sp}\n  Special   : {sy}")

    palins = []
    for w in cleaned:
        if len(w) > 1 and w == w[::-1] and w not in palins:
            palins.append(w)
    print("\nPalindrome words :", ", ".join(palins) if palins else "None")

    print("Reversed words   :", " ".join(w[::-1] for w in words))
    print("Reversed order   :", " ".join(words[::-1]))
    print("Masked preview   :", " ".join(mask_token(w) for w in words))

    rules, score = password_audit(pwd)
    print("\n" + "=" * 55)
    print("PASSWORD POLICY AUDIT")
    print("=" * 55)
    for name, ok in rules:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
    if score <= 1:
        label = "Very Weak"
    elif score == 2:
        label = "Weak"
    elif score == 3:
        label = "Moderate"
    elif score == 4:
        label = "Strong"
    else:
        label = "Very Strong"
    print(f"\nStrength score: {score}/5 -> {label}")


if __name__ == "__main__":
    main()
