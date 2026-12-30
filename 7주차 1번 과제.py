import random
Hcount=0 #홈런 횟수
Acount=0 #안타 횟수
coin=int(input('한 게임 비용은 500원 입니다:'))
gamecount=coin//500 #전체 게임 횟수
cost=coin%500# 남은 거스름돈
print(f'거스름 돈:{cost}원')
while gamecount>0: # 야구 게임 횟수
    print(f'야구게임 횟수:{gamecount}')
    count=5
    while count>0: # 한 게임 내에 코드 
        rnd=random.randint(1,9)
        print(f'남은 횟수:{count}')
        print('투수 예측 번호:',rnd)# 번호 확인용 
        swing=int(input('스윙할 위치:'))
        if rnd==swing:
            print('대박 홈런!!!')
            Hcount+=1
        elif rnd+1==swing or rnd-1==swing:
            print('안타 입니다!')
            Acount+=1
        else:
            print('헛스윙이네요ㅠ')
        count-=1
        print()
    gamecount-=1
    print(f'이번 게임 안타 개수{Acount}, 홈런 개수{Hcount}')
    print()    

