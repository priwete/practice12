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