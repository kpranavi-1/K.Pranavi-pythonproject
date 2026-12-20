import re
import string

text = input("Enter a paragraph: ")
password = input("Enter a password: ")

# Word and sentence count
words = text.split()
word_count = len(words)
sentences = [s for s in re.split(r'[.!?]+', text) if s.strip()]
sentence_count = len(sentences)

# Character breakdown
uppercase = sum(ch.isupper() for ch in text)
lowercase = sum(ch.islower() for ch in text)
digits = sum(ch.isdigit() for ch in text)
spaces = sum(ch.isspace() for ch in text)
special = sum(not ch.isalnum() and not ch.isspace() for ch in text)

# Palindrome words
palindromes = []

for word in words:
    clean = re.sub(r'[^a-zA-Z]', '', word).lower()
    if len(clean) > 1 and clean == clean[::-1]:
        palindromes.append(word)

# Reverse words
reversed_words = [word[::-1] for word in words]

# Mask email and phone numbers
masked_text = re.sub(
    r'([A-Za-z0-9._%+-])[A-Za-z0-9._%+-]*(@[A-Za-z0-9.-]+\.[A-Za-z]{2,})',
    r'\1***\2', text
)

masked_text = re.sub(
    r'\b\d{6,}\b',
    lambda m: '*' * (len(m.group()) - 4) + m.group()[-4:],
    masked_text
)

# Password validation
rules = [
    len(password) >= 10,
    any(ch.isupper() for ch in password) and
    any(ch.islower() for ch in password),
    any(ch.isdigit() for ch in password),
    any(ch in string.punctuation for ch in password),
    not any(ch.isspace() for ch in password)
]

labels = [
    "Minimum 10 characters",
    "Mixed uppercase and lowercase",
    "Contains a digit",
    "Contains a special symbol",
    "No spaces"
]

strength = sum(rules)

# Display report
print("\n----- TEXT FORENSICS REPORT -----")
print("Total Words:", word_count)
print("Total Sentences:", sentence_count)

print("\nCharacter Breakdown:")
print("Uppercase Letters:", uppercase)
print("Lowercase Letters:", lowercase)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

print("\nPalindrome Words:", palindromes)
print("Reversed Words:", reversed_words)
print("Masked Preview:", masked_text)

print("\n----- PASSWORD SECURITY REPORT -----")

for label, result in zip(labels, rules):
    print(label + ":", "Passed" if result else "Failed")

print("\nPassword Strength:", strength, "/ 5")

if strength == 5:
    print("Password Status: Strong")
elif strength >= 3:
    print("Password Status: Medium")
else:
    print("Password Status: Weak")