sentence = "department of artificial intelligence and datascience"
vowel_count = 0
for letter in sentence:
    if letter in "aeiou":
        vowel_count += 1
print("vowel count:", vowel_count)