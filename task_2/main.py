from collections import deque

def is_palindrome(string:str) -> bool:
    # Keep only letters and digits, lowercase everything
    cleaned = "".join(ch.lower() for ch in string if ch.isalnum())
    palindrom_deque: deque[str] = deque(cleaned)

    # The function compares letters from both end of the queue until
    # the deque length is more the one. If the queue has 1 letter left, it's 
    # counted as self equal by default, so no comparison needed.
    while len(palindrom_deque) > 1:
        current_first = palindrom_deque.popleft()
        current_last = palindrom_deque.pop()
        if current_first != current_last:
            return False
        
    return True

assert is_palindrome("abba") == True
assert is_palindrome("racecar") == True
assert is_palindrome("Was it a car or a cat I saw?") == True # Punctuation is ignored
assert is_palindrome("hello") == False
