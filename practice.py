print(f"Hello world {5+10}")
a="Mitul"
k=a.replace("i","l")
print(k)
mylist=["Apple", 1]
print(len(mylist))
mylist[1:2]=["kodu"]
print(mylist)
mylist.insert(2,"water")
print(mylist)
mylist.pop()
print(mylist)

thisdict={
    "brand": "Ford",
    "Model": "Mustang",
     1964 :  "Year"
}
thisdict["Model"]="serail"
print(thisdict["Model"])

if 1964 in thisdict:
    print("Yes")