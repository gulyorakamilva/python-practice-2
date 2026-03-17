# # Dictionary elementlari bilan ishlash
# phone = {
#     'brand': 'Apple',
#     'model': 'iPhone 17 Pro Max',
#     'year': 2025,
#     'color': 'Silver',
#     'price': 1500
# }
# # 1. get metodi - kalit orqali qiymatni olish
# print(phone.get('model'))  # iPhone 17 Pro Max
# print(phone.get('price'))  # 1500
# print(phone.get('battery', 'Bunday kalit mavjud emas'))  # Bunday kalit mavjud emas
# print(phone.get("bend", "Bunday kalit mavjud emas"))  # Bunday kalit mavjud emas
# # 2. items() metodi - dictionary elementlarini (kalit-qiymat juftlarini) olish
# print(phone.items())


# telefonlar = {
#     'ali':'iphone x',
#     'vali':'galaxy s9',
#     'olim':'mi 10 pro',
#     'orif':'nokia 3310'
#     }

# for k, q in telefonlar.items():
#     print(f"{k.title()}ning telefoni {q}")

# # 3 keys() metodi - dictionary kalitlarini olish
# print(phone.keys()) # dict_keys(['brand', 'model', 'year', 'color', 'price'])
# print(telefonlar.keys()) # dict_keys(['ali', 'vali', 'olim', 'orif'])

# mahsulotlar = { # dokondagi mahsulotlar
#     'olma': 10000,
#     'anor': 20000,
#     'uzum': 40000,
#     'shaftoli': 25000,
#     'tarvuz': 15000
# }   
# # print(mahsulotlar.keys())
# print("Do'kondagi mahsulotlar:")
# for mahsulot in mahsulotlar.keys():
#     print(mahsulot.title())

# # 4. in opertaori
# # 1. listda in operatori elem,enytning mavjudligini tekshiradi
# fruits = ['olma', 'anor', 'uzum', 'shaftoli', 'tarvuz']

# print('olma' in fruits) # True
# print('banan' in fruits) # False   

# fruit = input("Qaysi meva yoqadi?")
# if fruit in fruits:
#     print(f"{fruit.title()} do'konimizda bor")
# else:
#     print(f"{fruit.title()} do'konimizda yo'q")

bozorlik = ['anor', 'uzum', 'non', 'baliq']
for mahsulot in bozorlik:
    if mahsulot in bozorlik:
        print(f"{mahsulot.title()} {bozorlik[mahsulot]} so'm")

telefonlar = {
    'ali':'iphone x',
    'vali':'galaxy s9',
    'olim':'mi 10 pro',
    'orif':'nokia 3310',
    'hamida':'galaxy s9',
    'maryam':'huawei p30',
    'tohir':'iphone x',
    'umar':'iphone x'    
    }

print('Foydalanuvchilar quyidagi telefonlarni ishlatishadi:')
for tel in telefonlar.values():
    print(tel)