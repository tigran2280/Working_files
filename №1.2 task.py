def parse_ingredient(line):
    name, quantity, measure = line.split('|')
    return {
        'ingredient_name': name.strip(),
        'quantity': int(quantity.strip()),
        'measure': measure.strip()
    }
def get_shop_list_by_dishes(cook_book, dishes, person_count):
    shop_list = {}

    for dish in dishes:
        if dish not in cook_book:
            print(f'Блюдо "{dish}" отсутствует в книге')
            continue

        for ingredient in cook_book[dish]:
            name = ingredient['ingredient_name']
            measure = ingredient['measure']
            quantity = ingredient['quantity'] * person_count

            if name in shop_list:
                shop_list[name]['quantity'] += quantity
            else:
                shop_list[name] = {
                    'measure': measure,
                    'quantity': quantity
                }

    return shop_list
def load_cook_book(file_path):
    cook_book = {}
    i = 0
    with open(file_path, encoding='utf-8') as f:
        while i<1:
            dish_name = f.readline().strip()
            if not dish_name:
                break

            ingredient_count = int(f.readline().strip())
            ingredients = []

            for j in range(ingredient_count):
                line = f.readline().strip()
                ingredients.append(parse_ingredient(line))

            cook_book[dish_name] = ingredients
            f.readline()
    return cook_book

cook_book = load_cook_book('12345.txt')

result = get_shop_list_by_dishes(
    cook_book,
    ['Запеченный картофель', 'Омлет'],
    2
)

print(result)