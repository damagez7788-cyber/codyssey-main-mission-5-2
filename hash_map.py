"""FNV-1a 64비트 해시 + 별도 체인법. 내장 dict/set/hash 미사용."""
class Entry:
    __slots__=('key','value','next')
    def __init__(self,key,value,next_entry=None):
        self.key=key; self.value=value; self.next=next_entry

class HashMap:
    def __init__(self,capacity=8):
        if capacity<1: raise ValueError('capacity must be positive')
        self.buckets=[None]*capacity; self.size=0
    @staticmethod
    def hash_key(key):
        result=14695981039346656037
        for byte in key.encode('utf-8'):
            result=((result ^ byte)*1099511628211)&0xffffffffffffffff
        return result
    def __len__(self): return self.size
    def get(self,key,default=None):
        entry=self.buckets[self.hash_key(key)%len(self.buckets)]
        while entry is not None:
            if entry.key==key: return entry.value
            entry=entry.next
        return default
    def contains(self,key):
        entry=self.buckets[self.hash_key(key)%len(self.buckets)]
        while entry is not None:
            if entry.key==key: return True
            entry=entry.next
        return False
    def put(self,key,value):
        idx=self.hash_key(key)%len(self.buckets); entry=self.buckets[idx]
        while entry is not None:
            if entry.key==key: entry.value=value; return False
            entry=entry.next
        self.buckets[idx]=Entry(key,value,self.buckets[idx]); self.size+=1
        if self.size/len(self.buckets)>.75: self._resize()
        return True
    def _resize(self):
        old=self.buckets; self.buckets=[None]*(len(old)*2)
        for first in old:
            entry=first
            while entry is not None:
                following=entry.next; idx=self.hash_key(entry.key)%len(self.buckets)
                entry.next=self.buckets[idx]; self.buckets[idx]=entry; entry=following
    def delete(self,key):
        idx=self.hash_key(key)%len(self.buckets); entry=self.buckets[idx]; prev=None
        while entry is not None:
            if entry.key==key:
                if prev is None: self.buckets[idx]=entry.next
                else: prev.next=entry.next
                self.size-=1; return True
            prev=entry; entry=entry.next
        return False
    def items(self):
        for first in self.buckets:
            entry=first
            while entry is not None:
                yield entry.key,entry.value; entry=entry.next
