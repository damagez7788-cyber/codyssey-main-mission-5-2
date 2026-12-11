# 메모리 제한과 LRU 검증

강준권 · tests/test_policy.py의 실제 검증 결과는 evidence/tests.txt입니다.

- 한도 8바이트에서 a=12,b=34를 넣고 GET a 후 c=56을 넣으면 b가 LRU로 제거됩니다. used_memory=6, evicted_keys=1.
- 한글 키 '가'와 값 '나'의 합은 UTF-8 6바이트입니다.
- EXISTS/EXPIRE/TTL/KEYS/DBSIZE/INFO는 LRU 순서를 바꾸지 않는지 검사합니다.
- 기존 값보다 큰 OOM 수정은 값·TTL을 보존합니다. 새 키 OOM도 기존 키·순서·사용량·eviction 카운트를 보존합니다.
- 한도를 줄이면 즉시 LRU 정리하고 0으로 바꾸면 무제한입니다. 음수·소수·문자는 오류입니다.

위 수치는 실제 통과한 자동 검사의 assertion이며 별도 수동 인터페이스 검증은 evidence/repl.txt입니다. used_memory는 과제 정의인 키·값 바이트이고 Python 객체·해시·힙의 실제 프로세스 메모리와 다릅니다.
