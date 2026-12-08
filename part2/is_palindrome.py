# проверяет, является ли слово или число палиндромом
def is_palindrome(value):
    text = str(value).lower()
    return text == text[::-1]