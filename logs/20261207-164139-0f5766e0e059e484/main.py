def uses_only(w, a):
  return set(w.lower()) <= set(a.lower())


def uses_all(w, r): 
  return set(r.lower()) <= set(w.lower())


def check_word(w, a, r): 
  return len(w) >= 4 and r.lower() in w.lower() and uses_only(w, a)


def word_score(w, a): 
  return (1 if len(w) == 4 else len(w)) + (7 if uses_all(w, a) else 0)


a, r, tot = input().strip(), input().strip(), 0

for _ in range(int(input())):
    w = input().strip()
    s = word_score(w, a) if check_word(w, a, r) else 0
    tot += s
    print(w, s)
print("Total:", tot)