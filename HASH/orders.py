orders = [                                                                                                                                                                                                                       
    [103, "홍길동", "서울시 중구 1"],                                                                                                                                                                                            
    [101, "김철수", "부산시 연제구 2"],                                                                                                                                                                                          
    [105, "홍길동", "서울시 중구 1"],                                                                                                                                                                                            
    [102, "홍길동", "서울시 강남구 3"],   # 이름은 같지만 주소가 달라서 따로                                                                                                                                                     
    [104, "김철수", "부산시 연제구 2"],                                                                                                                                                                                          
] 

orders = sorted(orders, key=lambda o: o[0])

maps = {}

for no, name, addr in orders:
    key = (name, addr)
    if key not in maps:
        maps[key] = []
    maps[key].append(no)


print(list(maps.values())) 



