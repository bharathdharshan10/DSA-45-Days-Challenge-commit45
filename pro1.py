#Given an array nums consisting of only 0, 1, or 2. Sort the array in non-decreasing order.

#The sorting must be done in-place, without making a copy of the original array.

#Example 1:
#Input: nums = [1, 0, 2, 1, 0]

#Output: [0, 0, 1, 1, 2]

#Explanation:

#The nums array in sorted order has 2 zeroes, 2 ones and 1 two

nums=[2,0,1,0,2,1,0]
zero_count=0
one_count=0
two_count=0
index=0

for num in nums:
    if num==0:
        zero_count+=1
    elif num==1:
        one_count+=1
    elif num==2:
        two_count+=1
    else:
        print("Invalid input")
        break
for i in range(zero_count):
    nums[index]=0
    index+=1
for i in range(one_count):
    nums[index]=1
    index+=1
for i in range(two_count):
    nums[index]=2
    index+=1

print("Updated array:", nums)