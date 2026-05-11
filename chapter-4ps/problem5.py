s = set()

s.add(20)
s.add(20.0)
s.add("20")

print(s)   # this code output is 20, '20' because in python 20==20.0 -> is true