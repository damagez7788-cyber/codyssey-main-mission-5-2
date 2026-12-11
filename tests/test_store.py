import ast
import json
import shlex
import random
import unittest
from pathlib import Path
from linked_list import LinkedList
from hash_map import HashMap
from min_heap import MinHeap
from commands import Store

class Structures(unittest.TestCase):
    def test_list_middle_and_move(self):
        d=LinkedList();a=d.push_back('a');b=d.push_back('b');c=d.push_back('c')
        d.remove(b);self.assertEqual(list(d),['a','c']);self.assertEqual(list(d.reversed()),['c','a'])
        d.move_to_front(c); self.assertEqual(list(d),['c','a']);self.assertIs(d.tail,a)
        d.remove(c); d.remove(a);self.assertEqual(len(d),0);self.assertIsNone(d.head);self.assertIsNone(d.tail)
        with self.assertRaises(ValueError):d.remove(a)
    def test_collision_delete_and_resize(self):
        m=HashMap(8); keys=[]
        for i in range(100):
            k=str(i)
            if m.hash_key(k)%8==0: keys.append(k)
            if len(keys)==2:break
        m.put(keys[0],'first');m.put(keys[1],'second');self.assertEqual(len(m.buckets),8)
        self.assertEqual(m.get(keys[0]),'first');self.assertEqual(m.get(keys[1]),'second')
        m.delete(keys[0]);self.assertEqual(m.get(keys[1]),'second')
        for i in range(200):m.put(f'key{i}',i)
        for i in range(200):self.assertEqual(m.get(f'key{i}'),i)
        self.assertGreater(len(m.buckets),8);n=len(m);m.put('key1',999);self.assertEqual(len(m),n)
    def test_map_random_against_reference(self):
        rng=random.Random(47);m=HashMap();expected={}
        for _ in range(2000):
            k=str(rng.randrange(50));op=rng.randrange(3)
            if op==0:v=rng.randrange(100);m.put(k,v);expected[k]=v
            elif op==1:self.assertEqual(m.delete(k),k in expected);expected.pop(k,None)
            else:self.assertEqual(m.get(k),expected.get(k))
            self.assertEqual(len(m),len(expected))
    def test_heap(self):
        h=MinHeap()
        for item in [(8,'h'),(2,'b'),(6,'f'),(1,'a'),(3,'c')]:h.push(item)
        self.assertEqual([h.pop() for _ in range(5)],[(1,'a'),(2,'b'),(3,'c'),(6,'f'),(8,'h')])
        with self.assertRaises(IndexError):h.pop()
    def test_forbidden_containers_and_hash(self):
        for path in Path('.').glob('*.py'):
            tree=ast.parse(path.read_text(encoding='utf-8'))
            for n in ast.walk(tree):
                self.assertNotIsInstance(n,(ast.Dict,ast.Set,ast.DictComp,ast.SetComp),str(path))
                if isinstance(n,ast.Call) and isinstance(n.func,ast.Name):self.assertNotIn(n.func.id,('dict','set','hash'),str(path))
                if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute):self.assertNotIn(n.func.attr,('index','count'),str(path))
class Commands(unittest.TestCase):
    def test_six_and_error(self):
        s=Store();self.assertEqual(s.execute('SET name "강 준권"'),'OK');self.assertEqual(s.execute('get name'),'"강 준권"')
        self.assertEqual(s.execute('EXISTS name'),'(integer) 1');self.assertEqual(s.execute('DBSIZE'),'(integer) 1');self.assertIn('"name"',s.execute('KEYS'))
        self.assertEqual(s.execute('DEL name'),'(integer) 1');self.assertEqual(s.execute('DEL name'),'(integer) 0');self.assertEqual(s.execute('GET name'),'(nil)')
        self.assertEqual(s.execute('KEYS'),'(empty array)');self.assertEqual(s.execute('gEt'),"(error) ERR wrong number of arguments for 'gEt' command")
        self.assertEqual(s.execute('Oops'),"(error) ERR unknown command 'Oops'")
    def test_quoted_values_and_invalid_quotes(self):
        s=Store();s.execute("SET 'two words' "+shlex.quote('a '+chr(34)+'quote'+chr(34)));self.assertEqual(json.loads(s.execute("GET 'two words'")),'a '+chr(34)+'quote'+chr(34))
        self.assertIn('error',s.execute('SET a "unterminated'))
if __name__=='__main__':unittest.main()
