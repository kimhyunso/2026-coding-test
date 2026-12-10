from collections import deque

stocks = [['L2', '20260301', 5], ['L1', '20260115', 3], ['L3', '20260301', 4]]
orders = [4, 10, 6]

que = deque(sorted(stocks, key=lambda s: (s[1], s[0])))

max_qty = sum(stock[2] for stock in stocks) 

result = []    

for order in orders:                                                                                                                                                                                                             
      if order <= max_qty:                                                                                                                                                                                                         
          max_qty -= order                                                                                                                                                                                                         
          alloc = []
          while order > 0:                                                                                                                                                                                                         
              lot = que[0]
              use = min(lot[2], order)                                                                                                                                                                                             
              lot[2] -= use                                                                                                                                                                                                        
              order -= use                                                                                                                                                                                                   
              alloc.append([lot[0], use])                                                                                                                                                                                  
              if lot[2] == 0:                                                                                                                                                                                                      
                  que.popleft()                                                                                                                                                                                                      
          result.append(alloc)                                                                                                                                                                                                     
      else:                                                                                                                                                                                                                        
          result.append([])                # 4번                                                                                                                                                                                   
                                                                                                                                                                                                                                   
            
    
print(result)
    

    

