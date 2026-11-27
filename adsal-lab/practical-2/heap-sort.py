def take_inputs():
    try:
        nums = input("Enter space separated values:").strip()

        if not nums:
            return None

        nums = [float(item) for item in nums.split()]

    except ValueError:
        return None

    return nums


def heapify(nums, heap_size, root):
    largest = root
    left = 2 * root + 1
    right = 2 * root + 2

    if (left < heap_size) and (nums[left] > nums[largest]):
        largest = left

    if (right < heap_size) and (nums[right] > nums[largest]):
        largest = right

    if largest != root:
        temp = nums[root]
        nums[root] = nums[largest]
        nums[largest] = temp

        heapify(nums, heap_size, largest)


def heap_sort(nums):
    nums_len = len(nums)

    # build max heap
    for root in range(nums_len // 2 - 1, -1, -1):
        heapify(nums, nums_len, root)

    # move max to end and restore heap
    for end in range(nums_len - 1, 0, -1):
        temp = nums[0]
        nums[0] = nums[end]
        nums[end] = temp

        heapify(nums, end, 0)

    return nums


def main():
    nums = take_inputs()
    if nums is None:
        print("Invalid inputs")
        return
    res = heap_sort(nums)
    print(res)


if __name__ == "__main__":
    main()
