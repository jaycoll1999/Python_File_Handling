# so i want add the data exisiting vikas named file so that time i used this method  "w" and "r"
# Whenever we used this method that time exisiting file data it will remove automatically and add the given data
# to the file.

f=open("vikas.txt","w") #file named and opertaion is "w"
f.write("I am from Pune,")  #adding data into exisiting file using f.write()
f.close() #file closing call

#Then i want to read this file also

f=open("vikas.txt","r")  #file named and operation is "r"
print(f.read())  #reading data to the exisiting file
f.close()   #closing file call is important