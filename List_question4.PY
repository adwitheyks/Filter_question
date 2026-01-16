scores = [35,48,50,67,82,90]
passed = []

for val in scores:
    if val >= 50:
        new_val = val * 1.05
        passed.append(new_val)

print("passing scores were: " , passed )



        