import time
import logging
logging.basicConfig(level=logging.INFO, filename='py_log.log', filemode="w", format="%(asctime)s %(levelname)s %(message)s")

# Итеративный Фибоначчи
def fib_iter(n):
    a, b = 0, 1
    for i in range(n):
        a, b = b, a + b
    return a

# Рекурсивный способ
def fib_rec(n):
    if n <= 1:
        return n
    else:
        return fib_rec(n-1) + fib_rec(n-2)

# Сумма вложенных списков
def sum_list(lst):
    total = 0
    for x in lst:
        if isinstance(x, list):
            total += sum_list(x)
        else:
            total += x
    return total

#  Быстрые вычисления
print("Быстрые вычисления")
result_iter_50 = fib_iter(50)
print(f"fib_iter(50) = {result_iter_50}")

result_iter_15 = fib_iter(15)
print(f"fib_iter(15) = {result_iter_15}")

# fib_rec(50) будет очень долго выполняться
print("# fib_rec(50): не выполняется (слишком долго)")

result_rec_15 = fib_rec(15)
print(f"fib_rec(15) = {result_rec_15}")

test_list = [1, [2, 3], [4, [5, 6]], [-1, -5], 0]
result_sum = sum_list(test_list)
print(f"sum_list = {result_sum}")

print("\n Логирование времени выполнения")


# Измеряем время для fib_iter(50)
start = time.time()
r1 = fib_iter(50)
elapsed1 = time.time() - start
logging.info(f"fib_iter(50) = {r1} time = {elapsed1:.6f}")
print(f"Записано в лог: fib_iter(50) = {r1} time = {elapsed1:.6f}")

# Измеряем время для fib_rec(15)
start = time.time()
r2 = fib_rec(15)
elapsed2 = time.time() - start
logging.info(f"fib_rec(15) = {r2} time = {elapsed2:.6f}")
print(f"Записано в лог: fib_rec(15) = {r2} time = {elapsed2:.6f}")

# Вычисляем сумму вложенного списка
start = time.time()
r3 = sum_list([1, [2, 3], [4, [5, 6]], [-1, -5], 0])
elapsed3 = time.time() - start
logging.info(f"sum_list = {r3} time = {elapsed3:.6f}")
print(f"Записано в лог: sum_list = {r3} time = {elapsed3:.6f}")

logging.info("stop")

# Финальный вывод
print("\n Финальные результаты")
print(r1)
print(f"fib_rec(15) = {r2}")
print(r3)
