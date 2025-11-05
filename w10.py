#25
x = {}
keys = input().split()
values = input().split()
for i in range(len(keys)):
    x[keys[i]] = values[i]
del x['alpha']
del x['delta']
print(x)

#26
park = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
print(park.get('korean'))
print(park.get('english'))

#27
kim = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
x = dict.fromkeys(kim, 100)
print(x)

#28
lee = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
if 'english' in lee:
    del lee['english']
print(lee)

#29
lim = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
print(lim.items())

#30
choi = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
x = {k for k, v in choi.items() if v >= 90}
print(x)

#31
yoo = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
x = yoo.values()
total = sum(x)
count = len(yoo)
print(total / count)
