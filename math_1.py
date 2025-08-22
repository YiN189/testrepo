def idk(nums, target):
    ans = []
    tt = len(nums)
    for i in range(tt-1):  # You only need to go till tt-1, not tt-2
        for j in range(i+1, tt):  # j should start from i+1 to avoid repeating the same index
            if nums[i] + nums[j] == target:
                ans_1 = i
                ans_2 = j
                ans.append(ans_1)
                ans.append(ans_2)
    return ans

ans = idk([3, 4, 2], 6)
print(ans)

