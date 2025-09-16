# -*- coding: utf-8 -*-
"""
구구단 출력 프로그램
사용자로부터 단수를 입력받아 해당 단의 구구단을 출력합니다.
"""

def print_gugudan(dan):
    """
    주어진 단수의 구구단을 출력하는 함수
    
    Args:
        dan (int): 구구단 단수 (1-9)
    """
    print(f"\n=== {dan}단 ===")
    for i in range(1, 10):
        result = dan * i
        print(f"{dan} × {i} = {result}")
    print("=" * 15)

def main():
    """메인 함수"""
    print("구구단 프로그램입니다!")
    
    while True:
        try:
            # 사용자로부터 단수 입력받기
            dan = int(input("\n몇 단을 출력할까요? (1-9, 종료하려면 0): "))
            
            # 종료 조건
            if dan == 0:
                print("프로그램을 종료합니다.")
                break
            
            # 유효한 범위 확인
            if 1 <= dan <= 9:
                print_gugudan(dan)
            else:
                print("1부터 9까지의 숫자를 입력해주세요.")
                
        except ValueError:
            print("숫자만 입력해주세요.")
        except KeyboardInterrupt:
            print("\n\n프로그램이 중단되었습니다.")
            break

if __name__ == "__main__":
    main()