def max_sum(n,k):
    current = 0
    if 0 < k <= len(n):
        for i in range(k):
            current += n[i]
        result = current 
        for i in range(k,len(n)):
            current = current - n[i-k] + n[i]
            if current > result:
                result = current
        return result
    else:
        return f"Error!! sum of {k} values is not possible here"
print(max_sum([2, 1,5,3,7],4))