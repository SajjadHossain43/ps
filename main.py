def search(self, arr: list[int], target: int) -> int:
    l, r = 0, len(arr) - 1
    mid = (l + r) // 2
    while arr[mid] != target and l < r:
        print(l, r, mid)
        if target < arr[mid]:
            r = mid - 1
        else:
            l = mid + 1
        mid = (l + r) // 2
    return mid if arr[mid] == target else -1

if __name__ == "__main__":
    print(search(None, [-1,0,3,5,9,12], 13))