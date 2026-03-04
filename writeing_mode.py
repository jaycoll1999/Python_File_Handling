#write : using this mode we write data into files.

#writing data into new file using write mode

f=open("xyz.txt","w")  #creating new file (note this is not existing in current folder it will create new file)
f.write("hello python i am jay") #adding new data into file
f.close()

#opening file and read the data

f=open("xyz.txt","r")  #reading data into new file 
print(f.read())     #printing data to new file here
f.close()    #closing file