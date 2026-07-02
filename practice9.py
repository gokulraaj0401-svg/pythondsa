#Find the twon Judge
#997
class Solution(object):
    def findJudge(self, n, trust):
        in_degrees = [0] * n
        out_degrees = [0] * n

        for person, target in trust:
            out_degrees[person - 1] += 1
            in_degrees[target - 1] += 1

        for i in range(n):
            if out_degrees[i] == 0 and in_degrees[i] == n - 1:
                return i + 1

        return -1
obj = Solution()
n = 2
trust = [[1, 2]]

print("Input:")
print("n =", n)
print("trust =", trust)
print("Output:", obj.findJudge(n, trust))

## Ransom node
## leed code 383
class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        dic = {}

        for ch in magazine:
            dic[ch] = dic.get(ch, 0) + 1

        for ch in ransomNote:
            dic[ch] = dic.get(ch, 0) - 1
            if dic[ch] < 0:
                return False

        return True
obj = Solution()
ransomNote = "a"
magazine = "b"
print("Input:")
print("ransomNote =", ransomNote)
print("magazine =", magazine)
print("Output:", obj.canConstruct(ransomNote, magazine))
ransomNote = "aa"
magazine = "ab"
print("\nInput:")
print("ransomNote =", ransomNote)
print("magazine =", magazine)
print("Output:", obj.canConstruct(ransomNote, magazine))
ransomNote = "aa"
magazine = "aab"
print("\nInput:")
print("ransomNote =", ransomNote)
print("magazine =", magazine)
print("Output:", obj.canConstruct(ransomNote, magazine))
## Number of islands 
## leed code 200
class Solution(object):
    def numIslands(self, grid):
        def dfs(grid, i, j):
            if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]) or grid[i][j] == '0':
                return

            grid[i][j] = '0'

            dfs(grid, i - 1, j)
            dfs(grid, i + 1, j)
            dfs(grid, i, j - 1)
            dfs(grid, i, j + 1)

        if not grid or len(grid) == 0:
            return 0

        count = 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '1':
                    count += 1
                    dfs(grid, i, j)

        return count


# Input
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

grid = []

print("Enter the grid (0 and 1 separated by spaces):")
for i in range(rows):
    row = input().split()
    grid.append(row)

# Create object and call function
obj = Solution()
print("Number of Islands:", obj.numIslands(grid))