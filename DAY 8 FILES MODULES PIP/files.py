

"""f = open("myfile.txt") #when we dont write mode after file name it will automatically take read mode as default
data = f.read()
print(data)
print(f.readlines())
print(type(f.readlines()))
f.close()"""

"""st = open("myfile.txt" , "r+") #r+ is used to read and write the file")
print(st.read())
st.write("Rohan is a good boy \n he comes early to school. \n he is a good student")

st.close()"""

"""st = open("myfile.txt", "rb") #rb is used to read binary files")
data = st.read()
print(data[ :10]) #it will print first 10 bytes of the file
st.close()"""

with open("myfile.txt", "r") as f: #it will automatically close the file after reading it
    data = f.read()
    print(data)

