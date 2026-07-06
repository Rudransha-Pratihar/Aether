with open("Note.txt") as files:
    text = files.read()
    print(text)
files.close
#to prevent file still being open even if the program crash