from collections import deque

def is_palindrome(text: str) -> bool:
    """
    Checks if the given text is a palindrome, ignoring spaces and case.
    """
    cleaned_text = "".join(ch.lower() for ch in text if ch.isalnum())
    d = deque(cleaned_text)

    while len(d) > 1:
        if d.popleft() != d.pop():
            return False
    return True  # повертаємо True, якщо всі символи збіглися


# Приклади використання 
examples = [
    "A",
    "A + B",
    "Hallo",
    "Good day"
]

for example in examples:
    print(f"{example} -> {is_palindrome(example)}")



    
    