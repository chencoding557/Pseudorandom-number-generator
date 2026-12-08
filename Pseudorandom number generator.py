#AUTHOR: Yichen Zhao

from random import randint
pulls = 0
total_sixes = 0

#total pulls = range1 * range 2
for batches in range(40):
  count_sixes = 0
  for pulls_per_batch in range(10):
    random_number = randint(1,6)
    pulls += 1
    if random_number == 6:
      count_sixes += 1
      total_sixes += 1
  print(f'Number of sixes in this batch= {count_sixes}')

print(' ')
print(f'Total number of pulls= {pulls}')
print(f'Total number of sixes counted= {total_sixes}')
print(f'Chance of pulling 6 in {pulls} pulls= {total_sixes / pulls * 100}%')
