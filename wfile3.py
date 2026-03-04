# so i want to add data into exisiting file so that time i used the append():"a" into the writing file and 
#reading file

#so here i will be write and read the data from exisiting file

f=open("vikas.txt","a")  #here i used the "a" method to add the the data into file
f.write("Currently i am pursing python full stack developer course traning at The kiran Acdemy") # i am adding data into file or write
f.close()  #file closing call


f=open("vikas.txt","r")  #here i am reading the data from exisiting file
print(f.read())  #printing the data exisiting file
f.close()  #file closing call

