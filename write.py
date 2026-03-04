# add new data into exisiting file using write()


f=open("xyz.txt","w")
f.write("i am new here so please consider me.")
f.close()

#add new data into file

f=open("xyz.txt","r")
print(f.read())
f.close()