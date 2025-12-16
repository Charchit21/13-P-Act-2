file_read = open('Example.txt', 'r')
print("File in read mode:")
print(file_read.read())

file_read.close()

file_write = open('Example.txt', 'w')
file_write.write("This is Write mode.............")
file_write.write("Hi! I am a Penguin.")
file_write.close()
file_append = open('Example.txt', 'a')
file_append.write("\n aaaaa .....")
file_append.write("bbbbbb")
file_append.close()