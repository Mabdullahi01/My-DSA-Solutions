
'LC 252'
'Meeting Room I'

def canAttendMeetings(intervals):
    intervals.sort()
        
    for i in range(1, len(intervals)):
        if intervals[i][0] < intervals[i - 1][1]:
            return False
    return True

'LC 253'
'Meeting Room II'

import heapq

def minMeetingRooms(intervals):
    
    intervals.sort()
    heap = []
    for i in range(len(intervals)):
        if heap and intervals[i][0] >= heap[0]:
            heapq.heappop(heap)
        heapq.heappush(heap, intervals[i][1])
    return len(heap)