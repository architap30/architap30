all_letters = "abcdefghijklmnopqrstuvwxyz"

def is_pangram(sentence):
    sentence = sentence.lower()
    for letter in all_letters:
        if letter not in sentence:
            return False
    return True