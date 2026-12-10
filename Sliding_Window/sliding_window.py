counts = [3, 8, 2, 7, 6, 1, 9, 4]
k = 3

window = sum(counts[:k])          # 첫 창문만 직접 더하기                                                                                                                                                                        
best_sum, best_i = window, 0                                                                                                                                                                                                     
                                                                                                                                                                                                                                   
for i in range(k, len(counts)):                                                                                                                                                                                                  
    window += counts[i] - counts[i - k]   # 들어온 값 더하고, 나간 값 빼기                                                                                                                                                       
    if window > best_sum:                 # > 라서 같으면 앞의 구간 유지                                                                                                                                                         
        best_sum, best_i = window, i - k + 1                                                                                                                                                                                     
                                                                                                                                                                                                                                
print([best_i, best_sum])   # [1, 17]
