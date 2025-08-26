import random
secret = 'Я загадал число от 1 до 1000. угадай число! '
case = random.randint(1, 1000)
print(case)
print("Угадай число: ", end="")
user_answer = 0
attempt = 0
try:
    while user_answer != case:
        user_answer = int(input('Введите число: '))
        attempt = attempt + 1 
        if user_answer < case:
            print('Слишком маленькое!')
        elif user_answer > case:
            print("Слишком большое!")
        elif user_answer == case:
            print("Правильно!")
            break 
        else:
            print("Введите корректные данные! ")
except ValueError:
    print("Введите только числа!") 
print(f"количество попыток состовляет- {attempt}")
