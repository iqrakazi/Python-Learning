#creating string
name = "Iqra"
print(name)
print(type(name))

#positive Indexing
word = "PYTHON"
print(word[0])
print(word[3])
print(word[5])

#negative Indexing
print(word[-1])
print(word[-2])
print(word[-3])

#string slicing
print(word[0:3])
print(word[2:5])
print(word[:3])
print(word[2:])

#slicing with step
print(word[0:6:2])  
print(word[::-1]) 

#string immutable
word = "PYTHON"
word = "JYTHON"
print(word)

#string methods
text = "hello python"
print(text.upper())
print(text.lower())
print(text.title())
print(text.capitalize())
print(text.replace("python","world"))
print(len(text))

#strip method
message = " hello python "
print(message.strip())
