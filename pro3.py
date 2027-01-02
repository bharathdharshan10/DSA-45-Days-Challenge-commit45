#permutation

nums=[1,2,3]
final_op=[]

def backtrack(current,rem):
    if len(rem)==0:
        final_op.append(current)
        return
    for i in range(len(rem)):
        new_current=current+[rem[i]]
        new_rem=rem[:i]+rem[i+1:]
        backtrack(new_current,new_rem)

backtrack([],nums)
print(final_op)

    

