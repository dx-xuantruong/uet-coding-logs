def fib(n: int) -> int:
  a = 0
  b = 1
  for i in range(n):
    a , b = b , b + a
  return a

n = int(input())
print(fib(n))