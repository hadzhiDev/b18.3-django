# Что такое venv?

# venv (virtual environment) — это изолированная среда для Python проекта

# Проще:

# это отдельное место
# где хранятся библиотеки только для одного проекта


# Зачем нужен venv?

# Без venv:

# все библиотеки ставятся глобально
# версии могут конфликтовать
# проекты ломаются

# С venv:
# у каждого проекта свои библиотеки
# можно ставить разные версии
# проекты не мешают друг другу


# python -m venv venv # Создает виртуальное окружение в папке venv
# .\venv\Scripts\activate # Активирует виртуальное окружение (Windows)
# source venv/bin/activate # Активирует виртуальное окружение (Linux/Mac)

# pip install django # Устанавливает Django в виртуальное окружение
# django-admin startproject core . # Создает новый проект Django в текущей папке
# python manage.py startapp main # Создает новое приложение Django с именем main
# python manage.py migrate # Применяет миграции к базе данных
# python manage.py runserver # Запускает сервер разработки Django
# python manage.py createsuperuser # Создает суперпользователя для 
# доступа к админке Django



# Django — это фреймворк на Python для веб-разработки.
# Он помогает быстро создавать сайты и веб-приложения.
# Основан на принципе MTV (Model–Template–View) — 
#                          это похоже на MVC (Model–View–Controller).


# Model — это работа с данными (как таблица в базе данных).
# Template — это внешний вид (HTML-страницы).
# View — это логика (код, который обрабатывает запросы).



# Библиотека — это как набор инструментов (молоток, отвертка, линейка). 
# Ты сам решаешь, как их использовать.

# Фреймворк — это уже половина построенного дома, в который ты вставляешь 
# свои окна и двери. Он задаёт структуру проекта.





# MTV
# Model (Модель) → отвечает за работу с базой данных. (Таблицы → Классы Python)
# Template (Шаблон) → отвечает за внешний вид, HTML-страницы.
# View (Представление) → связывает модель и шаблон, управляет логикой.


# python manage.py makemigrations # Создает миграции на основе изменений в моделях
# python manage.py migrate # Применяет миграции к базе данных


# ForignKey — это тип поля в модели Django, который создаёт связь между двумя моделями.
# CASCADE — это способ обработки связанных объектов при удалении.
# verbose_name — это параметр в полях модели Django, который задаёт человекочитаемое имя для этого поля.
# Meta — это внутренний класс в модели Django, который используется для настройки поведения модели, 
# например, для задания человекочитаемых имен (verbose_name) и других параметров.
# def __str__ — это метод в модели Django, который определяет строковое представление объекта.






# Django админ-панель

# Это встроенный интерфейс для управления данными в базе (CRUD — Create, Read, Update, Delete).
# Автоматически генерируется для моделей.
# Очень удобно для админов, тестов, менеджеров.
# Чтобы включить её, в settings.py уже есть:

# INSTALLED_APPS = [
#     ...
#     'django.contrib.admin',
#     ...
# ]

# urlpatterns = [
#     path('admin/', admin.site.urls),
# ]


# 1. list_display
# Показывает колонки в списке объектов.

# 2. search_fields
# Добавляет строку поиска.
# Можно искать даже по ForeignKey (search_fields = ('group__name',)).

# 3. list_filter
# Фильтрация справа по указанным полям.

# 4. ordering
# Сортировка по умолчанию.

# 5. list_editable
# Позволяет редактировать поля прямо в списке.

# 6. list_per_page
# Сколько записей отображать на одной странице.

# 7. readonly_fields
# Поля только для чтения (например, даты).

# 8. fieldsets
# Группировка полей в админке.

# 9. prepopulated_fields
# Автогенерация значений. Например, last_name из name:
# prepopulated_fields = {'last_name': ('name',)}

# 10. date_hierarchy
# Навигация по датам сверху.
# date_hierarchy = 'created_at'

# 11. fields
# Определяет порядок и набор отображаемых полей в форме.

# 12. exclude
# Исключает поля из формы редактирования.

# 13. actions
# Создаёт кастомные действия для списка объектов.

# @admin.action(description="Активировать пользователей")
# def make_active(modeladmin, request, queryset):
#     queryset.update(is_active=True)

# actions = [make_active]


# 14. list_display_links
# Делает поля из list_display кликабельными для перехода в детали объекта.

# 15. save_on_top
# Кнопки "Сохранить" появляются сверху формы.




# Основные теги Django Templates
# 1. {% extends %} — наследование шаблона

# Используется, когда у нас есть общий базовый шаблон (например, base.html).

# Позволяет не копировать одинаковый HTML (header, footer).

# {% extends "base.html" %}

# Это значит:
# Этот файл использует структуру base.html.


# 2. {% block %} — блок для изменения

# В base.html создаются блоки:

# <body>
#     {% block content %}
#     {% endblock %}
# </body>

# В другом шаблоне мы можем их заполнить:

# {% block content %}
#     <h1>Главная страница</h1>
# {% endblock %}

# Block = место, которое можно заменить.


# 3. {% include %} — вставить другой файл

# Используется для подключения маленьких частей:

# navbar
# footer
# sidebar

# {% include "navbar.html" %}

# Это просто вставка другого HTML-файла.


# 4. {% load static %} — подключение статических файлов

# Нужно для CSS, JS, изображений.

# В начале файла:

# {% load static %}

# Подключение:

# <link rel="stylesheet" href="{% static 'css/style.css' %}">

# Без load static статические файлы не работают.


# 5. Переменные {{ }}

# Для вывода данных из View:

# <h1>{{ title }}</h1>
# <p>{{ user.username }}</p>

# Двойные фигурные скобки = вывести значение.


# 6. Условия {% if %}
# {% if user.is_authenticated %}
#     <p>Привет, {{ user.username }}</p>
# {% else %}
#     <p>Вы не авторизованы</p>
# {% endif %}



# 7. Цикл {% for %}
# {% for student in students_list %}
#     <p>{{ student.first_name }}</p>
# {% endfor %}


# Простое правило

# {{ }} → вывести данные
# {% %} → логика (if, for, include, extends)

# Самое главное понять

# extends — наследуем
# block — заменяем
# include — вставляем
# static — подключаем файлы




# PIP
# Что такое pip?

# pip (Python Installer Package) — это инструмент для установки, обновления и удаления библиотек (пакетов) в Python.
# Пример: Django, Requests, Numpy, Pillow и т.д.

# Пакеты скачиваются из PyPI (Python Package Index) — это как "Play Market/App Store", только для Python.


# Основные команды pip

# Проверка версии pip
# pip --version

# Установка пакета
# pip install package_name

# Информация о пакете
# pip show package_name

# Удаление пакета
# pip uninstall package_name

# Установка конкретной версии
# pip install pillow==10.0

# Обновление пакета
# pip install --upgrade package_name

# Список установленных пакетов
# pip list 

# Заморозка зависимостей (для сохранения всех пакетов в проекте)
# pip freeze > requirements.txt
# Файл requirements.txt содержит список всех библиотек и их версий.

# Установка пакетов из requirements.txt
# pip install -r requirements.txt






# Static files

# Static files — это файлы, которые не меняются динамически (в отличие от шаблонов).
# Примеры:
# CSS (стили),
# JavaScript (скрипты),
# изображения (jpg, png, svg).


# Где хранить static файлы?

# Обычно Django ищет статику в двух местах:
# В папке каждого приложения → app_name/static/app_name/
# В общей папке static/ в корне проекта.


# Настройки в settings.py

# # Где Django будет искать статику
# STATIC_URL = '/static/'

# # Папка для общей статики (создаём вручную)
# STATICFILES_DIRS = [
#     BASE_DIR / "static",
# ]

# # Папка для собранных файлов (для деплоя)
# STATIC_ROOT = BASE_DIR / "staticfiles"


# python manage.py collectstatic — собирает все статические файлы из приложений в одну папку (STATIC_ROOT), 
# чтобы потом использовать на сервере.




# Media в Django?
# Медиафайлы — это файлы, которые загружают сами пользователи во время работы приложения. 
# Например: аватарки, фотографии, документы, видео. 
# В отличие от статических файлов (CSS, JS, картинки дизайна), 
# медиафайлы не знаешь заранее — они появляются в рантайме.

# Два ключевых параметра в settings.py
# MEDIA_URL = '/media/'
# MEDIA_ROOT = BASE_DIR / 'media'

# MEDIA_ROOT — это папка на сервере, куда Django физически сохраняет файлы. 
# Например, /users/hoji/b18.3_django/media/.

# MEDIA_URL — это адрес, по которому файл будет доступен в браузере. 
# Например, http://127.0.0.1:8000/media/avatars/foto.jpg.

# Поля в моделях
# Для хранения файлов в базе данных Django не сохраняет сам файл в БД — 
# он сохраняет только путь к файлу. Сам файл лежит в папке MEDIA_ROOT.




# ORM (Object-Relational Mapping)

# ORM = мост между Python-кодом и базой данных.
# Ты пишешь Student.objects.all() → Django делает SELECT * FROM student.
# Ты пишешь Student.objects.create() → Django делает INSERT INTO student....
# То есть, ORM переводит Python → SQL.


from main.models import Student

Student.objects.all() # Получить всех студентов
Student.objects.get(id=3) # Получить одного студента по id=3 (если такого нет — ошибка)
Student.objects.last() # Получить последнего студента (по id)
Student.objects.first() # Получить первого студента (по id)
Student.objects.filter(group_id=1) # Получить студентов из группы с id=1
Student.objects.exists() # Проверить, есть ли студенты в базе данных
Student.objects.create(
    first_name="Dior", 
    last_name="M", 
    phone_number="+996555443322", 
    group_id=1
) # Создать нового студента
Student.objects.exclude(age=16) # Получить всех студентов, у которых возраст не 16

Student.objects.order_by("-age") # Получить всех студентов, отсортированных по возрасту (по убыванию)
Student.objects.values("first_name", "last_name", "age") # Получить только имена и фамилии всех студентов (возвращает словари)
Student.objects.count() # Получить количество студентов в


from main.models import Group

# Look ups — это способ фильтрации данных по определённым условиям.

Student.objects.filter(age__gte=14) # >= 14
Student.objects.filter(age__lte=14) # <= 14
Student.objects.filter(age__gt=14) # > 14
Student.objects.filter(age__lt=14) # < 14

Student.objects.filter(age__range=(14, 18)) # Возраст между 14 и 18 включительно
Student.objects.filter(group_id__in=[3, 2]) # Студенты, которые в группах с id 3 или 2
Student.objects.filter(first_name__startswith="A") # Студенты, у которых имя начинается с "A"
Student.objects.filter(first_name__endswith="n") # Студенты, у которых имя заканчивается на "n"







# ЗАДАНИЯ


# 1. __gte и __lte
# Найдите группы у которых сумма контракта больше или равна 10000.
# Найдите группы у которых количество студентов меньше или равно 15.


# 2. __gt и __lt
# Найдите оценки которые строго больше 4.
# Найдите группы у которых количество студентов строго меньше 10.


# 3. __range
# Найдите оценки которые находятся в диапазоне от 3 до 5 включительно.
# Найдите группы у которых контракт между 5000 и 15000.


# 4. __in
# Найдите учителей у которых направление является Back-End или Front-End.
# Подсказка: используйте поле direction и значения 'be' и 'fe'


# 5. __startswith
# Найдите группы у которых название начинается с "B".
# Найдите учителей у которых имя начинается с "А".


# 6. __endswith
# Найдите группы у которых название курса заканчивается на "End".
# Найдите учителей у которых имя заканчивается на "ар".


# 7. __contains и __icontains
# Найдите группы у которых в названии курса есть слово "python" (регистрозависимо).
# Найдите группы у которых в названии курса есть слово "django" (регистроНЕзависимо).


# 8. __exact и __iexact
# Найдите учителя у которого направление точно равно "be" (регистрозависимо).
# Найдите группу у которой название точно равно "b18" (регистроНЕзависимо).


# 9. __isnull
# Найдите студентов у которых не указан возраст.
# Найдите группы у которых не указана дата окончания.


# 10. __date, __year, __month, __day
# Найдите группы которые были созданы в 2024 году.
# Найдите группы которые были созданы в сентябре.
# Найдите группы у которых дата начала равна 2024-09-01.


# --------------------------------------------------
# ПРАВИЛА

# - Каждый запрос напишите в файле tasks.py или в shell
# - Для каждого запроса напишите комментарий что он делает
# - Используйте только модели Group, Teacher, StudentMark
# - Модель Student не использовать





# 1. select_related и prefetch_related
# Оптимизация запросов при работе с ForeignKey и ManyToMany.
# Без них Django делает лишние запросы к базе данных.
# Очень важная тема для понимания как работает ORM под капотом.


# 2. Q объекты
# Сложные фильтры с условиями OR и AND.
# Обычный filter() не умеет делать ИЛИ — Q объекты решают это.
# Например: найти студентов у которых возраст 14 ИЛИ имя начинается с A.


# 3. F объекты
# Позволяет сравнивать поля модели друг с другом прямо в запросе.
# Например: найти товары у которых цена меньше чем старая_цена.
# Также используется для обновления поля на основе его же значения.


# 4. values() и values_list()
# Получить не объекты модели а просто словари или кортежи.
# Быстрее и легче когда нужны только конкретные поля.


# 5. order_by()
# Сортировка результатов по одному или нескольким полям.
# По возрастанию и убыванию.
# Можно сортировать по полям связанных моделей.


# 6. distinct()
# Убирает дубликаты из результатов запроса.


# 7. exists() и count()
# exists() — проверить есть ли хоть один объект (быстрее чем filter())
# count()  — посчитать количество объектов без загрузки их в память


# 8. get_or_create() и update_or_create()
# get_or_create()      — получить объект или создать если не существует
# update_or_create()   — обновить объект или создать если не существует
# Часто используется в реальных проектах.


# 9. bulk_create() и bulk_update()
# Создать или обновить сразу много объектов одним запросом к базе.
# Намного быстрее чем создавать каждый объект отдельно.


# 10. only() и defer()
# only()  — загрузить только указанные поля из базы
# defer() — загрузить все поля кроме указанных
# Оптимизация когда модель большая а нужны только 2-3 поля


# --------------------------------------------------
# Рекомендую такой порядок:

# 1. Q объекты           — логично после lookups, тема связана
# 2. F объекты           — небольшая тема, легко усвоить
# 3. order_by / distinct / exists / count   — быстро и понятно
# 4. select_related / prefetch_related      — важная тема, чуть сложнее
# 5. values / values_list                  — практично и часто используется
# 6. get_or_create / update_or_create      — сразу применяется в проектах
# 7. bulk_create / bulk_update             — финальная тема по оптимизации



# СЛОЖНЫЕ ЗАДАНИЯ — Lookups


# 11. Цепочка фильтров
# Найдите группы у которых курс содержит слово "Back"
# И при этом количество студентов больше 10
# И сумма контракта больше или равна 8000.

Group.objects.filter(course__icontains="Back", students_count__gte=10, contract__gte=8000)


# 12. ForeignKey + lookup
# Найдите всех студентов у которых ментор группы имеет направление "be".
# Подсказка: для фильтрации по связанной модели используйте двойное подчёркивание
# например group__mentor__direction


# 13. __in с ForeignKey
# Найдите все оценки студентов которые находятся в группах с названием "B18" или "B19".
# Подсказка: student__group__name__in


# 14. Комбинация __isnull и __gte
# Найдите группы у которых ментор НЕ назначен
# И при этом количество студентов больше или равно 20
# И дата окончания не указана.


# 15. Дата + числовой фильтр + строковый фильтр
# Найдите группы которые были созданы в 2024 году
# И название группы начинается с "B"
# И сумма контракта находится в диапазоне от 7000 до 15000.


# --------------------------------------------------
# ПРАВИЛА ДЛЯ СЛОЖНЫХ ЗАДАНИЙ

# - Каждое задание решить одним запросом — не несколькими
# - Для каждого запроса напишите комментарий что он делает







# Class-Based Views — это представления (views), написанные на основе классов, а не функций.

# Разница:

# FBV — это простая функция
# CBV — это класс, где каждый HTTP-метод (GET, POST, PUT, DELETE) — это метод класса


from django.views import View

# class StudentCreateView(View):
#     def get(self, request):
#         return render(request, 'create_student.html')
    
#     def post(self, request):
#         name = request.POST.get('name')
#         Student.objects.create(name=name)
#         return render(request, 'success.html')



# Преимущества CBV

# Код становится структурированным и переиспользуемым
# Легко расширять (через наследование)

from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView 
# Django уже даёт готовые классы, например ListView, DetailView, CreateView, UpdateView, DeleteView



# TemplateView — это класс-представление, которое просто отображает HTML-шаблон без сложной логики.

# Зачем нужен TemplateView

# Когда нужно просто отобразить страницу (о нас, контакты, главная и т.д.)
# Не нужно писать ручную функцию
# Более чистый и структурированный код

# class HomeView(TemplateView):
#     template_name = 'index.html'

#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         context['title'] = 'Главная страница'
#         context['students'] = 
#         return context

 





# class StudentListView(ListView):
#     model = Student
#     template_name = 'students.html'
#     context_object_name = 'students'


# class StudentDetailView(DetailView):
#     model = Student
#     template_name = 'student_detail.html'
#     context_object_name = 'student'



# «Class-Based Views — это объектно-ориентированный способ писать представления.
# Вместо одной функции для всех действий, мы используем методы класса: get, post, put, delete.
# Django уже даёт много готовых классов, чтобы писать меньше кода и работать быстрее.»






# In Class-Based Views

# Paginations
# paginate_by = 10


# Forms
# form_class = StudentForm


# Filters
# from django_filters.views import FilterView

# class StudentFilterView(FilterView):
#     model = Student
#     template_name = 'students.html'
#     context_object_name = 'students'
#     filterset_class = StudentFilter
#     paginate_by = 10






# Что такое Git?

# Git — это система контроля версий. Она отслеживает все изменения 
# в файлах и позволяет возвращаться к любой предыдущей версии проекта.

# Представьте это как "машину времени" для вашего кода. 
# Если вы что-то сломали — Git поможет вернуться к рабочей версии.

# Что такое GitHub?

# GitHub — это облачная платформа, где хранятся Git-репозитории. 
# Это как "Google Drive", но для кода, с возможностью командной работы.

# Ключевые понятия
# Repository (репозиторий) — папка вашего проекта, которую отслеживает Git.

# Commit — снимок состояния вашего проекта в определённый момент. 
# Представьте это как "сохранение в игре" — вы всегда можете вернуться к этой точке.

# Branch (ветка) — отдельная линия разработки. Позволяет работать над новой фичей, 
# не трогая основной код вашего проекта.

# Merge — слияние одной ветки с другой.
# Clone — копирование репозитория с GitHub на ваш компьютер.
# Push — отправка ваших изменений с компьютера на GitHub.
# Pull — получение изменений с GitHub на ваш компьютер.




# Основные команды Git

# | Команда                      | Что делает                                                |
# | ---------------------------- | --------------------------------------------------------- |
# | `git init`                   | Создаёт новый Git-репозиторий в папке                     |
# | `git status`                 | Показывает состояние проекта (изменения, новые файлы)     |
# | `git add .`                  | Добавляет все изменения в «индекс» (подготовка к коммиту) |
# | `git commit -m "текст"`      | Сохраняет изменения с комментарием                        |
# | `git log`                    | Показывает историю коммитов                               |
# | `git diff`                   | Показывает разницу между версиями файлов                  |
# | `git restore <file>`         | Отменяет изменения файла                                  |
# | `git rm <file>`              | Удаляет файл из репозитория                               |
# | `git branch`                 | Показывает список веток                                   |
# | `git checkout -b new_branch` | Создаёт и переключается на новую ветку                    |
# | `git merge branch_name`      | Объединяет другую ветку с текущей                         |
# | `git clone <url>`            | Копирует чужой репозиторий                                |
# | `git pull`                   | Забирает последние изменения с GitHub                     |
# | `git push`                   | Отправляет свои изменения на GitHub                       |





# Сигналы (Signals) — это способ сообщать другим частям программы, что произошло какое-то событие.
# Например:

# пользователь зарегистрировался → отправляем приветственное письмо
# студент удалён → удаляем его аватар из папки
# создана группа → создаём запись в статистике

# Проще говоря:
# Сигнал = событие, на которое можно “подписаться” и реагировать кодом.


# Как работают сигналы

# Есть две стороны:

# | Роль                      | Описание                                                                  |
# | ------------------------- | ------------------------------------------------------------------------- |
# | **Отправитель (Sender)**  | Модель или объект, который “посылает сигнал” (например, `Student.save()`) |
# | **Получатель (Receiver)** | Функция, которая “слушает сигнал” и выполняет действия                    |



# Основные встроенные сигналы Django
# Сигнал	Когда срабатывает
# pre_save	Перед сохранением объекта
# post_save	После сохранения объекта
# pre_delete	Перед удалением объекта
# post_delete	После удаления объекта
# m2m_changed	При изменении связи ManyToMany
# request_started	Перед обработкой HTTP-запроса
# request_finished	После завершения запроса
# user_logged_in / user_logged_out	При входе/выходе пользователя









# Что такое Django Forms?Django Forms — это инструмент Django, который помогает вам:

# Отображать HTML-поля на странице
# Валидировать данные, которые ввёл пользователь
# Сохранять данные в базу данных


# from django.shortcuts import render, redirect, get_object_or_404
# from .models import Student
# from .forms import StudentForm


# def student_create(request):
#     if request.method == 'POST':
#         form = StudentForm(request.POST, request.FILES)
#         if form.is_valid():
#             form.save()
#             return redirect('student_list')
#     else:
#         form = StudentForm()
#     return render(request, 'students/student_create.html', {'form': form})


# def student_update(request, pk):
#     student = get_object_or_404(Student, pk=pk)
#     if request.method == 'POST':
#         form = StudentForm(request.POST, request.FILES, instance=student)
#         if form.is_valid():
#             form.save()
#             return redirect('student_list')
#     else:
#         form = StudentForm(instance=student)
#     return render(request, 'students/student_update.html', {
#         'form': form,
#         'student': student
#     })





# {% extends 'base.html' %}

# {% block content %}
# <h1>Добавить студента</h1>

# <form method="post" enctype="multipart/form-data">
#     {% csrf_token %}

#     {% for field in form %}
#         <div>
#             <label>{{ field.label }}</label>
#             {{ field }}
#             {% if field.errors %}
#                 <span style="color: red;">{{ field.errors }}</span>
#             {% endif %}
#         </div>
#     {% endfor %}

#     <button type="submit">Сохранить</button>
#     <a href="{% url 'student_list' %}">Отмена</a>
# </form>
# {% endblock %}




# {% extends 'base.html' %}

# {% block content %}
# <h1>Редактировать: {{ student.first_name }} {{ student.last_name }}</h1>

# <form method="post" enctype="multipart/form-data">
#     {% csrf_token %}

#     {% for field in form %}
#         <div>
#             <label>{{ field.label }}</label>
#             {{ field }}
#             {% if field.errors %}
#                 <span style="color: red;">{{ field.errors }}</span>
#             {% endif %}
#         </div>
#     {% endfor %}

#     {% if student.avatar %}
#         <div>
#             <p>Текущий аватар:</p>
#             <img src="{{ student.avatar.url }}" width="100">
#         </div>
#     {% endif %}

#     <button type="submit">Обновить</button>
#     <a href="{% url 'student_list' %}">Отмена</a>
# </form>
# {% endblock %}