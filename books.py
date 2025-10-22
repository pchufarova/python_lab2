import csv 
from random import sample


# нахождение количества названий, больше указанной длины
def get_titles_num(file, number):
    file.seek(0)
    reader = csv.DictReader(file, delimiter=';')
    count = 0
    for row in reader:
        if len(row['Название']) > number:
            count += 1
    print(count)


# ограничение от 200 р
def find_author(file, author):
    file.seek(0)
    reader = csv.DictReader(file, delimiter=';')
    books = []
    for row in reader:
        # идет проверка по ключам Автор и Автор (ФИО)
        if (row['Автор'] == author or row['Автор (ФИО)'] == author) \
            and float(row['Цена поступления']) >= 200:
            books.append([row['Название'], row['Цена поступления']])
    print('Книги этого автора:')
    for book in books:
        print(f'{book[0]}, {book[1]} р.')


def generate_library_link(file, name):
    file.seek(0)
    reader = csv.DictReader(file, delimiter=';')
    all_books = []
    for row in reader:
        year = row["Дата поступления"][6:10] # берем год поступления
        author = row["Автор"]
        title = row["Название"]
        # сразу добавляем в нужном формате
        all_books.append(f'{author}. {title} - {year}г.\n') 
    # выбираем 20 рандомных книг
    random_books = sample(all_books, 20)
    # имя файла, введённое пользователем
    file_name = f'{name}.txt'
    with open(file_name, 'w') as file:
        for n in range(len(random_books)):
            # записываем в файл номер строки и книгу по порядку
            file.write(f'{n + 1}) {random_books[n]}')


# поиск популярных книг
def find_popular(file, number): # можно задать нужное кол-во популярных книг
    file.seek(0)
    reader = csv.DictReader(file, delimiter=';')
    titles = [r['Название'] for r in reader] # получаем все названия
    counter = {t: 0 for t in titles} 
    for title in titles: # в словаь записываем сколько раз взяли книги
        counter[title] += 1
    # сортировка по кол-ву взятых книг от больш. к меньш.
    s_titles = dict(sorted(counter.items(), key=lambda i: i[1], reverse=True))
    print('Самые популярные книги:')
    c = 0
    for title in s_titles:
        if c < number:
            print(f'{c + 1}. {title}. Взято книг: {s_titles[title]}.')
            c += 1


def get_publishers():
    publishers = set()
    with open('books-en.csv') as f:
            f.seek(0)
            reader = csv.DictReader(f, delimiter=';')
            for r in reader:
                publishers.add(r['Publisher'])
    sorted_publ = sorted(list(publishers))
    print('Издательства:')
    print(', '.join(sorted_publ))



if __name__ == '__main__':
    with open('books.csv') as books_list:
        get_titles_num(books_list, int(input('Сколько символов? ')))
        find_author(books_list, input('Автор? '))
        generate_library_link(books_list, input('Имя файла: '))
        find_popular(books_list, int(input('Сколько книг? ')))
        # get_publishers()
        