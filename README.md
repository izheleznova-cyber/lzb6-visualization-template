# lzb6-visualization-template
Шаблон лабораторной работы по визуализации траектории дрона

Laboratory Work 6

Визуализация данных с помощью Matplotlib и Seaborn.

Objective

Узнайте, как визуализировать инженерные данные с помощью библиотек Python:
NumPy
Matplotlib
Seaborn

и продолжать практиковать использование Git-коммитов в качестве этапов разработки.

Описание задачи
Мы моделируем простой процесс разряда батареи дрона.
Уровень заряда батареи снижается линейно со временем.

Model:
battery(t) = battery_capacity − k * t

Where:
battery_capacity — initial battery level
k — discharge rate
t — time

Пошаговые задачи
Ваши коммиты должны отражать этапы разработки.

Шаг 1 – Генерация данных
Создайте массивы для:
* time
* battery level

Сообщение коммита:
step1 generate simulation data


Шаг 2 – Первый план
Создайте простой график с помощью библиотеки matplotlib.

Сообщение коммита:
step2 first matplotlib plot


Шаг 3 – Улучшите сюжет 
Add:
* title
* axis labels
* grid

Сообщение коммита:
step3 improve plot labels

Шаг 4 – Применение стиля seaborn
Используйте seaborn для улучшения стиля визуализации.

Сообщение коммита:
step4 seaborn style


Шаг 5 – Окончательная визуализация
Улучшите график
* add markers
* add fill under the curve

Сообщение коммита:
step5 final visualization


Требования
Ваш репозиторий должен содержать:

рабочий скрипт на Python

как минимум 5 содержательных коммитов


Bonus (optional)
Try to:

change colors
compare two discharge rates
add legend
