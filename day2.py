#practivce two sum logic
def twoSum(nums,target):
    seen={}
    for i,num in enumerate(nums):
        diff = target - num
        if diff in seen:
            return [seen[diff],i]
        seen[num] = i

print(twoSum([2,7,11,15],9)) #should print [0,1]
print(twoSum([3,2,4],6))    #should print [1,2]
print(twoSum([3,3],6))  #should print [0,1]