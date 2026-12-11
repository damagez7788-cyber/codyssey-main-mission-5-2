"""UTF-8 바이트 한도 + O(1) LRU + 버전이 있는 만료 힙."""
import math
import time
from linked_list import LinkedList
from min_heap import MinHeap
from commands import Store,integer,quoted,arity

class Record:
    __slots__=('value','node','expires','version','size')
    def __init__(self,value,node,size):
        self.value=value; self.node=node; self.size=size; self.expires=None; self.version=0

class ExpiringStore(Store):
    def __init__(self,clock=time.monotonic):
        super().__init__(); self.clock=clock; self.lru=LinkedList(); self.expiry=MinHeap()
        self.used_memory=0; self.maxmemory=0; self.evicted_keys=0; self.version=0
    def before_command(self):
        now=self.clock()
        while len(self.expiry) and self.expiry.peek()[0]<=now:
            deadline,version,key=self.expiry.pop(); record=self.values.get(key)
            if record is not None and record.version==version and record.expires==deadline:
                self.delete_value(key)
    def delete_value(self,key):
        record=self.values.get(key)
        if record is None: return False
        self.used_memory-=record.size; self.lru.remove(record.node); self.values.delete(key)
        return True
    def _evict(self):
        while self.maxmemory and self.used_memory>self.maxmemory:
            self.delete_value(self.lru.tail.value); self.evicted_keys+=1
    def set_value(self,key,value):
        size=len(key.encode('utf-8'))+len(value.encode('utf-8'))
        if self.maxmemory and size>self.maxmemory:
            return "(error) OOM command not allowed when used_memory > 'maxmemory'"
        self.delete_value(key)
        record=Record(value,self.lru.push_front(key),size)
        self.values.put(key,record); self.used_memory+=size; self._evict(); return 'OK'
    def get_value(self,key):
        record=self.values.get(key)
        if record is None: return '(nil)'
        self.lru.move_to_front(record.node); return quoted(record.value)
    def extra_command(self,cmd,original,args):
        if cmd=='CONFIG':
            if len(args)!=4: return arity(original)
            if args[1].upper()!='SET' or args[2].lower()!='maxmemory': return '(error) ERR unsupported CONFIG option'
            try: value=int(args[3])
            except ValueError: return '(error) ERR value is not an integer or out of range'
            if value<0: return '(error) ERR value is not an integer or out of range'
            self.maxmemory=value; self._evict(); return 'OK'
        if cmd=='INFO':
            if len(args)!=2: return arity(original)
            if args[1].lower()!='memory': return '(error) ERR unsupported INFO section'
            return f'used_memory:{self.used_memory}\nmaxmemory:{self.maxmemory}\nevicted_keys:{self.evicted_keys}'
        if cmd=='EXPIRE':
            if len(args)!=3: return arity(original)
            try: seconds=int(args[2])
            except ValueError: return '(error) ERR value is not an integer or out of range'
            record=self.values.get(args[1])
            if record is None: return integer(0)
            if seconds<=0: self.delete_value(args[1]); return integer(1)
            self.version+=1; record.version=self.version; record.expires=self.clock()+seconds
            self.expiry.push((record.expires,record.version,args[1])); return integer(1)
        if cmd=='TTL':
            if len(args)!=2: return arity(original)
            record=self.values.get(args[1])
            if record is None: return integer(-2)
            if record.expires is None: return integer(-1)
            return integer(max(0,math.ceil(record.expires-self.clock())))
        return super().extra_command(cmd,original,args)
