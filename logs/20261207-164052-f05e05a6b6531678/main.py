def is_isomorphic(a: str, b: str) -> bool:
  if len(a) != len(b):
    return False
  
  ab = {}
  ba = {}

  for A , B in zip(a,b):
    if A in ab and ab[A] != B:
      return False
    if B in ba and ba[B] != A:
      return False
    ab[A] = B
    ba[B] = A

  return True

a, b = input().split()
print(is_isomorphic(a, b))