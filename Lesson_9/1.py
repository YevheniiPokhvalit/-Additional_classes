teams = [("NaVi", 12, 36), ("Monte", 10, 30), ("Fnatic", 8, 24), ("Vitality", 14, 42)]

teams_sort = sorted(teams, key = lambda n: n[2], reverse=True)
print(teams_sort)
print()

win_min = min(teams, key = lambda n: n[1])
print(win_min)
print()