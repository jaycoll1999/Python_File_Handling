# here i created does't exisiting file but it will created automatically.

f=open("vikas.txt","w")  #vikas named file created and call goes 
f.write("Hi My Name is Vikas.")  #i am write in file 
f.close()  #file closing

f=open("vikas.txt","r")   #here i am reading the file data 
print(f.read())    #here i am calling the file data
f.close()  #closing call


