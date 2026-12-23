def Bubble_sort():
        nums=[11,10,25,21,3,5]
        print("Original Array:",nums)
        for i in range(len(nums)-1):
                for j in range(len(nums)-1-i):
                        if nums[j]>nums[j+1]:
                                temp=nums[j]
                                nums[j]=nums[j+1]
                                nums[j+1]=temp
        print("Sorted Array:",nums)
Bubble_sort()