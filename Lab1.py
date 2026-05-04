import datetime

begin_t = datetime.datetime.now() # сохранение времени начала

print("Программа работает")

end_t = datetime.datetime.now() # сохранение окончания
print("Код выполнился за "+ str(end_t - begin_t) +" сек.")