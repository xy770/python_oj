ans = input()
uop = input()
score = 0
for a,u in zip(ans,uop):
    if a == u:
        score += 20
    else:
        score -= 10
        score = max(0, score)
print(score)
