def hamming_distance(x: int, y: int) -> int:
  so = 0
  while x > 0 or y > 0:
    if (x%2) != (y%2):
      so += 1
    x //= 2
    y //= 2
  return so

x, y = map(int, input().split())
print(hamming_distance(x, y))