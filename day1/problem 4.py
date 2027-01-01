nums=[-2,3,-4]
max_product=nums[0]
min_product=nums[0]
answer=nums[0]
for num in nums[1:]:

    temp_max=max_product

    max_product=max(num,max_product*num,min_product*num)
    min_product=min(num,temp_max*num,min_product*num)

    answer=max(answer,max_product)

print(max_product)