w=0
l=0
f=open("std.txt","r")
for word in f:
    words=word.split(" ")
    lines=word.splitlines(" ")
    w+=len(words)
    l+=len(lines)
print("Number of words in file:"+str(w))
print("Number of lines:"+str(l))

f=open("std.txt","r")
content=f.read()
print("Number of characters:"+str(len(content)))

word_search=input("Enter word to search:")
c=0
with open("std.txt","r") as f:
    for data in f:
        words=data.split()
        for word in words:
            if word == word_search:
                c +=1
print(f"{word_search} found {c} times in the file")
f.close()