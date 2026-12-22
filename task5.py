file = open ("task5_sample_text.txt","r",encoding="utf-8")
content = file.read()
file.close()
words = content.split()
word_count = {}
for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1
for word in sorted(word_count):
    print(word, ":", word_count[word])