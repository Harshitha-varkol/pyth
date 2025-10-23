#wapp to copy the contents of one file to another

d1=open("demo.txt","w")
d1.write("Hyderabad is a vibrant city in southern India known for its rich history, diverse culture, and delicious cuisine, particularly biryani. It's the capital of Telangana and a major hub for technology and business. The city is famous for its historical landmarks like Charminar and Golconda Fort, and is recognized for its blend of Hindu and Muslim cultures. ")
d1.close()

d1=open("demo.txt","r")
l1=d1.read()
d1.close()

d2=open("sample.txt","w")
d2.write(l1)
d2.close()

#wapp to count the number of lines,words and characters in a file

d1=open("demo.txt","r")
l1=d1.readlines()
print("number of lines:" ,len(l1))


d1=open("demo.txt","r")
l2=d1.read()
d2=l2.split()
print("number of words: ",len(d2))


char_count=0
for i in l1:
    for j in i:
        if 65<=ord(j)<=90 or 96<=ord(j)<=122:
            char_count+=1
print("number of characters:",char_count)

d1.close()

#wapp to search for a specific word in a file

d1=open("demo.txt","r+")
l1=d1.read()
l2=l1.split()
print(l2)
word=input("ENTER A WORD TO SEARCH: ")
if word in l2:
    print(word)
    print("Search successfull")
else:
    print("Word Not found")
d1.close()

#wapp to find and display the longest word in a text file

f1=open("python.txt","r")
l1=f1.read()
list1=l1.split()
print(list1)
largest=0
for i in range(0,len(list1)):
    if len(list1[i])>largest:
        largest=len(list1[i])
for i in list1:
    if len(i)==largest:
        print("longest word:" ,i)
f1.close()
    
#wapp to read a file and capitalize the first letter of every word

f1=open("python.txt","r")
l1=f1.read()
list1=l1.split()
list2=[]
for i in list1:
    v=i.capitalize()
    list2.append(v)
print(list2)
f1.close()

#wapp to remove all blank spaces from a text file

f1=open("demo.txt","r")
l1=f1.read()
l2=""
for i in l1:
    if i!=" ":
        l2+=i
print(l2)
f1.close()

#wapp to append the contents of one file to another file

d1=open("demo.txt","a")
d2=open("python.txt","r")
read1=d2.read()
d2.close()
d1.write(read1)

#wapp to check whether a file is empty or not

f1=open("demo.txt","r")
l1=f1.readline()
print(l1)
if len(l1)==0:
    print("Empty")
else:
    print("Not empty. Has Content")
f1.close()

#wapp to merge two text files into a third file

d1=open("demo.txt","r")
d2=open("python.txt","r")
d3=open("mergedfile.txt","a")
f1=d1.read()
f2=d2.read()
f3=f1+f2
d3.write(f3)
d1.close()
d2.close()
d3.close()

#wapp to read a file and give summary like total lines,words and characters
d1=open("mergedfile.txt","r")
l1=d1.readlines()
print("number of lines:" ,len(l1))


d1=open("mergedfile.txt","r")
l2=d1.read()
d2=l2.split()
print("number of words: ",len(d2))


char_count=0
for i in l1:
    for j in i:
        if 65<=ord(j)<=90 or 96<=ord(j)<=122:
            char_count+=1
print("number of characters:",char_count)

d1.close()