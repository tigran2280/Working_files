def parse_ingredient(line):
    name, quantity, measure = line.split('|')
    return {
        'ingredient_name': name.strip(),
        'quantity': int(quantity.strip()),
        'measur': measure.strip()
    }


def load_cook_book(file_path):
    cook_book = {}
    i = 0
    with open(file_path, encoding='utf-8') as file:
        while i<1:
            dish_name = file.readline().strip()
            if not dish_name:
                break

            ingredient_count = int(file.readline().strip())
            ingredients = []

            for j in range(ingredient_count):
                line = file.readline().strip()
                ingredients.append(parse_ingredient(line))

            cook_book[dish_name] = ingredients
            file.readline()
    return cook_book

cook_book = load_cook_book('12345.txt')
print(f'{cook_book}\n')