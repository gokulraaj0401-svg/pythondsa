def findJudge(n, trust):
    score = [0] * (n + 1)

    for a, b in trust:
        score[a] -= 1      # Person a trusts someone
        score[b] += 1      # Person b is trusted

    for i in range(1, n + 1):
        if score[i] == n - 1:
            return i

    return -1


# Example
n = 3
trust = [[1, 3], [2, 3]]

print(findJudge(n, trust))