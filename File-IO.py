# f = open("./Sample.txt", "r")

# # read one line
# data2 = f.readline()
# print(data2)

# data2 = f.readline()
# print(data2)

# # read all lines and return an array of lines
# data3 = f.readlines()
# print(data3)


# # read whole data
# data = f.read()
# print(data)


# f.close()


# f = open("Sample.txt", "w")

# # rewrites whole file data
# f.write("hello\n124")

# f.close()


# we need to always close the file if we open it
# there is a room for error in this method
# we use with keyword to avoid explicitly closing the file

# with open("./Sample.txt", "r") as f:
#     data = f.read()
#     print(data)
#     print(len(data))
#     # also \n is 1 character



# with open("./Sample.txt", "a") as f:
#     f.write("\nnew txt appended")
# with open("./Sample2.txt", "x") as f:
#     f.write("\nnew txt appended")




# for deleting file we use os module

# import os
# os.remove("./Sample.txt")



# diff bw x and w
# if file exist - w will overwrite the new data
# if file exist, x will throw an error

# rt, rb, wt, wb
# r == rt, w == wt

# r+ -> poitner is at start of file, overwrite the old text
# a+ -> poitner is at end of file
# w+ -> pointer is at start of file but file will be empty


# with open("./Sample.txt", "r+") as f:
#     f.write("hello ")
#     print(f.read())

# with open("./Sample.txt", "a+") as f:
#     f.write(" hello")
#     print(f.read())

# with open("./Sample.txt", "w+") as f:
#     f.write(" hello")
#     print(f.read())


# def wordSearch(file_path, word):
#     with open(file_path, "r") as f:
#         data = f.readlines()
#         for line in data:
#             if(word in line):
#                 return True
#     return False

def wordSearch(file_path, word):
    with open(file_path, "r") as f:
        line = f.readline()
        while(line):
            if(word in line):
                return True
            line = f.readline()
    return False


found = wordSearch("./Sample.txt", "Python")
print(found)