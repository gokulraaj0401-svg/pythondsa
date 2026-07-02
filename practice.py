# def two_sum(arr, target):
#    seen = {}
#    for i,num in enumerate(arr):
#       complement = target - num
#       if complement in seen:
#          return [seen[complement],i]
#       seen[num] = i
#     return None
# print(two_sum([2,7,11,15],9))

# num = input("Enter a number:")

      

# def lengthOfLongestSubstring(s):
#         seen = set()
#         l = m = 0

#         for r in range(len(s)):
#             while s[r] in seen:
#                 seen.remove(s[l])
#                 l += 1
#             seen.add(s[r])
#             m = max(m, r - l + 1)

#         return m
# s="abcdaacha"
# print(lengthOfLongestSubstring(s))


num = input("Enter the number:")
if num == num[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")