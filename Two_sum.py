
def twosum(nums, target):
    sum = 0
    arr=[]
    for i in range (len(nums)):
        for j in range(i+1,len(nums)):
            sum = nums[i]+nums[j]
            if sum==target:
                return [i,j]


nums= [3,2,4]
target = 6
print(twosum(nums,target))