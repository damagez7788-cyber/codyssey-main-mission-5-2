import unittest
from policy import ExpiringStore

class Policies(unittest.TestCase):
    def setUp(self):
        self.now=100.;self.s=ExpiringStore(lambda:self.now)
    def x(self,line):return self.s.execute(line)
    def test_utf8_and_lru(self):
        self.x('CONFIG SET maxmemory 8');self.x('SET a 12');self.x('SET b 34');self.x('GET a');self.x('SET c 56')
        self.assertEqual(self.x('GET b'),'(nil)');self.assertEqual(self.s.used_memory,6);self.assertEqual(self.s.evicted_keys,1)
        self.x('SET 가 나');self.assertLessEqual(self.s.used_memory,8);self.assertEqual(self.s.values.get('가').size,6)
    def test_only_set_get_touch(self):
        self.x('CONFIG SET maxmemory 4');self.x('SET a 1');self.x('SET b 2');self.x('EXISTS a');self.x('EXPIRE a 10');self.x('TTL a');self.x('KEYS');self.x('DBSIZE');self.x('INFO memory');self.x('SET c 3')
        self.assertEqual(self.x('GET a'),'(nil)')
    def test_failed_overwrite_preserves_value_and_ttl(self):
        self.x('SET a old');self.x('EXPIRE a 5');self.x('CONFIG SET maxmemory 4')
        self.assertIn('OOM',self.x('SET a too-long'));self.assertEqual(self.x('GET a'),'"old"');self.assertEqual(self.x('TTL a'),'(integer) 5')
    def test_expiry_and_ceil(self):
        self.x('SET a v');self.x('EXPIRE a 2');self.now+=.01;self.assertEqual(self.x('TTL a'),'(integer) 2')
        self.now+=1;self.assertEqual(self.x('TTL a'),'(integer) 1');self.now+=1
        self.assertEqual(self.x('GET a'),'(nil)');self.assertEqual(self.x('DBSIZE'),'(integer) 0');self.assertEqual(self.s.used_memory,0);self.assertEqual(self.s.evicted_keys,0)
    def test_stale_expiry_update_delete_recreate(self):
        self.x('SET a v');self.x('EXPIRE a 1');self.x('EXPIRE a 10');self.now+=2;self.assertEqual(self.x('GET a'),'"v"')
        self.x('DEL a');self.x('SET a new');self.x('EXPIRE a 20');self.now+=9;self.assertEqual(self.x('GET a'),'"new"')
    def test_overwrite_clears_expiry_and_nonpositive(self):
        self.x('SET a v');self.x('EXPIRE a 1');self.x('SET a new');self.now+=3;self.assertEqual(self.x('TTL a'),'(integer) -1')
        self.assertEqual(self.x('EXPIRE a 0'),'(integer) 1');self.assertEqual(self.x('TTL a'),'(integer) -2');self.assertEqual(self.x('EXPIRE absent 1'),'(integer) 0')
    def test_lower_limit_and_unlimited(self):
        for key in ['a','b','c']:self.x(f'SET {key} 1')
        self.x('CONFIG SET maxmemory 2');self.assertEqual(self.s.evicted_keys,2);self.assertEqual(self.x('GET c'),'"1"')
        self.x('CONFIG SET maxmemory 0');self.x('SET long 123456789');self.assertGreater(self.s.used_memory,2)
        for bad in ['-1','x','1.5']:self.assertIn('out of range',self.x(f'CONFIG SET maxmemory {bad}'))
    def test_new_oversized_value_does_not_evict(self):
        self.x('CONFIG SET maxmemory 4');self.x('SET a 1');self.x('SET b 2')
        before=list(self.s.lru)
        self.assertIn('OOM',self.x('SET new too-long'))
        self.assertEqual(self.s.used_memory,4);self.assertEqual(self.s.evicted_keys,0)
        self.assertEqual(list(self.s.lru),before);self.assertFalse(self.s.values.contains('new'))
    def test_every_command_cleans_and_arity(self):
        self.x('SET a v');self.x('EXPIRE a 1');self.now+=2;self.x('BOGUS');self.assertEqual(len(self.s.values),0)
        self.assertIn("'eXpIrE'",self.x('eXpIrE a'));self.assertEqual(self.x('QUIT'),'__EXIT__')
if __name__=='__main__':unittest.main()
