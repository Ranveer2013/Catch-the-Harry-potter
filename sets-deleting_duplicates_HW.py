

word=input("Pls enter a word (duplicated letters will be removed):").lower()
output=set(word)
output1=set(word)
for i in output1:
    if not i.isalpha():
        output.remove(i)

print(output)
if len(output)==26:
    print("It's a pangram!")
else:
    print("It's not a pangram")

B=set()

for i in word:
    if i.isalpha():
        B.add(i)

print(B)

