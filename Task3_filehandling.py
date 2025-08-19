print("Basic File Handling")
old_word=input("Enter word to change:")
new_word=input("Enter new word to replace:")
try:
    with open("sample.txt","r") as f:
        content=f.read()
    modified_data=content.replace(old_word,new_word)
    with open("sample.txt","w") as f:
        f.write(modified_data)
    print(f"All {old_word} is replaced with {new_word} in the file")
except FileNotFoundError:
    print("File does not exit")
except Exception as e:
    print("Unexpected error occured",e)