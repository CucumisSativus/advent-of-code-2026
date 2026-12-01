import sys
from collections import defaultdict

if __name__ == "__main__":
    with open(sys.argv[1], 'r') as file:
        lines = file.readlines()

    id_with_counts = defaultdict(int)

    for l in lines:
        id = int(l.strip())
        id_with_counts[id] = id_with_counts[id] + 1

    l = [a for a in id_with_counts.items()]
    sorted_list = sorted(l, key=lambda x: x[1], reverse=False)

    print(sorted_list)
    result = 1
    for i in range(3):
     result = result * sorted_list[i][0]
    print(result)
