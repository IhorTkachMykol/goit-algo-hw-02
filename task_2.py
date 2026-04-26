from collections import deque


def is_palindrome(text):
    # прибираємо пробіли та переводимо в нижній регістр
    cleaned_text = text.replace(" ", "").lower()

    char_queue = deque()

    # додаємо символи в deque
    for char in cleaned_text:
        char_queue.append(char)

    # порівнюємо символи з обох кінців
    while len(char_queue) > 1:
        left = char_queue.popleft()
        right = char_queue.pop()

        if left != right:
            return False

    return True


# приклади перевірки
print(is_palindrome("А роза упала на лапу Азора"))  # True
print(is_palindrome("Madam"))                       # True
print(is_palindrome("Hello"))                       # False
print(is_palindrome("Кіт утік"))                    # True
