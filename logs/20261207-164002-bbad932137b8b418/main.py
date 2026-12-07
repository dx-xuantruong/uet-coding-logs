def sum_of_digits(n: int) -> int:
  tong = 0
  a = str(n)
  for i in a:
    tong += int(i)
  return tong
n = int(input())
print(sum_of_digits(n))