def hasDuplicate(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
 
    return False
nums = [int(value) for value in input("Enter some numbers: ").replace(",", " ").split()]
print(hasDuplicate(nums))