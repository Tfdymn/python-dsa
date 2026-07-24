def min_length(nums,target):
    first = 0
    sum = 0
    current = len(nums) + 1
    for i in range(len(nums)) :
        sum += nums[i]  
        while sum >= target:
            sum -= nums[first]
            current1 = i + 1 - first  
            if current1 < current:
                current = current1            
            first += 1  
    if current == len(nums) + 1:
        return 0
    return current 
print(min_length([2, 4, 3, 3, 2, 2],7))  