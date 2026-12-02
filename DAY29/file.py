'''
#reading a file
file = open("sample.txt", "r")

print(file.read())
file.seek(0)
print(file.readline())
file.seek(0)
print(file.readlines())

file.close()
'''
'''
#with statement
with open("sample.txt", "r") as file:
    print(file.read())
    file.seek(0)
    print(file.readline())
    file.seek(0)
    print(file.readlines())
    '''
'''
#writing a file
with open("sample.txt",'a') as file:
    file.write("PFS-70\n")
'''
'''
#w function
with open("sample.txt",'w') as file:
    file.write("varshith")
'''
'''
#reading and writing a file
with open("sample.txt",'r+') as file:
    file.write("varshith")
    file.seek(0)
    print(file.read())

with open("sample.txt",'a+') as file:
    file.write("varshith")
    file.seek(0)
    print(file.read())

with open("sample.txt",'w+') as file:
    file.write("varshith")
    file.seek(0)
    print(file.read())
'''
