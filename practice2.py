def remove_duplicates(arr):
    seen = set()
    result = []
    for num in arr:
        if x not in seen:
            seen.add(x)
            result.append(s)
    return append(x)

   return result

arr=[1,2,3,4,1,5,2,3]
print("Original array:",arr)
print("Array after removing duplicates:",remove_duplicates(arr))    



#def maxProfit(prices):
#    min_price = float('inf')
#   max_profit = 0

for price in prices:
    if price < min_price:
        min_price = price
    elif price - min_price > max_profit:
        max_profit = price - min_price


   return max_profit

# prices = [7,1,5,3,6,4]
# print(maxProfit(prices))
# 
# def groupAnagrams(strs):
#    groups = {}
# 
#  for word in strs:
#      sorted_word = ''.join(sorted(word))
#     if sorted_word not in groups:
# 
# return list(groups.values())
# words = ["eat", "tea", "tan", "ate", "nat", "bat"]
# print(groupAnagrams(words))
# #print(groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))        