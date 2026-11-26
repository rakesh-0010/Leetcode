# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def find_kth_node(self,cur,k):
        while cur!=None and k!=1:
            cur= cur.next
            k-=1
        return cur
    
    def reverse(self,cur):
        prev = None

        while cur!= None:
            new_node =cur.next
            cur.next = prev
            prev =cur
            cur = new_node

        return prev
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        temp= head
        prev_node = None

        while temp !=None:
            kth_node= self.find_kth_node(temp,k)
            if kth_node ==None:
                if prev_node != None:
                    prev_node.next = temp
                    break
            next_node =kth_node.next
            kth_node.next= None
            new_head = self.reverse(temp)
            if head == temp:
                head=new_head
            else:
                prev_node.next = new_head
            prev_node = temp
            temp = next_node
        return head

