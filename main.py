import random

lenth = 5

list1 = []
list2 = []
list3 = []

for i in range(lenth):
    list1.append(random.randint(1,9))
    list2.append(random.randint(1,9))
    list3.append(random.randint(1,9))

def printAllLists(list1,list2,list3):
    print("list 1:")
    print(list1)

    print("\nlist 2:")
    print(list2)

    print("\nlist 3:")
    print(list3)

#my perspective on finding matching elements
def addingElemnts(templist,list):
    tempValue = []

    for i in range(10):
        tempValue.append(False)

    for i in list:
        if(tempValue[i]==False):
            tempValue[i]=True
            templist[i] = templist[i]+1

def tempListAnaliz(templist):
    result = []
    for i in range(len(templist)):
        if(templist[i]==3):
            result.append(i)
    return result

def allInMY(list1,list2,list3):
    templist = []
    for i in range(10):
        templist.append(0)
    
    addingElemnts(templist,list1)
    addingElemnts(templist,list2)
    addingElemnts(templist,list3)

    return tempListAnaliz(templist)


#Task1
def allIn(list1,list2,list3):

    plural1 = set(list1)
    plural2 = set(list2)
    plural3 = set(list3)

    return plural1&plural2&plural3

#Task2
def allUnique(list1,list2,list3):
    plural1 = set(list1)
    plural2 = set(list2)
    plural3 = set(list3)

    result = [plural1-plural2-plural3,plural2-plural1-plural3,plural3-plural2-plural1]

    return result

def viewUnique(result):
    print("\nunique elemnts for plural1:")
    print(result[0])

    print("\nunique elemnts for plural2:")
    print(result[1])

    print("\nunique elemnts for plural3:")
    print(result[2])

#Task3
def allAtIndex(list1,list2,list3,lenth):
    result =[]
    for i in range(lenth):
        if(list1[i] == list2[i] == list3[i]):
            result.append(list3[i])
    return result

printAllLists(list1,list2,list3)

print("\nvalues in all lists: ")
print(allIn(list1,list2,list3))

viewUnique(allUnique(list1,list2,list3))

print("\nall elements at same index:")
print(allAtIndex(list1,list2,list3,lenth))

print("\nresultMY: ")
print(allInMY(list1,list2,list3))