# 실행과 실제 REPL 기록

강준권 · `python3 main.py`는 명령 대기 프로그램을 실행하고 quit로 끝냅니다. 입력·출력 원문은 아래와 같습니다. 구현 설명과 각 응답 의미는 README에서 확인합니다.

```text
Actual input:
CONFIG SET maxmemory 6
SET a 12
SET b 34
GET a
SET c 56
GET b
INFO memory
EXPIRE c 2
TTL c
SET c new
TTL c
quit

Actual output:
mini-redis> OK
mini-redis> OK
mini-redis> OK
mini-redis> "12"
mini-redis> OK
mini-redis> (nil)
mini-redis> used_memory:6
maxmemory:6
evicted_keys:1
mini-redis> (integer) 1
mini-redis> (integer) 2
mini-redis> OK
mini-redis> (integer) -1
mini-redis> 
```
