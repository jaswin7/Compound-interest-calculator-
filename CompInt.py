p = float(input("Principal: "))
r = float(input("Rate (%): ")) / 100
t = float(input("Time (years): "))

amount = p * (1 + r) ** t
ci = amount - p

print("Amount:", amount)
print("Compound Interest:", ci)
