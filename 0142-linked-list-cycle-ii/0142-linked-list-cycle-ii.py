# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        sl = head
        fa = head

        while fa!=None and fa.next != None:
            sl = sl.next
            fa= fa.next.next
            if sl == fa:
                break
        
        if fa==None or fa.next == None:
            return None
        
        sl = head
        while fa != sl:
            sl = sl.next
            fa = fa.next
        return sl
            
        