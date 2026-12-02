from collections import defaultdict

input = open('input.txt').read()
input = [int(line) for line in input.split('\n')]

d = defaultdict(int)

for val in input:
    d[val] -= 1
    
l = len(input)
max_c = [-l, -l, -l]
max_i = [0, 0, 0]
for k in d.keys():
    if d[k] > max_c[0]:
        
        max_c[1] = max_c[0]
        max_i[1] = max_i[0]
        
        max_c[2] = max_c[1]
        max_i[2] = max_i[1]
        
        max_c[0] = d[k]
        max_i[0] = k
        continue
    if d[k] > max_c[1]:
        
        max_c[2] = max_c[1]
        max_i[2] = max_i[1]
        
        max_c[1] = d[k]
        max_i[1] = k
        continue
    if d[k] > max_c[2]:
        max_c[2] = d[k]
        max_i[2] = k
        continue
print(max_i)
print(max_c)
print(max_i[0] * max_i[1] * max_i[2])