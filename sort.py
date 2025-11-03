import random
random_list = [random.randint(0, 100) for i in range(100)]
random_list1 = random_list.copy()
print('Добрый день, вот неотсортированный список:')
print(random_list)
def bubble_sort(nums):
    swapped = True
    steps = 0
    while swapped:
        swapped = False
        steps += 1
        for i in range(len(nums) - 1):
            if nums[i] < nums[i + 1]:
                nums[i], nums[i + 1] = nums[i + 1], nums[i]
                swapped = True
        print('Шаг', steps,':', nums)
    print('список отсортирован за', steps, 'шагов')
bubble_sort(random_list)
print('Вот готовый отсортированный список (сортировка пузырьком):')
print(random_list)


print('Вот такой же неотсортированный список:')
print(random_list1)
def selection_sort(nums):
    for i in range(len(nums)):
        lowest_index = i
        for j in range(i + 1, len(nums)):
            if nums[j] > nums[lowest_index]:
                lowest_index = j
        nums[i], nums[lowest_index] = nums[lowest_index], nums[i]
        print('Шаг', i+1,':', nums)
    print('список отсортирован за', i+1, 'шагов')
selection_sort(random_list1)
print('Вот готовый отсортированный список(сортировка выборкой):')
print(random_list1)
