# Valid Parentheses

# def valid(s):
#     stack = []
#     d = {')':'(', ']':'[', '}':'{'}

#     for i in s:
#         if i in "([{":
#             stack.append(i)
#         elif len(stack) == 0 or stack.pop() != d[i]:
#             return False

#     return len(stack) == 0

# s = input("Enter brackets: ")
# print(valid(s))



# IMplement Queue using Stack

# stack = []
# n = int(input("Enter number of elements: "))
# for i in range(n):
#     stack.append(int(input()))
# print("Queue:", stack)
# print("Deleted:", stack.pop(0))
# print("Queue after deletion:", stack)


# daily temperature
# temp = list(map(int, input("Enter temperatures: ").split()))

# ans = [0] * len(temp)

# for i in range(len(temp)):
#     for j in range(i + 1, len(temp)):
#         if temp[j] > temp[i]:
#             ans[i] = j - i
#             break

# print(ans)