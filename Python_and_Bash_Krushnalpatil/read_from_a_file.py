# 4. Read from a File
# Open the file in read mode and use file.read() to read and display its content.

file = open("Sample.txt","r")
content= file.read()
print("Content of the file:")
print(content)
file.close();

