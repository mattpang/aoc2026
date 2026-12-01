from collections import Counter


with open('./data/input-1.txt') as f: 
    lines = Counter(map(int,f.readlines()))


total = 1 
for k,v in lines.most_common(3):
    total*=k
print(total)

# least popular: 
total = 1 
count = 0 
store = [] 
for k,v in lines.most_common():
    store.append(k)

for i in store[::-1][0:3]:
    total*=i
print(total)