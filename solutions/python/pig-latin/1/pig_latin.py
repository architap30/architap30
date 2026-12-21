#defining all the vowels in one variable 
VOWELS = "aeiou"


def translate_word(word):
    # Rule 1: starts with a vowel, "xr" or "yt" -> just add "ay"
    if word[0] in VOWELS or word.startswith(("xr", "yt")):
        return word + "ay"

    # Find where the leading consonant cluster ends
    i = 0
    while i < len(word):
        if word[i] in VOWELS:
            break                      # Rule 2: stop at the first vowel
        if word[i:i + 2] == "qu":
            i += 2                     # Rule 3: "qu" moves with the consonants
            break
        if word[i] == "y" and i > 0:
            break                      # Rule 4: "y" after consonants acts as a vowel
        i += 1

    return word[i:] + word[:i] + "ay"


def translate(text):
    return " ".join(translate_word(word) for word in text.split())

    
    
    pass
