def word_count(text):
    words = text.split(" ")
    unique_words = set(words)
    
    dictionary = {word: words.count(word) for word in unique_words}
    print(dictionary)

word_count("Yanis Haddad Yanis")
    