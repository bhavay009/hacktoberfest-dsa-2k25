class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        count=0
        curr=head

        while curr:
            curr=curr.next
            count+=1

        a=count//2
        curr=head

        for i in range(a):
            curr=curr.next

        return curr
