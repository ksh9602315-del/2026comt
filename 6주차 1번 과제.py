import random
rnd=random.choice(["앞면","뒷면"])
print('예상동전:',rnd)# 앞뒤 확인용
age=int(input('나이 입력:'))
if age>=16:
    print('야간 대여 가능')
    Event=input('보너스 이벤트! 동전 "앞면"과 "뒷면"을 고르세요!:')
    if (Event==rnd)==True:
        print('축하합니다! 당첨되어서 무료대여입니다!')
    else:
        print('아쉽습니다. 대여료는  1000원 입니다')
    
elif age>9:
    inp=input('보호자 동반(o/x):')
    if inp=="o":
        print('야간 대여 가능')
    else:
        print('야간 대여 불가능')
else:
    print('야간 대여 불가능')
