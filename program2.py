from typing import List, Tuple


def program2(n: int, k: int, values: List[int]) -> Tuple[int, List[int]]:
    """
    Solution to Program 2
    
    Parameters:
    n (int): number of vaults
    k (int): no two chosen vaults are within k positions of each other
    values (List[int]): the values of the vaults

    Returns:
    int:  maximal total value
    List[int]: the indices of the chosen vaults(1-indexed)
    """
    left, right = 0, n - 1
    total, pick_list = 0, []
    left_list, right_list = [], []

    while left <= right:
        # print(left, right)
        if values[left] < values[right]:
            right_list.append(right + 1)
            total += values[right]
            right -= k + 1
        else:
            left_list.append(left + 1)
            total += values[left]
            left += k + 1

    pick_list = left_list + right_list[::-1]
        
    return total, pick_list


if __name__ == '__main__':
    n, k = map(int, input().split())
    values = list(map(int, input().split()))

    m, indices = program2(n, k, values)

    print(m)
    for i in indices:
        print(i)