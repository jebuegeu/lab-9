text1 = input("Введите первый текст: ")
text2 = input("Введите второй текст: ")

words1 = set(text1.lower().split())
words2 = set(text2.lower().split())

common_words = words1 & words2

print("Общие слова:", common_words)