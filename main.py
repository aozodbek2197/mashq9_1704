# 1-mashq
words = ["hi", "hello", "world"]
print(max(words, key=len))
# 2-mashq
d = {"a": 5, "b": 20}
print(max(d, key=d.get))
# 3-mashq
a = {1, 2, 3}
b = {2, 3}
print(a - b)
# 4-mashq
nums = [1, 2, 2, 3, 3]
dup = {x for x in nums if nums.count(x) > 1}
print(list(dup))
# 5-mashq
d = {"a": 3, "b": 1, "c": 2}
print(dict(sorted(d.items(), key=lambda x: x[1])))
