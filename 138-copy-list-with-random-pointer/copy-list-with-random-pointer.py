"""
# Definition for a Node.
class Node:
    def __init__(self, x, next=None, random=None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution(object):
    def copyRandomList(self, head):
        """
        :type head: Node
        :rtype: Node
        """
        if not head:
            return None
        curr=head
        while curr:
            nxt=curr.next
            copy=Node(curr.val,next=nxt)
            curr.next=copy
            curr=nxt
        curr=head
        while curr:
            if curr.random:
                curr.next.random=curr.random.next
            curr=curr.next.next
        copy_head=head.next
        curr=head
        while curr:
            copy=curr.next
            nxt=copy.next
            curr.next=nxt
            copy.next=nxt.next if nxt else None
            curr=nxt
        return copy_head