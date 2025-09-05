# Prime Number Check
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

print("Prime Check: 11 ->", is_prime(11))
print("Prime Check: 12 ->", is_prime(12))


# String Palindrome
def is_palindrome(s):
    return s == s[::-1]

print("Palindrome Check: madam ->", is_palindrome("madam"))
print("Palindrome Check: hello ->", is_palindrome("hello"))


# Anagram Check
def are_anagrams(str1, str2):
    return sorted(str1) == sorted(str2)

print("Anagram Check: listen & silent ->", are_anagrams("listen", "silent"))
print("Anagram Check: hello & world ->", are_anagrams("hello", "world"))


