def add_list(list1, list2):
    result=[]

    for i in range(len(list1)):
        result.append(list1[i]+ list2[i])

    return result

a=[3,4,5,1]
b=[6, 7, 2, 8]
print(add_list(a,b))