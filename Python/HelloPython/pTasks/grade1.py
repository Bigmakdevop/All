number = int(input("Enter your number: "))
if number >= 0 and number < 24:
    print('Ужасно')
elif number > 25 and number < 44:
    print("Плохо")
elif number > 45 and number < 64:
    print("Сойдет")
elif number > 65 and number < 79:
    print("Среднее")
elif number > 80 and number < 89:
    print("Хорошо")
elif number > 90 and number < 100:
    print("Отлично")
