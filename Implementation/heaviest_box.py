# 문제: 가장 무거운 상자 (브론즈 4)
# 상자 N 개가 줄지어 있고 각 상자의 무게가 주어집니다.
# 가장 무거운 상자의 무게와 그 상자가 몇 번째인지 출력하세요.
# 가장 무거운 상자가 여러 개면 가장 앞(번호가 작은) 상자를 고릅니다. 번호는 1부터 셉니다.

"""
입력:
5
3 9 2 9 4
출력:
9
2
"""

# def main():
#     input()
#     boxes = list(map(int, input().split()))
#     counter = {}
#     max_key = max(boxes)
    
#     for key, value in enumerate(boxes):
#         if value not in counter:                                                                                                                                                                                                         
#             counter[value] = []                                                                                                                                                                                                          
#         counter[value].append(key + 1) 
      
#     return (max_key, counter[max_key])


# if __name__ == "__main__":
#     result = main()
#     print(result[0])
#     print(result[1][0])


def main():                                                                                                                                                                                                                      
    input()                                                                                                                                                                                                                      
    boxes = list(map(int, input().split()))                                                                                                                                                                                      
    heaviest = max(boxes)                                                                                                                                                                                                        
    print(heaviest)                                                                                                                                                                                                              
    print(boxes.index(heaviest) + 1)                                                                                                                                                                                             
                                                                                                                                                                                                                                   
                                                                                                                                                                                                                                   
if __name__ == "__main__":                                                                                                                                                                                                       
    main()
