def two_sum_optimised(nums, target):
    seen={}
    for i,num in enumerate(nums):
        complement=target-num
        if complement in seen:
            return [seen[complement], i]
        seen[num]=i

    return None


nums=[2,3,4,5,6]
target=8
result=two_sum_optimised(nums, target)
if result:  
    print(f"Indices of the two numbers that add up to {target} are: {result}")
