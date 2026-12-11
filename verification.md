# 자료구조 실제 검증

강준권 · tests의 자동 검사와 별도로 직접 클래스를 호출한 실제 출력입니다. 충돌 키는 직접 FNV-1a를 계산해 같은 초기 버킷에 들어가는 서로 다른 키를 찾았습니다. 리사이즈 후 전 항목 보존, 중간 삭제·이동 후 양방향 연결, 최소 힙 순서를 확인합니다.

```text
middle delete: ['a', 'c'] ['c', 'a']
move front: ['c', 'a'] ['a', 'c']
collision keys: ['5', '14'] bucket: 0 values: first second
remaining: second
resized buckets: 64 preserved: True
heap: [(1, 'a'), (2, 'b'), (3, 'c'), (6, 'f'), (8, 'h')]
```

해시맵은 평균 O(1), 최악 O(n), 연결 노드 삭제·이동은 O(1), 힙 삽입·삭제는 O(log n)입니다. 구현·AI 지원 범위는 README에 설명했습니다.
