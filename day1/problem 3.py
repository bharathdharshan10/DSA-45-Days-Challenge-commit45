nums=[1,2,1,1,3,2]
count1=0
count2=0
candidate1=None
candidate2=None

for num in nums:
    if num==candidate1:
        count1+=1

    elif num==candidate2:
        count2+=1

    elif count1==0:
        candidate1=num
        count1+=1

    elif count2==0:
        candidate2=num
        count2+=1

    else:
        count1-=1
        count2-=1
result=[]
freq1=0
freq2=0

for num in nums:
    if num==candidate1:
        freq1+=1
    elif num==candidate2:
        freq2+=1

if freq1 > len(nums) // 3:
    result.append(candidate1)
if freq2 > len(nums) // 3:
    result.append(candidate2)

print(result)