import random

def random_numbers(count, low=0, high=100):
    return [random.randint(low, high) for _ in range(count)]

def bubble_sort(nums):
    n = len(nums)
    for i in range(n):
        for j in range(0, n - i -1):
            if nums[j] > nums[j+1]:
                nums[j], nums[j+1] = nums[j+1], nums[j]
    return nums


def main():
    nums = random_numbers(10)
    skakal_pres_ohen_az_si_propalil_mokasiny = bubble_sort(nums)
    print(skakal_pres_ohen_az_si_propalil_mokasiny)



if __name__ == "__main__":
    main()