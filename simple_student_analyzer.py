def grade(p):
    if p >= 90:
        return 'A+'
    elif p >= 80:
        return 'A'
    elif p >= 70:
        return 'B'
    elif p >= 60:
        return 'C'
    elif p >= 50:
        return 'D'
    else:
        return 'F'

subjects = ['Maths', 'Physics', 'Chemistry', 'English', 'Computer']
percentages = []
n = int(input('Enter number of students: '))
for i in range(n):
    name = input('Enter student name: ')
    roll = input('Enter roll number: ')
    marks = []
    for subject in subjects:
        m = int(input('Enter ' + subject + ' marks: '))
        while m < 0 or m > 100:
            m = int(input('Enter valid marks: '))
        marks.append(m)
    total = sum(marks)
    percentage = total / 5
    g = grade(percentage)
    percentages.append(percentage)
    print('\n--- PERFORMANCE REPORT ---')
    print('Name:', name)
    print('Roll Number:', roll)
    print('Total:', total)
    print('Percentage:', percentage)
    print('Grade:', g)
    print('Highest Marks:', max(marks))
    print('Lowest Marks:', min(marks))
    print('Strongest Subject:', subjects[marks.index(max(marks))])
    print('Weakest Subject:', subjects[marks.index(min(marks))])
    file = open('students.txt', 'a')
    file.write(name + ' ' + roll + ' ')
    file.write(str(percentage) + ' ' + g + '\n')
    file.close()
if n > 0:
    print('\n--- CLASS SUMMARY ---')
    print('Class Average:', sum(percentages) / n)
    print('Highest Percentage:', max(percentages))
    print('Lowest Percentage:', min(percentages))
print('\n--- SAVED RECORDS ---')
file = open('students.txt', 'a+')
file.seek(0)
print(file.read())
file.close()
