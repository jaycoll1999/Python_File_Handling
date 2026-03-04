# Creating empty file and writing data into not exisiting file

f=open("jay.txt","w")
f.write("hey hello pakhru i am jay")  #using write() w ecan wriet data here
f.close()

#reading file here
f=open("jay.txt","r")
print(f.read())  #printing data here
f.close()