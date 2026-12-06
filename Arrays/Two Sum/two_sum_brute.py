def two_sum_brute(nums, target):
    n=len(nums)
    for i in range(n):
        for j in range(i+1,n):
            if nums[i]+nums[j]==target:
                return[i,j]

    return None


nums=[2,3,4,5,6]
target=8
result=two_sum_brute(nums, target)
if result:
    print(f"Indices of the two numbers that add up to {target} are: {result}")
