"""배열 기반 최소 힙. push/pop O(log n), peek O(1)."""
class MinHeap:
    def __init__(self): self.data=[]
    def __len__(self): return len(self.data)
    def peek(self):
        if not self.data: raise IndexError('empty heap')
        return self.data[0]
    def push(self,item):
        self.data.append(item); i=len(self.data)-1
        while i>0:
            parent=(i-1)//2
            if self.data[parent]<=self.data[i]: break
            self.data[parent],self.data[i]=self.data[i],self.data[parent]; i=parent
    def pop(self):
        if not self.data: raise IndexError('empty heap')
        result=self.data[0]; last=self.data.pop()
        if self.data:
            self.data[0]=last; i=0
            while i*2+1<len(self.data):
                child=i*2+1
                if child+1<len(self.data) and self.data[child+1]<self.data[child]: child+=1
                if self.data[i]<=self.data[child]: break
                self.data[i],self.data[child]=self.data[child],self.data[i]; i=child
        return result
