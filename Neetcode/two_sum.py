def twoSum(nums, target):
    seen = {}
    for i in range(len(nums)):
        if(target - nums[i] in seen):
            return {i, seen[target-nums[i]]}
        else:
            seen[nums[i]] = i

    return seen








nums = [2,7,11,15]
target = 9
print(twoSum(nums, target))