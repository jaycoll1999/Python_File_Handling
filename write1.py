#add data exisiting file into file handling using write() and append()

f=open("xyz.txt","a")
f.write("so i am currently learning mode")
f.close()

#add data into exisitng file using "a"

f=open("xyz.txt","r")
print(f.read())
f.close()