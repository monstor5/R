a = int(input())
b = int(input())
c = int(input())
p = int(input())

weights = [a, b, c]

# 3 состояния для каждой гири: -1 (слева), 0 (не участвует), 1 (справа)
for mask1 in [-1, 0, 1]:
    for mask2 in [-1, 0, 1]:
        for mask3 in [-1, 0, 1]:
            diff = mask1 * a + mask2 * b + mask3 * c
            if diff == p:
                left = [p] + [w for w, m in zip(weights, [mask1, mask2, mask3]) if m == -1]
                right = [w for w, m in zip(weights, [mask1, mask2, mask3]) if m == 1]
                print(*left)
                print(*right)
                exit()
