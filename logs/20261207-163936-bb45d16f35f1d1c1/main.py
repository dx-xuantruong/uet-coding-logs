def is_prime_number(x:int) -> bool:
  if x < 2:
    return False
  elif x == 2:
    return True
  b = int(x**(1/2))
  for i in range(2,b+1):
    if x % i == 0:
      return False
  return True

x = int(input())
print(is_prime_number(x))