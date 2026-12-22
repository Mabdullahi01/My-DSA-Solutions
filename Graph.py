from collections import defaultdict

def buildGraph(edges):

    Graph = defaultdict(list)
    for x, y in edges:
        Graph[x].append(y)
        Graph[y].append(x)
    return Graph

'LC 547'
'Number of Provinces'

def findCircleNum(isConnected):
    def dfs(node):
        for neighbor in graph[node]:
            if neighbor not in seen:
                seen.add(neighbor)
                dfs(neighbor)


    n = len(isConnected)
    graph = defaultdict(list)
    for i in range(n):
        for j in range(i + 1, n):
            if isConnected[i][j]:
                graph[i].append(j)
                graph[j].append(i)

    seen = set()
    province = 0

    for i in range(n):
        if i not in seen:
            province += 1
            seen.add(i)
            dfs(i)

    return province

#T: O(n^2) Iterating over the matrix to build the hashmap

'NC 80'
'Number of Islands'

'depth first search'
def numIslands(grid):
    if not grid:
        return 0

    rows, cols = len(grid), len(grid[0])
    Islands = 0
    visited = set()

    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return

        if grid[r][c] == "0":
            return
        if (r, c) in visited:
            return

        visited.add((r, c))

        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1' and (r, c) not in visited:
                Islands += 1
                dfs(r, c)
    return Islands
# T: O(m × n)
# M: O(m × n)

'Breadth first search'
from collections import deque

def NumIsland(grid):
    if not grid:
        return 0
    visited = set()
    Islands = 0
    rows, cols = len(grid), len(grid[0])

    def bfs(r, c):
        queue = deque()
        queue.append((r, c))
        visited.add((r, c))

        while queue:
            row, col = queue.popleft()

            directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
            for dx, dy in directions:
                r, c = row + dx, col + dy
                if (r in range(rows) and c in range(cols) and
                        grid[r][c] == "1" and (r, c) not in visited):
                    queue.append((r, c))
                    visited.add((r, c))

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in visited:
                Islands += 1
                bfs(r, c)
    return Islands


'LC 841'
'Keys and Rooms'

def canVisitAllRooms(rooms):
    seen = {0}
    def dfs(i):
        for neighbor in rooms[i]:
            if neighbor not in seen:
                seen.add(neighbor)
                dfs(neighbor)
    dfs(0)
    return len(seen) == len(rooms)

# T: O(N + E)
# M : O(N)

'NC 81'
'Clone Graph'

class Node:
    def __init__(self, val=0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is None else []

def cloneGraph(node):
    oldToNew = {}
    def dfs(node):
        if not node:
            return None
        if node in oldToNew:
            return oldToNew[node]
        copy = Node(node.val)
        oldToNew[node] = copy

        for nei in node.neighbors:
            copy.neighbors.append(dfs(nei))
        return copy
    return dfs(node)

'NC 90'
'Number of Connected Components in an Undirected Graph'

def countComponents(n, edges):

    seen = set()
    components = 0

    def dfs(node):
        for neighbor in Graph[node]:
            if neighbor not in seen:
                seen.add(neighbor)
                dfs(neighbor)

    Graph = defaultdict(list)
    for x, y in edges:
        Graph[x].append(y)
        Graph[y].append(x)

    for i in range(n):
        if i not in seen:
            seen.add(i)
            components += 1
            dfs(i)
    return components

# T: O(V + E)


'NC 82'
'Max Area of An Island'

def maxAreaOfIsland(grid):
    R, C = len(grid), len(grid[0])
    seen = set()

    def dfs(r, c):
        if r < 0 or c < 0 or r >= R or c >= C or grid[r][c] == 0 or (r, c) in seen:
            return 0
        seen.add((r, c))
        return (1 + dfs(r, c + 1) + dfs(r, c - 1) + dfs(r + 1, c) + dfs(r - 1, c))

    area = 0
    for r in range(R):
        for c in range(C):
            area = max(area, dfs(r, c))
    return area

'NC 83'
'Pacific Atlantic Water Flow'

def pacificAtlantic(heights):
    ROWS, COLS = len(heights), len(heights[0])
    pac, atl = set(), set()

    def dfs(r, c, visit, prevHeight):
        if ((r, c) in visit or r < 0 or c < 0 or
                r == ROWS or c == COLS or heights[r][c] < prevHeight):
            return
        visit.add((r, c))
        dfs(r + 1, c, visit, heights[r][c])
        dfs(r - 1, c, visit, heights[r][c])
        dfs(r, c + 1, visit, heights[r][c])
        dfs(r, c - 1, visit, heights[r][c])

    for c in range(COLS):
        dfs(0, c, pac, heights[0][c])
        dfs(ROWS - 1, c, atl, heights[ROWS - 1][c])

    for r in range(ROWS):
        dfs(r, 0, pac, heights[r][0])
        dfs(r, COLS - 1, atl, heights[r][COLS - 1])

    res = []
    for r in range(ROWS):
        for c in range(COLS):
            if (r, c) in pac and (r, c) in atl:
                res.append([r, c])

    return res

# T : O(R * C)

'NC 84'
'Surrounded Regions'


def solve(board):
    R, C = len(board), len(board[0])

    def dfs(r, c):
        if r < 0 or c < 0 or r == R or c == C or board[r][c] != "O":
            return
        board[r][c] = "A"
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    # capture unsurrounded regions (O -> A)
    for r in range(R):
        for c in range(C):
            if board[r][c] == "O" and (r in [0, R - 1] or c in [0, C - 1]):
                dfs(r, c)

    # capture surrounded regions (O -> X)
    for r in range(R):
        for c in range(C):
            if board[r][c] == "O":
                board[r][c] = "X"

    # uncapture unsurrounded regions (A -> O)
    for r in range(R):
        for c in range(C):
            if board[r][c] == "A":
                board[r][c] = "O"

    return board

# T: O(R * C)



'NC 85'
'Rotten Oranges'

def orangesRotting(grid):
    ROWS, COLS = len(grid), len(grid[0])
    fresh = 0
    q = deque()
    time = 0

    for r in range(ROWS):
        for c in range(COLS):
            if grid[r][c] == 1:
                fresh += 1
            if grid[r][c] == 2:
                q.append((r, c))

    directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]
    while q and fresh > 0:
        for i in range(len(q)):
            row, col = q.popleft()

            for dr, dc in directions:
                r, c = row + dr, col + dc
                if (r < 0 or c < 0 or r >= len(grid) or
                        c >= len(grid[0]) or grid[r][c] != 1):
                    continue
                grid[r][c] = 2
                fresh -= 1
                q.append((r, c))
        time += 1

    return time if fresh == 0 else -1

#T : O( R * C)


'NC 86'
'Walls and Gates'

def wallsAndGates(rooms):
    ROWS, COLS = len(rooms), len(rooms[0])
    visited = set()
    q = deque()

    for r in range(ROWS):
        for c in range(COLS):
            if rooms[r][c] == 0:
                q.append((r, c))
                visited.add((r, c))
    directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]
    dist = 1
    while q:
        for i in range(len(q)):
            row, col = q.popleft()
            for dr, dc in directions:
                r, c = row + dr, col + dc
                if (r < 0 or c < 0 or r >= ROWS or
                        c >= COLS or
                    rooms[r][c] == -1 or (r, c) in visited):
                    continue
                rooms[r][c] = dist
                q.append((r, c))
                visited.add((r, c))
        dist += 1

    return rooms

'Without the visited set'

def WallsAndGates(rooms):
    ROWS, COLS = len(rooms), len(rooms[0])
    q = deque()
    INF = 2147483647

    for r in range(ROWS):
        for c in range(COLS):
            if rooms[r][c] == 0:
                q.append((r, c))
    directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]
    dist = 1
    while q:
        for i in range(len(q)):
            row, col = q.popleft()
            for dr, dc in directions:
                r, c = row + dr, col + dc
                if (r < 0 or c < 0 or r >= ROWS or
                        c >= COLS or
                    rooms[r][c] != INF):
                    continue
                rooms[r][c] = dist
                q.append((r, c))
        dist += 1

    return rooms
#T : O( R * C)


'NC 87'
'Course Schedule I'

def canFinish(numCourses, prerequisites):
    Map = { i:[] for i in range(numCourses)}
    visited = set()

    for course, preq in prerequisites:
        Map[course].append(preq)

    def dfs(course):

        if Map[course] == []:
            return True
        if course in visited:
            return False

        visited.add(course)
        for pre in Map[course]:
            if not dfs(pre):
                return False
        visited.remove(course)
        Map[course] = []
        return True

    for course in range(numCourses):
        if not dfs(course):
            return False
    return True

# T : O( N + P)

'NC 88'
'Course Schedule II'

'with topological sort'

def findOrder(numCourses, prerequisites):
    cycle = set()
    completed = set()
    Order = []
    map = { i : [] for i in range(numCourses)}

    for x, y in prerequisites:
        map[x].append(y)

    def dfs(course):
        if course in completed:
            return True
        if course in cycle:
            return False
        cycle.add(course)

        for preq in map[course]:
            if not dfs(preq):
                return False

        cycle.remove(course)
        completed.add(course)
        Order.append(course)
        return True

    for course in range(numCourses):
        if dfs(course) == False:
            return []
    return Order

# T : O(V + E)

'NC 89'
'Redundant Connection'

'Union Find by Size'
def findRedundantConnection(edges):
    parent = [i for i in range(len(edges) + 1)]
    size = [1] * (len(edges) + 1)

    def find(n):
        p = parent[n]

        while p != parent[p]:
            parent[p] = parent[parent[p]]
            p = parent[p]
        return p

    def union(n1, n2):
        p1, p2 = find(n1), find(n2)

        if p1 == p2:
            return False

        if size[p1] > size[p2]:
            parent[p2] = p1
            size[p1] += size[p2]

        else:
            parent[p1] = p2
            size[p2] += size[p1]
        return True

    for n1, n2 in edges:
        if not union(n1, n2):
            return [n1, n2]

#T: O(N)


'NC 90'
'Number of Connected Components in an Undirected Graph'

'Using dfs'

def countComponents(n, edges):
    # {0:[1], 1: [0, 2], 2:[1], 3:[4], 4:[3]}
    adjList = defaultdict(list)
    for x, y in edges:
        adjList[x].append(y)
        adjList[y].append(x)

    visited = set()
    def dfs(n):
        visited.add(n)
        for j in adjList[n]:
            if j not in visited:
                dfs(j)

    comp = 0
    for i in range(n):
        if i not in visited:
            dfs(i)
            comp += 1
    return comp


'With Union Find by Size'

def countComponent(n, edges):
    parents = [i for i in range(n)]
    size = [1] * n

    def find(n1):
        p = parents[n1]

        while p != parents[p]:
            parents[p] = parents[parents[p]]
            p = parents[p]
        return p

    def union(n1, n2):
        p1, p2 = find(n1), find(n2)

        if p1 == p2:
            return 0

        if size[p2] > size[p1]:
            parents[p1] = p2
            size[p2] += size[p1]
        else:
            parents[p2] = p1
            size[p1] += size[p2]

        return 1

    res = n
    for n1, n2 in edges:
        res -= union(n1, n2)
    return res

# T: O(n + m) n nodes and m edges



'NC 91'
'Graph Valid Tree'

def validTree(n, edges):
    if not n:
        return True

    adj = { i : [] for i in range(n)}

    for n1, n2 in edges:
        adj[n1].append(n2)
        adj[n2].append(n1)

    visited = set()

    def dfs(node, prev):
        if node in visited:
            return False
        visited.add(node)
        for j in adj[node]:
            if j == prev:
                continue
            if not dfs(j, node):
                return False
        return True
    return dfs(0, -1) and n == len(visited)

#T: O(V + E)


'With Union Find by Rank'

def validTree(n, edges):
    if len(edges) != (n - 1):
            return False
            
    parent = [ i for i in range(n)]
    rank = [0] * n

    def find(x):
        p = parent[x]

        while p != parent[p]:
            parent[p] = parent[parent[p]]
            p = parent[p]
        return p

    def union(n1, n2):
        p1, p2 = find(n1), find(n2)

        if p1 == p2:
            return False

        if rank[p1] > rank[p2]:
            parent[p2] = p1
        elif rank[p2] > rank[p1]:
            parent[p1] = p2
        else:
            rank[p1] += 1
            parent[p2] = p1
        return True
    
    for n1, n2 in edges:
        if not union(n1, n2):
            return False
    return True

'NC 92'
'Word Ladder'

def ladderlength(beginWord, endWord, wordList):
    if endWord not in wordList:
        return 0

    nei = defaultdict(list)
    wordList.append(beginWord)

    for word in wordList:
        for j in range(len(word)):
            pattern = word[:j] + "*" + word[j + 1:]
            nei[pattern].append(word)

    visited = set([beginWord])
    q = deque([beginWord])
    res = 1
    while q:
        for i in range(len(q)):
            word = q.popleft()
            if word == endWord:
                return res
            for j in range(len(word)):
                pattern = word[:j] + "*" + word[j + 1:]
                for neiWord in nei[pattern]:
                    if neiWord not in visited:
                        visited.add(neiWord)
                        q.append(neiWord)
        res += 1
    return 0

# T: O( n^2 * m)

'NC 93'
'Reconstruct Itinerary'

def findItinerary(tickets):
    adj = { src : [] for src, dst in tickets}

    tickets.sort()
    for src, dst in tickets:
        adj[src].append(dst)

    res = ["JFK"]
    def dfs(src):
        if len(res) == len(tickets) + 1:
            return True
        if src not in adj:
            return False

        tmp = list(adj[src])
        for i, v in enumerate(tmp):
            adj[src].pop(i)
            res.append(v)

            if dfs(v): return True
            adj[src].insert(i, v)
            res.pop()
        return False

    dfs("JFK")
    return res


# T : O(E^2) E is the edge

"Hierholzer's Algorithm with Eulerian Path"

def findITinerary(tickets):
    adj = defaultdict(list)

    tickets.sort(reverse=True)
    for src, dst in tickets:
        adj[src].append(dst)

    route = []

    def dfs(src):
        while adj[src]:
            dst = adj[src].pop()
            dfs(dst)
        route.append(src)

    dfs("JFK")
    return route[::-1]

# Time : O(E log E) where E is the number of tickets
# M : O(E)

'NC 94'
'Min Cost to connnect all points'
'Prims algorithm'


def minCostConnectPoints(points):
    N = len(points)

    adj = { i:[] for i in range(N)} # i : list of [cost, node]

    for i in range(N):
        x1, y1 = points[i]
        for j in range(i + 1, N):
            x2, y2 = points[j]
            dist = abs(x1 - x2) + abs(y2 - y1)
            adj[i].append([dist, j])
            adj[j].append([dist, i])

    totalCost = 0
    minHeap = [[0, 0]]
    visit = set()

    while len(visit) < N:
        cost, i = heapq.heappop(minHeap)
        if i in visit:
            continue
        visit.add(i)
        totalCost += cost

        for neiCost, nei in adj[i]:
            if nei not in visit:
                heapq.heappush(minHeap, [neiCost, nei])

    return totalCost
# T : O(N^2 log N)
# M : O(N^2)


'NC 95'
'Network Delay Time, Dijkstra Algorithm'
import heapq
def networkDelayTime(times, n, k):

    egdes = defaultdict(list)

    for u, v, w in times:
        egdes[u].append((v, w))

    minHeap = [(0, k)]
    visit = set()
    time = 0
    while minHeap:
        t, n1 = heapq.heappop(minHeap)
        if n1 in visit:
            continue
        visit.add(n1)
        time = max(time, t)

        for n2, w in egdes[n1]:
            if n2 not in visit:
                heapq.heappush(minHeap, (w + t, n2))

    return time if len(visit) == n else -1


#T: O( E * log V)


'NC 96'
'Swimming in Rising Water, Dijkstra Algorithm'
def swimInWater(grid):
    N = len(grid)
    visited = set()

    directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]
    minHeap = [((grid[0][0]), 0, 0)]
    while minHeap:
        n, row, col = heapq.heappop(minHeap)
        if row == col == N - 1:
            return n
        if (row, col) in visited:
            continue
        visited.add((row, col))
        for dr, dc in directions:
            r, c = dr + row, dc + col
            if r >= 0 and c >= 0 and r < N and c < N and (r, c) not in visited:
                heapq.heappush(minHeap, (max(grid[r][c], n), r, c))
# T : O( N^2 log N)
# M : O( N^2)

'NC 97'
'Alien Dictionary'

def alienOrder(words):
    adj = { c:set() for w in words for c in w}

    for i in range(len(words) - 1):
        w1, w2 = words[i], words[i + 1]
        minLen = min(len(w1), len(w2))
        if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
            return ""
        for j in range(minLen):
            if w1[j] != w2[j]:
                adj[w1[j]].add(w2[j])
                break
        visited = set()
        path = set() # character already on the current path means a cycle
        res = []

    def dfs(c):
        if c in path:
            return True
        if c in visited:
            return False

        path.add(c)

        for nei in adj[c]:
            if dfs(nei):
                return True

        path.remove(c)
        visited.add(c)
        res.append(c)

        return False

    for c in adj:
        if dfs(c):
            return ""
    res.reverse()
    return "".join(res)

# T : O(L + C + E) where L, C, E are total number of characters,number of distinct characters and number of edges respectively
# M : O(C + E)


'NC 98'
'Cheapest flight within k stops, Bellman Ford Algorithm'


import heapq

def findCheapestPrice(n, flights, src, dst, K):
    adj = {i: [] for i in range(n)}

    for start, end, price in flights:
        adj[start].append((end, price))

    # best[city][flights_used] = cheapest cost for that exact state
    max_flights = K + 1
    best = [[float("inf")] * (max_flights + 1) for _ in range(n)]
    best[src][0] = 0

    # Each heap entry: (total_cost, city, flights_used)
    pq = [(0, src, 0)]

    while pq:
        cost, city, flights_used = heapq.heappop(pq)

        # Ignore an outdated, more expensive entry
        if cost != best[city][flights_used]:
            continue

        # The heap prioritizes the lowest cost
        if city == dst:
            return cost

        # We cannot take more than K + 1 flights
        if flights_used == max_flights:
            continue

        for nei, price in adj[city]:
            new_cost = cost + price
            new_flights = flights_used + 1

            if new_cost < best[nei][new_flights]:
                best[nei][new_flights] = new_cost
                heapq.heappush(
                    pq, (new_cost, nei, new_flights)
                )

    return -1



'SnowFlake OA'













































