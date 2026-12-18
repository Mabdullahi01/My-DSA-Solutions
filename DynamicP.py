'DP'

'Fibonacci with Memoization'
'Top down'
def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1

    if n in memo:
        return memo[n]

    memo[n] = fibonacci(n - 1) + fibonacci(n - 2)
    return memo[n]

memo = {}

'Bottom Up Approach'

def fibonacci(n):
    arr = [0] * (n + 1)
    arr[1] = 1

    for i in range(2, n + 1):
        arr[i] = arr[i - 1] + arr[i - 2]

    return arr[n]

'LC 746'
'Minimum cost climbing stairs'
'Top down'
def minCostClimbingStairs(cost):

    def dp(i):
        if i <= 1:
            return 0

        if i in memo:
            return memo[i]

        memo[i] = min(dp(i - 1) + cost[i - 1], dp(i - 2) + cost[i - 2])
        return memo[i]
    memo = {}
    return dp(len(cost))

'Bottom Up'

def minCostClimbingStair(cost):
    n = len(cost)

    dp = [0] * (n + 1)

    for i in range(2, n + 1):
        dp[i] = min( dp[i - 1] + cost[i - 1], dp[i - 2] + cost[i - 2])
    return dp[n]

'NC 99'
'Climbing Stairs'
'Bottom up'
def climbstairs(n):

    if n == 1:
        return 1
    dp = [ 0 for _ in range(n + 1)]
    dp[1] = 1
    dp[2] = 2

    for i in range(3, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]

'Top down'
def climbStairs(n):
    memo = {}

    def dp(i):
        if i == 1:
            return 1

        if i == 2:
            return 2

        if i in memo:
            return memo[i]

        memo[i] = dp(i - 1) + dp(i - 2)
        return memo[i]

    return dp(n)

'Bottom up with array'
def Climbstair(n):
     dp = [0] * ( n + 1)

     dp[0] = 1 #taking no of ways to climb zero stairs as 1, meaning take no steps
     dp[1] = 1

     for i in range(2, n + 1):
         dp[i] = dp[i - 1] + dp[i - 2]
     return dp[n]
#T : O(n)
# M: O(n)


'Bottom Up with Optimized space'
def climbStair(n):
    one, two = 1, 0

    for i in range(n):
        tmp = one
        one = one + two
        two = tmp

    return one

#T : O(n)
# M: O(1)


'NC 100'
'Min Cost Climbing stairs'

def minCostTD(cost):
    memo = {}

    def dp(i):
        if i <= 1:
            return 0

        if i in memo:
            return memo[i]

        memo[i] = min(dp(i - 1) + cost[i - 1], dp(i - 2) + cost[i - 2])
        return memo[i]
    return dp(len(cost))

def minCostBU(cost):
    n = len(cost)

    dp = [0] * (n + 1)

    for i in range(2, n + 1):
        dp[i] = min(dp[i - 1] + cost[i - 1], dp[i - 2] + cost[i - 2])
    return dp[n]

# Both solutions
# T : O(n)
# M : O(n)

'Optimized solution with two variables'

def minCostBU(cost):
    n = len(cost)

    prev2 = 0
    prev1 = 0

    for i in range(2, n + 1):
        current = min(prev2 + cost[i - 2], prev1 + cost[i - 1])

        prev2 = prev1
        prev1 = current

    return prev1

# T : O(n)
# M : O(1)

'NC 101'
'House Robber'

'Top down'
def robTD(nums):
    memo = {}
    n = len(nums)

    def dp(i):

        if i == 0:
            return nums[0]

        if i == 1:
            return max(nums[0], nums[1])
        if i in memo:
            return memo[i]

        memo[i] = max(dp(i - 1), nums[i] + dp(i - 2))

        return memo[i]

    return dp(n - 1)

'Bottom Up'

def robBU(nums):
    if len(nums) == 1:
        return nums[0]

    n = len(nums)
    dp = [0] * n

    dp[0] = nums[0]
    dp[1] = max(nums[0], nums[1])

    for i in range(2, n):
        dp[i] = max(nums[i] + dp[i - 2], dp[i - 1])

    return dp[n - 1]

# Both solutions
# T: O(n)
# M: O(n)


'Optimized space'

def HouseRobber(nums):
    n = len(nums)
    if n == 1:
        return nums[0]

    prev2 = 0
    prev1 = 0

    for i in range(n):
        curr = max(nums[i] + prev2, prev1)
        prev2 = prev1
        prev1 = curr
    return prev1

# T : O(n)
# M : O(1)

'NC 102'
'House Robber II'

def houseRobII(nums):

    def robI(num):
        n = len(num)
        if n == 0:
            return 0
        if n == 1:
            return nums[0]
        dp = [0] * n

        dp[0] = num[0]
        dp[1] = max(num[0], num[1])

        for i in range(2, n):
            dp[i] = max(dp[i - 2] + num[i], dp[i - 1])
        return dp[n - 1]

    if  len(nums) == 1:
        return nums[0]

    return max(robI(nums[1:]), robI(nums[:-1]))

#T : O(n)
#M : O(n)

'Optimized space'

def houseRobberII(nums):
    if len(nums) == 1:
        return nums[0]

    def robI(num):
        n = len(num)
        if n == 1:
            return num[0]

        n = len(num)
        prev2 = 0
        prev1 = 0

        for i in range(n):

            curr = max(num[i] + prev2, prev1)
            prev2 = prev1
            prev1 = curr

        return prev1
    return max(robI(nums[1:]), robI(nums[:-1]))


'NC 105'
'Decode Ways'
def numDecoding(s):

    dp = { len(s) : 1}

    for i in range(len(s) - 1, -1, -1):
        if s[i] == "0":
            dp[i] = 0

        else:
            dp[i] = dp[i + 1]

        if (i + 1 < len(s) and (s[i] == "1" or
            s[i] == "2" and s[i + 1] in "0123456")):
            dp[i] += dp[i + 2]
    return dp[0]


def decodeWays(s):
    n = len(s)
    dp = [0] * (n + 1)

    dp[0] = 1

    for i in range(1, n + 1):

        if s[i - 1] != "0":
            dp[i] += dp[i - 1]

        if i >= 2 and 10 <= int(s[i - 2:i]) <= 26:
            dp[i] += dp[i - 2]

    return dp[n]


'LC 53 Maxiumum Subarray'
'Kadane Algorithm'
# nums = [-2,1,-3,4,-1,2,1,-5,4]

def maxSubarray(nums):
    # res = nums[0]
    # currSum = nums[0]
    #
    # for i in range(1, len(nums)):
    #     currSum = max(currSum + nums[i], nums[i])
    #     res = max(currSum, res)
    # return res
    n = len(nums)
    dp = [0] * n
    dp[0] = nums[0]
    for i in range(1, n):
        dp[i] = max(dp[i - 1] + nums[i], nums[i])
    return max(dp)

'SnowFlake OA'

'BandWidth Distribution'
#Allocate bandwidth to API endpoints to maximize the number of requests served.

# Total available bandwidth: totalBandwidth units
# n API endpoints
# Each endpoint requires bandwidth[i] units to function
# Each endpoint expects to receive request[i] requests

# Find the maximum total number of requests that can be served by optimally allocating bandwidth to different endpoints.'

# bandwidth = [100, 500, 80, 25, 400]
# request = [100, 1000, 120, 110, 100]
# totalBandwidth = 200

# Output: 230

def getMaxRequests(bandwidth, request, totalBandwidth):
    dp = [0] * (totalBandwidth + 1)
    for bw, req in zip(bandwidth, request):
        for c in range(totalBandwidth, bw - 1, -1):   # go backwards!
            dp[c] = max(dp[c], dp[c - bw] + req)
    return dp[totalBandwidth]

















