# def reverseList(head):
#     node = []
     

#     while head:
#      temp = head[1:]
#     head[1:] = node
#     node = head
#     head = temp

#     return node
# head = [1,2,3,4,5]
# print(reverseList(head))



def merge_lists(list1, list2):
    merged_list = []
    i = j = 0

    while i < len(list1) and j < len(list2):
        if list1[i] < list2[j]:
            merged_list.append(list1[i])
            i += 1
        else:
            merged_list.append(list2[j])
            j += 1

    while i < len(list1):
        merged_list.append(list1[i])
        i += 1

    while j < len(list2):
        merged_list.append(list2[j])
        j += 1

    return merged_list


# def addTwoNumbers(num1, num2):
#    return num1 + num2
# num1 = [2, 4, 3]
# num2 = [5, 6, 4]
# result = addTwoNumbers(num1, num2)
# print("First Number:", num1)
# print("Second Number:", num2)
# print("Sum:", result)
