class Node:
    def __init__(self,value,next=None,prev=None):
        self.value=value
        self.next=next
        self.prev=prev
class SingleLinkedList:
    def __init__(self):
        self.head=None
        self.size=0
    def isEmpty(self):
        return self.size==0
    def InsertFront(self,ele):
        self.head=Node(ele,self.head)
        self.size+=1
    def Display(self):
        temp=self.head
        ele=[]
        while(temp):
            ele.append(temp.value)
            temp=temp.next
        print("->".join(str(a) for a in ele))
    def InsertBack(self,ele):
        temp=self.head
        if self.isEmpty():
            return self.InsertFront(ele)
        while(temp.next):
            temp=temp.next
        temp.next=Node(ele)
        self.size+=1
    def Delete_Front(self):
        if(self.isEmpty()): return
        self.head=self.head.next
        self.size-=1
    def Size(self):
        return self.size
    def Search(self,key):
        temp=self.head
        while(temp):
            if(key==temp.value):
                return True
            temp=temp.next
        return False
    def Insert_at(self,pos,data):
        temp=self.head
        if(pos==1):
            return self.InsertFront(data)
        for _ in range(pos-2):
            temp=temp.next
        temp.next=Node(data,temp.next)
        self.size+=1
    def delete_value(self,key):
        temp=self.head
        if(self.isEmpty()):
            return
        if(temp.value==key):
            return self.Delete_Front()
        while(temp.next):
            if(temp.next.value==key):
                temp.next=temp.next.next
                self.size-=1
                return
            temp=temp.next
class DoubleLinkedList:
    def __init__(self):
        self.head=None
        self.tail=None
        self.size=0
    def isEmpty(self):
        return self.size==0
    def Size(self):
        return self.size
    def InsertFront(self,ele):
        self.head=Node(ele,self.head)
        if(self.head.next):
            self.head.next.prev=self.head
        else:
            self.tail=self.head
        self.size+=1
    def InsertBack(self,ele):
        self.tail=Node(ele,None,self.tail)
        if(self.tail.prev):
            self.tail.prev.next=self.tail
        else:
            self.head=self.tail
        self.size+=1
    def Delete_Front(self):
        if(self.isEmpty()):  return
        val=self.head.value
        self.head=self.head.next
        if(self.head):
            self.head.prev=None
        else:
            self.tail=self.head
        self.size-=1
        return val
    def Delete_Back(self):
        if(self.isEmpty()):  return
        val=self.tail.value
        self.tail=self.tail.prev
        if(self.tail):
            self.tail.next=None
        else:
            self.head=self.tail
        self.size-=1
        return val
    def Display(self):
        temp=self.head
        list1=[]
        while(temp!=None):
            list1.append(temp.value)
            temp=temp.next
        print(" ".join(str(ele) for ele in list1))
    def PeekFront(self):
        return self.head.value if self.head else None
    def PeekBack(self):
        return self.tail.value if self.tail else None
class Deque:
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
class _Base:
    def __init__(self,Length=None):
        self.deq=Deque(Length)
        self.Size=self.deq.Size
        self.UnderFlow=self.deq.UnderFlow
        self.OverFlow=self.deq.OverFlow
class Queue(_Base):
    def __init__(self,Length=None):
        super().__init__(Length)
        self.Enqueue=self.deq.InsertFront
        self.Dequeue=self.deq.DeletionBack
        self.Peek=self.deq.GetBack
class Stack(_Base):
    def __init__(self, Length=None):
        super().__init__(Length)
        self.Push=self.deq.InsertFront
        self.Pop=self.deq.DeletionFront
        self.Top=self.deq.GetFront
