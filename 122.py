import json

file = open('products.json', 'r', encoding='utf-8')
data = json.load(file)
file.close()

for product in data['products']:
    print('название:', product['name'])
    print('цена:', product['price'])
    print('вес:', product['weight'])
    if product['available']:
        print('в наличии')
    else:
        print('нету в наличии!')
    print()

name = input('введите название продукта: ')
price = int(input('введите цену: '))
weight = int(input('введите вес: '))
available = input('в наличии? (да/нет): ')
if available == 'да':
    available = True
else:
    available = False

new_product = {
    'name': name,
    'price': price,
    'available': available,
    'weight': weight
}

data['products'].append(new_product)

file = open('products.json', 'w', encoding='utf-8')
json.dump(data, file, ensure_ascii=False, indent=2)
file.close()

print()
print('новый список:')

for product in data['products']:
    print('название:', product['name'])
    print('цена:', product['price'])
    print('вес:', product['weight'])
    if product['available']:
        print('в наличии')
    else:
        print('нету в наличии!')
    print()