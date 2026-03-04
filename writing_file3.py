# using "x" method write into files 
# it will add to the exisiting file if the file is allredy exisiting then it will create new file and addd the
# into new file

f=open("Bikas.txt","x")  # "x"
f.write("I am lone survior here")
f.close()


f=open("Bikas.txt","r")
print(f.read())
f.close()