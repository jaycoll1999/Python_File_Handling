#using "a" append method() we can add the data into exisiting file.
#"a":this method() add the data last line


f=open("jay.txt","a")
# f=open("xyz.txt","a")
f.write("Then yes we will meet agian bye tc.")
f.close()

f=open("jay.txt","r")
# f=open("xyz.txt","r")
print(f.read())
f.close()