# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []
        resultingLinkedList = ListNode()
        tail = resultingLinkedList

        for i, l in enumerate(lists):
            if l is None:
                continue
            heapq.heappush(heap, (l.val, i, l))

        while heap:
                _, i, currMinNode = heapq.heappop(heap)

                tail.next = currMinNode
                tail = tail.next
                
                lists[i] = currMinNode.next

                if currMinNode.next:
                    heapq.heappush(heap, (currMinNode.next.val, i, currMinNode.next))

        
        return resultingLinkedList.next