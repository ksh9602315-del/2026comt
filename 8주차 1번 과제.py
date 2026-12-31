#총 과제 점수A~F학점 만들기 각 점수 범위 10점(ex:A는 90이상, B는 80이상..,F는 60미만)
def sumbit_assignment(on_time, late_min, has_comment, penalty):
    sum=0     #총 합산 점수
    penalty_num=10
    if on_time== True:#정시에 제출했으면 환산점수 50점
        sum+=50
    else:
        sum+=30      #지각시간  제출 시 30점(지각하면 처음부터 20점 감점)에서 지각 시간에 따라 감점
        late_min=int(late_min/10)+1 #지각 시 1점 감점하고 이후 10분마다 1점씩 추가 감점
        if late_min> 10:   #만약 100분이상이면 기본점수 20점만
            late_min=10
        sum-=late_min
    if has_comment==True: #주석을 통한 본인생각 작성 시 40점, 미작성 시 25점
        sum+=40
    else:
        sum+=25
    penalty_num-=penalty
    sum+=penalty_num
    
    if sum>=90:
        return 'A'
    
    elif sum>=80:
        return 'B'
    
    elif sum>=70:
        return 'C'
    
    elif sum>=60:
        return 'D'
    
    else:
        return 'F'
    
    
print(sumbit_assignment(True, 0, True, 8))
