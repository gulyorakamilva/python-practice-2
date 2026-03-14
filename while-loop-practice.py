# 1
# savol = "Sevgan kitobingizni kiriting"
# savol += "(barcha kitoblarni kiritib bo'lgach 'exit' deb yozing): "

# while True:
#     kitob = input(savol)
#     if kitob == 'exit':
#         break
# print('Rahmat!')  

# # 2
# savol ="Yoshingizni nechida? Yoshingizni kiriting, sizga chipta narxini chiqarib beraman"

# while True:
#     print("Agar siz 'exit' yoki 'quit' deb yozsangiz, dastur ishlashdan to`xtaydi" )
#     yosh = input(savol)
#     if(yosh) == 'exit' or yosh == 'quit':
#         print("Dastur to`xtadi")
#         break
#     yosh = int(yosh)
#     if yosh < 7:
#         print("2000 so`m")
#     elif yosh >= 7 and yosh < 18:
#         print("3000 so`m")
#     elif yosh >= 18 and yosh < 65:
#         print("10000 so`m")
#     else:
#         print("Bepul")


# Data types => ma'lumot turlari
# 1) integer; 2) float; 3) string; 4) boolean; 5) list; 6) tuple; 7) dictionary

# Dictionary 
car = {
    'brand': 'Ford',
    'name': 'mustang',
    'year': 2000
}
print(car)
print(type(car))

student = {
    'name': 'Kim Taehyung',
    'age': 30,
    'favorite_things': ['play saxaphone', 'strawberry', 'Paris', 'color gray', 'brown teddy bear', 'his dog Yeontan'],
    'is_copleted': True,
    'is_married': False
}
#61805107170055
for favorite_thing in student['favorite_things']:
    print(favorite_thing)

#2. Qiymatlarni o'zgartirish
student['age'] = 31
student['course'] = 4
print(student)

#3. Yangi key-value qo'shish
student['hobbies'] = ['Listening jazz songs', 'Drawing pictures of unique things']
print(student)

#4. Key-value ni o'chirish
del student['is_married']
print(student)

