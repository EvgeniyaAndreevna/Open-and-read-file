# ЗАДАНИЕ № 1

with open('recipes.txt', 'r', encoding='utf-8') as recipes:
    cook_book = {}
    for line in recipes:
        if  (line.replace("\n", "")).isnumeric() or line == "\n":
            continue
        elif "|" not in line:   # Инициализация отдельных рецептов
            current_recipe = line.replace("\n", "")
            cook_book[current_recipe] = []
        elif len(line.strip("|")) > 2:  # Добавление ингридиентов
            ingredient = {}
            ingredient_lst = line.split("|")
            ingredient["ingredient_name"] = ingredient_lst[0].strip()
            ingredient["quantity"] = int(ingredient_lst[1].strip())
            ingredient["measure"] = ingredient_lst[2].replace("\n", "").strip()

            cook_book[current_recipe].append(ingredient)

# print(type(cook_book ['Омлет'] [0] ['quantity']))
print(cook_book)

# ЗАДАНИЕ № 2


def get_shop_list_by_dishes(dishes, person_count):
    scaled_ingredients = {}

    for dish in dishes:
        ingredients = cook_book.get(dish, [])
        for ingredient in ingredients:
            name = ingredient['ingredient_name']
            measure = ingredient['measure']
            quantity = ingredient['quantity'] * person_count
            if name in scaled_ingredients:
                scaled_ingredients[name]['quantity'] += quantity
            else:
                scaled_ingredients[name] = {
                    'measure': measure,
                    'quantity': quantity
                }
    return scaled_ingredients


print(get_shop_list_by_dishes(['Запеченный картофель', 'Омлет'], 2))

# ЗАДАНИЕ № 3

def count_lines(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        return len(file.readlines())

files = ['1.txt', '2.txt']

# список кортежей (имя файла, количество строк)
file_info = [(file, count_lines(file)) for file in files]

# Сортировка по количеству строк
file_info.sort(key=lambda x: x[1])

with open('result.txt', 'w', encoding='utf-8') as output:
    for filename, line_count in file_info:
        output.write(f"{filename}\n")
        output.write(f"{line_count}\n")
        # Запись содержимого файла
        with open(filename, 'r', encoding='utf-8') as file:
            output.write(file.read())
            output.write('\n')

with open('result.txt', 'r', encoding='utf-8') as f:
    data = f.readlines()
    print(data)