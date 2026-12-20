import random  # встраиваем набор инструментов для случайных чисел

random.seed(42)  # фиксированный seed — данные одинаковые у всех
BASE = [random.randint(0, 9999) for _ in range(5000)]

DATA = {
    "A_random": BASE,  # случайные
    "B_sorted": sorted(BASE),  # отсортированы по возрастанию
    "C_reverse": sorted(BASE, reverse=True),  # отсортированы по убыванию
    "D_nearly": None,  # почти отсортированные (см. ниже)
    "E_dups": [
        random.randint(0, 49) for _ in range(5000)
    ],  # всего 50 уникальных значений
}

# Набор D: отсортированный массив + 50 случайных перестановок соседних пар
D = sorted(BASE) # делаем отсортированую копию
for _ in range(50):
    i = random.randint(0, len(D) - 2) # выбираем случайный индекс, -2 что бы не выйти за границу списка
    D[i], D[i + 1] = D[i + 1], D[i]  # меняем местами два элемента
DATA["D_nearly"] = D


print("базовая сортировка")


def bubble_sort(a):  # объявляем функцию сортировки
    a = a.copy()  # делаем копию входного списка
    cmp_count = 0   # счетчик сравнений, нужно что бы был нулевой
    swap_count = 0   # счетчик обменов
    for i in range(len(a)):   # внешний цикл, проходит по массиву, каждый раз отправляем в конец большой элемент

        for j in range(len(a) - 1 - i): # внутренний цикл, идет по соседним парам, i это уже отсортированные элементы

            cmp_count += 1   # увеличиваем счетчик сравнений на 1, фиксируем сравнение
            if a[j + 1] < a[j]:   # проверяем стоят ли элементы правильно
                swap_count += 1  # фиксируем что сейчас будет обмен
                a[j + 1], a[j] = a[j], a[j] # собственно сам обмен
    return a, cmp_count, swap_count   # возращаем отсортированный список и оба счетчика


a, cmp_count, swap_count = bubble_sort(DATA["A_random"])  # далеем сортировку на наборе, и распоковываем результат на 3 переменных
print(cmp_count, swap_count)  # потом выводим

a, cmp_count, swap_count = bubble_sort(DATA["B_sorted"]) # тоже самое что и в А только для других наборов
print(cmp_count, swap_count)

a, cmp_count, swap_count = bubble_sort(DATA["C_reverse"])
print(cmp_count, swap_count)

a, cmp_count, swap_count = bubble_sort(DATA["D_nearly"])
print(cmp_count, swap_count)

a, cmp_count, swap_count = bubble_sort(DATA["E_dups"])
print(cmp_count, swap_count)

print("модификация 1")

def bubble_sort_mod1(a): # объявляем функцию
    a = a.copy()  # делаем копию
    cmp_count = 0   #
    swap_count = 0  #
    for i in range(len(a)):  # внешний цикл по проходам
        swapped = False
  # ставим флажок, что обменов на этом проходе еще не было, что был ли хоть один обмен
        for j in range(len(a) - 1 - i):
            # внутрений цикл по соседним парам
            # после i проходов последние i элементов уже стоят правильно, и их не нужно сравнивать
            # поэтому внутренний цикл укорачивается на i
            cmp_count += 1  # посто считаем сравнение
            if a[j + 1] < a[j]:  # проверяем, нужен ли обмен
                swap_count += 1  # если обмен нужен, считаем его
                a[j + 1], a[j] = a[j], a[j + 1]  # меняем местами
                swapped = True  # флажок, что на этом проходе был хотя бы один обмен
        if not swapped:  # есть так и не было обменов
            break  # выходим из цикла (массив уже отсортирован)
    return a, cmp_count, swap_count  # возвращаем результат и счётчики
a, cmp_count, swap_count = bubble_sort_mod1(DATA["A_random"])
print(cmp_count, swap_count)

a, cmp_count, swap_count = bubble_sort_mod1(DATA["B_sorted"])
print(cmp_count, swap_count)

a, cmp_count, swap_count = bubble_sort_mod1(DATA["C_reverse"])
print(cmp_count, swap_count)

a, cmp_count, swap_count = bubble_sort_mod1(DATA["D_nearly"])
print(cmp_count, swap_count)

a, cmp_count, swap_count = bubble_sort_mod1(DATA["E_dups"])
print(cmp_count, swap_count)

print("модификация 2")
def bubble_sort_mod2(a):  # объявляем вторую модификацию
    a = a.copy()
    cmp_count = 0
    swap_count = 0
    r = len(a) - 1   #  задаём правую границу r
    for i in range(len(a)):
        max_r = 0  # заводим переменную для самого правого обмена на этом проходе, запоминаем
        for j in range(r):  # внутренний цикл идёт не до len(a)-1-i, а только до r
         # всё правее r уже отсортировано
            cmp_count += 1  # считаем сравнение
            if a[j + 1] < a[j]:  # проверяем, нужен ли обмен
                swap_count += 1
                a[j + 1], a[j] = a[j], a[j + 1]
                max_r = j + 1  # запоминаем, что самый правый обмен был на позиции j+1
        cmp_count += 1
        if max_r < r:  # если самый правый обмен был левее текущей границы,
            # сдвигаем границу r влево
            r = max_r
    return a, cmp_count, swap_count  # возвращаем результат и счётчики

a, cmp_count, swap_count = bubble_sort_mod2(DATA["A_random"])
print(cmp_count, swap_count)

a, cmp_count, swap_count = bubble_sort_mod2(DATA["B_sorted"])
print(cmp_count, swap_count)

a, cmp_count, swap_count = bubble_sort_mod2(DATA["C_reverse"])
print(cmp_count, swap_count)

a, cmp_count, swap_count = bubble_sort_mod2(DATA["D_nearly"])
print(cmp_count, swap_count)

a, cmp_count, swap_count = bubble_sort_mod2(DATA["E_dups"])
print(cmp_count, swap_count)