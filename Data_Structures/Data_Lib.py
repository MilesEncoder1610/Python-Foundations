class Node:    #The Building Block For The Linked List, Modified Such that Both types can be created together without any hassle
    def __init__(self,value,next=None,prev=None):
        self.value=value
        self.next=next
        self.prev=prev
                                        
class SingleLinkedList:     #The Primitve Linked-List with the head-address only; O(1) for head, O(n) for tail
    def __init__(self):
        self.head=None
        self.size=0    
    def __str__(self):        #Printing Linked-List through print()
        temp=self.head
        ele=[]
        while(temp):
            ele.append(temp.value)
            temp=temp.next
        return "->".join(str(a) for a in ele)
    def InsertFront(self,ele):     #Insertion at The Front
        self.Insert_at(1,ele)
    def InsertBack(self,ele):      #Insertion at The Back
        self.Insert_at(self.size+1,ele)
    def Insert_at(self,pos,ele):   #Insertion at desired Position
        temp=self.head
        if(pos==1):
            self.head=Node(ele,self.head)
            self.size+=1
            return
        for _ in range(pos-2):
            temp=temp.next
        temp.next=Node(ele,temp.next)
        self.size+=1
    def Delete_Front(self):      #Deletion at The Front
        if(self.isEmpty()): return None
        self.head=self.head.next
        self.size-=1
    def Delete_value(self,key):  #Deletion By-Value
        temp=self.head
        if(self.isEmpty()):   return
        if(temp.value==key):
            return self.Delete_Front()
        while(temp.next):
            if(temp.next.value==key):
                temp.next=temp.next.next
                self.size-=1
                return
            temp=temp.next
    def Size(self):              #Number of Elements
        return self.size
    def isEmpty(self):           #Check for UnderFlow
        return self.size==0
    def Search(self,key):        #Check for Element
        temp=self.head
        while(temp):
            if(key==temp.value):
                return True
            temp=temp.next
        return False

class DoubleLinkedList:     #The Good Linked-List with both head and tail addresses; O(1) on both ends!
    def __init__(self):
        self.head=None
        self.tail=None
        self.size=0
    def __str__(self):      #Printing Linked-List through print()
        temp=self.head
        list1=[]
        while(temp!=None):
            list1.append(temp.value)
            temp=temp.next
        return " ".join(str(ele) for ele in list1)
    def InsertFront(self,ele):         #Inserting to Head
        self.head=Node(ele,self.head)
        if(self.head.next):
            self.head.next.prev=self.head
        else:
            self.tail=self.head
        self.size+=1
    def InsertBack(self,ele):          #Inserting to Tail 
        self.tail=Node(ele,None,self.tail)
        if(self.tail.prev):
            self.tail.prev.next=self.tail
        else:
            self.head=self.tail
        self.size+=1
    def Delete_Front(self):            #Deleting from Head
        if(self.isEmpty()):  return
        val=self.head.value
        self.head=self.head.next
        if(self.head):
            self.head.prev=None
        else:
            self.tail=self.head
        self.size-=1
        return val
    def Delete_Back(self):             #Deleting from Tail
        if(self.isEmpty()):  return
        val=self.tail.value
        self.tail=self.tail.prev
        if(self.tail):
            self.tail.next=None
        else:
            self.head=self.tail
        self.size-=1
        return val
    def PeekFront(self):               #Accessing Elements
        return self.head.value if self.head else None
    def PeekBack(self):
        return self.tail.value if self.tail else None
    def isEmpty(self):      #UnderFlow Check
        return self.size==0
    def Size(self):         #Count of Elements
        return self.size
class Deque:      #Double-Ended Queue, Directly Implemented from above Linked-List(Double-Ended)
    def __init__(self,Length=None):
        self.deque=DoubleLinkedList()
        self.length=Length
    def Size(self):
        return self.deque.Size()
    def UnderFlow(self):
        return self.deque.isEmpty()
    def OverFlow(self):
        return self.deque.Size()==self.length
    def InsertFront(self,ele):
        print("OverFlow Error!") if self.OverFlow() else self.deque.InsertFront(ele)
    def InsertRear(self,ele):
        print("OverFlow Error!") if self.OverFlow() else self.deque.InsertBack(ele)
    def DeletionFront(self):
        return print("UnderFlow Error!") if self.UnderFlow() else self.deque.Delete_Front()
    def DeletionBack(self):
        return print("UnderFlow Error!") if self.UnderFlow() else self.deque.Delete_Back()
    def GetFront(self):
        return self.deque.PeekFront()
    def GetBack(self):
        return self.deque.PeekBack()
class _Base:      #Base-Wrapper for Stacks-and-Queues
    def __init__(self,Length=None):
        self.deq=Deque(Length)
        self.Size=self.deq.Size
        self.UnderFlow=self.deq.UnderFlow
        self.OverFlow=self.deq.OverFlow
class Queue(_Base):  #Data Structure with FIFO, Back-Insertion and Front-Deletion
    def __init__(self,Length=None):
        super().__init__(Length)
        self.Enqueue=self.deq.InsertFront
        self.Dequeue=self.deq.DeletionBack
        self.Peek=self.deq.GetBack
class Stack(_Base):  #Data Structure with LIFO, Top Insertion-&-Deletion
    def __init__(self, Length=None):
        super().__init__(Length)
        self.Push=self.deq.InsertFront
        self.Pop=self.deq.DeletionFront
        self.Top=self.deq.GetFront