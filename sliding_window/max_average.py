def max_average(nums,k):
    current = 0
    if 0 < k <= len(nums):
        for i in range(k):
            current += nums[i]
        total = current
        for i in range(k,len(nums)):
            current = current + nums[i] - nums[i-k]
            if current > total:
                total = current
        return total / k
    else:
        return f"Error!! average of {k} values is not possible here"
print(max_average([1, 12, -5, -6, 50, 3],4))