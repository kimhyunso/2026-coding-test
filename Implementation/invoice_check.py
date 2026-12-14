# 문제: 송장번호 검사 (브론즈 3)
# 송장번호가 올바른지 검사합니다. 올바른 송장번호는 다음을 모두 만족합니다.
#
# 1. 길이가 정확히 12자
# 2. 모두 숫자
# 3. 앞 11자리 숫자의 합을 10 으로 나눈 나머지 = 마지막(12번째) 숫자

"""
입력:
4
123456789016
123456789010
12345
12345678901A
출력:
YES
NO
NO
NO
"""

def main():
    loop = int(input())
    for _ in range(loop):
        invoice = input()
        if len(invoice) == 12 and invoice.isdigit():
            lists = list(invoice)
            last_num = lists.pop()
            if int(last_num) == (sum(map(int, lists)) % 10):
                print('YES')
                continue      
        print('NO')

    
if __name__ == "__main__":
    main()
