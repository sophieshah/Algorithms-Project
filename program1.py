from typing import List, Tuple


def program1(n: int, k: int, values: List[int]) -> Tuple[int, List[int]]:
    """
    Solution to Program 1
    
    Parameters:
    n (int): number of vaults
    k (int): no two chosen vaults are within k positions of each other
    values (List[int]): the values of the vaults

    Returns:
    int:  maximal total value
    List[int]: the indices of the chosen vaults(1-indexed)
    """
    # chooses the last value in the list
    indexes, total = [], 0

    # loops through the list of values starting from the end of the list to the beginning
    for i in range(len(values) - 1, -1, -k-1):
        indexes.append(i + 1)
        total += values[i]
        
    returned_list = indexes[::-1]
    return total,returned_list


if __name__ == '__main__':
    n, k = map(int, input().split())
    values = list(map(int, input().split()))

    m, indices = program1(n, k, values)

    print(m)
    for i in indices:
        print(i)