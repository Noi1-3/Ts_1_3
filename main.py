t1 = (1, 2, 3, 4, 5)
t2 = (0, 2, 3, 9, 5)
t3 = (7, 2, 3, 8, 5)

s1 = set(t1)
s2 = set(t2)
s3 = set(t3)

in_all = s1 & s2 & s3
print(f"Есть во всех: {in_all}")

only_first = s1 - (s2 | s3)
only_second = s2 - (s1 | s3)
only_third = s3 - (s1 | s2)
print(f"Только в первом: {only_first}")
print(f"Только во втором: {only_second}")
print(f"Только в третьем: {only_third}")

same_pos = [x for x, y, z in zip(t1, t2, t3) if x == y == z]
print(f"На тех же позициях: {same_pos}")