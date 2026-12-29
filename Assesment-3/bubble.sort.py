nums=[20,10,21,2,1,33]
for i in range(len(nums)-1):
        for j in range(len(nums)-1-i):
                if nums[j]>=nums[j+1]:
                        temp=nums[j]
                        nums[j]=nums[j+1]
                        nums[j+1]=temp
                        
print(nums)
                        