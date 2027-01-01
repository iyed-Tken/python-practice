def find(items, target):
    for i in range(len(items)):
        if items[i] == target:
            return i
    return -1
items= [4,8,2]
target= int(input())
print(find(items,target))