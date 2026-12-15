HASH 핵심

1. dict 는 키로 값을 바로 찾는다 (O(1)). 리스트를 처음부터 훑는 O(N) 대신 쓴다.
2. 처음 보는 키 확인: key not in d  또는  d.get(key) 가 None
3. `A and B`, `A or B` 는 앞에서 결과가 정해지면 뒤를 계산하지 않는다.
   → key not in d or d[key] ... 처럼 쓰면 키가 없을 때 d[key] 를 읽지 않아 KeyError 가 안 난다. (dedup.py)
4. 여러 값을 묶어 키로 쓸 때는 튜플: d[(이름, 주소)] (리스트는 키가 안 된다) (orders.py)
5. 같은 키끼리 모으기: if key not in d: d[key] = [] 다음 d[key].append(x)
   (collections.defaultdict(list) 로 줄일 수 있다)
6. 개수 세기: collections.Counter
