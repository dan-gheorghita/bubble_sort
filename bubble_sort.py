# Read input
n = int(input())
numbers = []
for i in range(n):
    numbers.append(int(input()))

# Bubble sort with swap counting
count = 0
for i in range(n):
  swaps = False
  
  for j in range(n - i - 1):
    if numbers[j] > numbers[j + 1]:
      numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
      swaps = True
      count += 1

  if not swaps:
    break
      
print(' '.join(map(str, numbers)))
print('Swaps:', count)
    