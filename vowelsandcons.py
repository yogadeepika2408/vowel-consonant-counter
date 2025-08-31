def is_vowels_or_consonants(word):
    word=word.lower()
    vowels=0
    consonants=0
    for i in word:
        if i in ["a","e","i","o","u"]:
            vowels+=1
        else:
            consonants+=1
    return [vowels,consonants]
print(is_vowels_or_consonants("Deepika"))