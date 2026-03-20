from typing import List
import heapq

def topkfrequent(nums: List[int], k: int) -> List[int]:
    # Count frequencies
    freq = {}
    for num in nums:
        freq[num] = freq.get(num, 0) + 1

    # Use minimum heap
    heap = []

    for num, count in freq.items():
        heapq.heappush(heap, (count, -num))
        
        if len(heap) > k:
            heapq.heappop(heap)

    # Extract elements
    result = []
    while heap:
        result.append(-heapq.heappop(heap)[1])

    # Reverse to get correct order
    # highest frequency first
    return result[::-1]    
