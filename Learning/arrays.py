
def hasDuplicate(nums):
    unique = set(nums)
    if(len(unique) == len(nums)):
        return False
    return True


nums=[1,2,3,1,2,3]
print(hasDuplicate(nums))




