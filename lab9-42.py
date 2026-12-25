words = ["кот", "ток", "нос", "сон", "дом", "мод", "мак"]

anagrams = {}

for word in words:
    key = "".join(sorted(word))

    if key not in anagrams:
        anagrams[key] = []

    anagrams[key].append(word)

for group in anagrams.values():
    print(group)