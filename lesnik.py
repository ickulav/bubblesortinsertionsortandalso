def bubble(a): #🙄🙄🙄🙄🙄
    n = len(a)
    for i in range(n-1):
        for j in range(n-i-1):
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
    return a

def selection(a): #🤨🤨🤨🤨🤨
    n = len(a)
    for i in range(n-1):
        m = i
        for j in range(i+1, n):
            if a[j] < a[m]:
                m = j
        a[i], a[m] = a[m], a[i]
    return a

def insertion(a): #😐😐😐😐😐
    for i in range(1, len(a)):
        temp = a[i]
        j = i - 1
        while j >= 0 and temp < a[j]:
            a[j+1] = a[j]
            j -= 1
        a[j+1] = temp
    return a

# Головна частина
spisok = [14, 2, 5, 1, 9, 22, 8, 0] #змінюй як хош
print("Є список:", spisok)

print("1 - Бульбашка") #🤨
print("2 - Вибір") #😐
print("3 - Вставка") #🙄
x = input("Введи цифру: ") #👌

if x == '1':
    print(bubble(spisok))
elif x == '2':
    print(selection(spisok))
elif x == '3':
    print(insertion(spisok))
else:
    print("Щось не те вибрав") #ну мало лі хтось помилиться 🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬🤬