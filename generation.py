import json
import random


spisok_i = []
for i in range(75):

    size = random.randint(100,10000)
    spisok_j = []

    for j in range(size):
        spisok_j.append(random.randint(0,1000))

    spisok_i.append(spisok_j)

with open('tests.json', 'w') as f:
    json.dump(spisok_i, f)