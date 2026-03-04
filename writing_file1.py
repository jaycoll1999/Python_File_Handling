# add data into exisiting file using write() and read() it will remove the data into exisiting file."w"

f=open("jay.txt","w")
f.write("yes i know very well you know me.")  #editing data from to the exisiting file
f.close()

f=open('jay.txt',"r")  #reading exisiting file 
print(f.read())
f.close()