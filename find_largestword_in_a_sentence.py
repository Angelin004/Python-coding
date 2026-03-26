def largest_word(sentence):
    words = sentence.split()   # split sentence into words
    longest = ""

    for word in words:
        if len(word) > len(longest):
            longest = word

    return longest


# Input
sentence = input("Enter a sentence: ")
result = largest_word(sentence)

print("Largest word:", result)