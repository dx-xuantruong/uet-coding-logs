def is_perfect_number(x:int) -> bool:
  if x < 2:
    return False
  m = 0
  b = (x // 2)
  for i in range(1,b + 3):
    if x % i == 0:
      m += i
  if m == x:
    return True
  else:
    return False

x = int(input())
print(is_perfect_number(x))