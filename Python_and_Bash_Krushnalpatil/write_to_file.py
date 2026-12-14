# 3. Write to a File
# Write a program to create a text file and write some content to it, using file functions like open() and write().


file = open("Sample.txt","w")
file.write("Hi,Krushnal this side\n")
file.write("i am learning basic python programing for DEVOPS\n ")

print('Content written to the file successfully.')


file.close();
