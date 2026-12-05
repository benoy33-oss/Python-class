grades = {"Amal":93,"Neha":89,"Joe":95,"Aadhi":91,"Luke":79}
total = 0
for grade in grades.values():
    total += grade

print(total)

average = 0
average = total / len(grades)
print(average)

top_name = ""
top_score = 0

for name, score in grades.items():
    if score > top_score:
        top_score = score
        top_name = name
        
        
print(top_name, top_score)

lookup = input("Enter a student name: ")
print("Score:",grades.get(lookup, "Not Found"))