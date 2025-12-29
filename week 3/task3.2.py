def sort_words_letters(s):
    return ' '.join(''.join(sorted(word)) for word in s.split())

text = input("Enter a string: ")
print("Result:", sort_words_letters(text))