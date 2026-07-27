# 1-masala
# malumot = {'ism' : 'Mominjon','yosh' : 17,'shahar' : 'Toshkent'}
# print(f"Mening ismim {[malumot['ism']]} yoshim {[malumot['yosh']]} men Ozbekistonning {[malumot['shahar']]} shahrida yashayman.")




# 2-masala
# student = {'ism' : 'Dilshod','fan' : 'Matematika', 'ball' : '70'}
# print(f'{[student["ism"]]} ismli oquvchimiz {[student["fan"]]} fanidan {[student["ball"]]} ball oldi.')



# 3-masala
# mahsulot = {'nomi' : 'tuz', 'narxi' : 12000,'soni' : 150}
# jami = mahsulot['narxi'] * mahsulot['soni']
# print(jami)


# 4-masala
# kitob = {'muallif' : 'Ahmad' , 'srlavha' : 'kitoblar olami' , 'yili' : 2024}
# print(f'Kitob muallifi {[kitob["muallif"]]} kitobning sarlavhasi {[kitob["srlavha"]]} kitobning chiqgan yili {[kitob["yili"]]}')



# 5-masala
# salom = {'ahmad' : 'berdi','jamshid' : 'bermadi'}
# print(salom.get('ahmad'))
# print(salom.get('ahror'))



# 6-masala
# mashgulotlar = {
#     'mashgulotlarim' : ['footbol','basketbol','tennis']
# }
# sevimlilar = mashgulotlar['mashgulotlarim']
# for sevimli in sevimlilar:
#     print(sevimli)



# 7-masala
# talabalar = {
#     '1-talaba' : ['Dilshod', 'yoshi 17','1-kurs'],
#     '2-talaba' : ['Anvar', 'yoshi 19','2-kurs'],
#     '3-talaba' : ['Kamron', 'yoshi 20','4-kurs']
# }
# universitet = talabalar['1-talaba'] ,talabalar['2-talaba'] ,talabalar['3-talaba']
# for univers in universitet:
#     print(univers)




# 8-masala
# hobbi = {
#     "mevalar": "olma",
#     "sportlar": "futbol",
#     "kitoblar": "Python" 
# }
# for kalit,qiymat in hobbi.items():
#     print(f'kalit: {[kalit]} -> qiymat: {[qiymat]}')



# 9-masala
# car0 = {
#     'model': 'lasetti',
#     'rang': 'oq',
#     'yil': 2018,
#     'narx': 13000,
#     'km': 50000,
#     'karobka': 'avtomat' 
# }

# car1 = {
#     'model': 'Cobalt',
#     'rang': 'qora',
#     'yil': 2020,
#     'narx': 11500,
#     'km': 35000,
#     'karobka': 'mexanika'
# }

# car2 = {
#     'model': 'Gentra',
#     'rang': 'kulrang',
#     'yil': 2022,
#     'narx': 15000,
#     'km': 15000,
#     'karobka': 'avtomat'
# }

# car3 = {
#     'model': 'Tracker',
#     'rang': 'qizil',
#     'yil': 2023,
#     'narx': 19500,
#     'km': 8000,
#     'karobka': 'avtomat'
# }
# narxlar = car0['narx'],car1['narx'],car2['narx'],car3['narx']
# print(narxlar)




# 10-masala
# mevalar ={
#     "meva" : {
#     'nomi' : 'banan',
#     'narxi': 130000
# },

# "meva1" : {
#     'nomi' : 'olma',
#     'narxi': 190000
# },

# "meva2" : {
#     'nomi' : 'nok',
#     'narxi': 230000
# }
# }
# for nom,narxi in mevalar.items():
#     if narxi['narxi'] >= 150000:
#         print(f"{narxi['nomi']} chegirmaga tushadi")



# 11-masala
# hobbi = {
#     "mevalar": "olma",
#     "sportlar": "futbol",
#     "kitoblar": "Python" 
# }
# print(hobbi)
# hobbi["mevalar"] = 'banan'
# print(hobbi)




# 12-masala
# mashina = {
#     "model": "Chevrolet",
#     "yil": 2020
# }
# mashina["egasi"] = "Mo'minjon"
# print(mashina)




# 13-masala
# mashina = {
#     "model": "Chevrolet",
#     "yil": 2020
# }
# print(mashina)
# ochirish = mashina.pop('yil')
# print(mashina)




# 14-masalani tushunmadim


# 15-masala
# sinf_jurnali = {
#     "9A": {"Ali": 85, "Laylo": 92, "Javlon": 78},
#     "9B": {"Madina": 88, "Sherzod": 74, "Dilshod": 90},
#     "9C": {"Aziza": 95, "Rustam": 81, "Malika": 87}
# }
# for sinf,talabalar in sinf_jurnali.items():
#     print(f'Sinf: {sinf}')
#     for ism,ball in talabalar.items():
#         print(f'{ism} {ball}')




# uy ishi



# 16-masala
# hayvonat_olami = {
#     '1-hayvon' : {'nomi' : 'yolbars' , 'yoshi' : 15, 'turi' : 'vaxshiy'},
#     '2-hayvon' : {'nomi' : 'maymun' , 'yoshi' : 17, 'turi' : 'yovvoyi'},
#     '3-hayvon' : {'nomi' : 'jirafa' , 'yoshi' : 13, 'turi' : 'yovvoyi'},
#     '4-hayvon' : {'nomi' : 'sher' , 'yoshi' : 19, 'turi' : 'vaxshiy'},
#     '5-hayvon' : {'nomi' : 'anakonda' , 'yoshi' : 25, 'turi' : 'vaxshiy'}
# }
# for nomi, soni in hayvonat_olami.items():
#     for kalit, qiymat in soni.items():
#         print(f"{kalit} : {qiymat}")





# 17-masalani tushunmadim


# 18-masala
# talabalar = {"Ali": 85, "Vali": 92, "Sardor": 78, "Madina": 95}
# ortacha_ball = sum(talabalar.values()) / len(talabalar)
# print(ortacha_ball)




# 19-maslani tushunmadim


# 20-masala
# talabalar = {"Ali": 85, "Vali": 92, "Sardor": 78, "Madina": 95}
# keyi = talabalar.keys()
# print(keyi)
# value = talabalar.values()
# print(value)




# 21-maslani tushunmadim



# 22-masala
# mahsulotlar = {
#     "tuz" : 15,
#     "magiz" : 14,
#     "un" : 5
# }
# kiritilgan_son = int(input("Iltimos mahsulot sonini kiriting: "))
# for nomi, soni in mahsulotlar.items():
#     if soni <= kiritilgan_son:
#         print(f"Omborda {nomi} kam ({soni} dona)")






# 23-masalni tushunmadim



# 24-masala
# cars = [
#     {"name": "Nexia", "price": 10000},
#     {"name": "Cobalt", "price": 12000},
#     {"name": "Malibu", "price": 20000}
# ]
# for car in cars:
#     car["price"] = car["price"] * 0.9
#     print(car)



# 25-masala
# ism = input("Iltimos ismingizni kiriting: ")
# yosh = input("Iltimos yoshingizni kiriting: ")
# shahar = input("Iltiimos shahringizni kiriting: ")
# malumot = {}
# malumot['ismi'] = ism
# malumot['yoshi'] = yosh
# malumot['shahri'] = shahar
# print(malumot)




# 26-masala
# dasturchilar = {
#     'Kamron': ['Html', 'python'],
#     'Jasur': ['CSS', 'Javascpt'],
#     "Mo'minjon": ['Python', 'React'],
#     'Dilshod':[],
#     'Muhammadjon': ['python']
# }
# for ism,til in dasturchilar.items():
#     if 'python' in til:
#         print(ism)




# 27-masala
# mahsulotlar = {
#     "tuz" : 15,
#     "magiz" : 14,
#     "un" : 5
# }
# for nomi,soni in mahsulotlar.items():
#     nom = type(nomi)
#     son = type(soni)
#     print(nom,son)




# 28-masala
# mahsulotlar = { "tuz" : 15,"magiz" : 14, "un" : 5}
# mahsulotlar.pop("tuz")
# mahsulotlar.pop("magiz")
# mahsulotlar.pop("un")
# print(mahsulotlar)



# 29-masala
# car0 = {
#     'model': 'lasetti',
#     'rang': 'oq',
#     'yil': 2018,
#     'narx': 13000,
#     'km': 50000,
#     'karobka': 'avtomat' 
# }

# car1 = {
#     'model': 'Cobalt',
#     'rang': 'qora',
#     'yil': 2020,
#     'narx': 11500,
#     'km': 35000,
#     'karobka': 'mexanika'
# }

# car2 = {
#     'model': 'Gentra',
#     'rang': 'kulrang',
#     'yil': 2022,
#     'narx': 15000,
#     'km': 15000,
#     'karobka': 'avtomat'
# }

# car3 = {
#     'model': 'Tracker',
#     'rang': 'qizil',
#     'yil': 2023,
#     'narx': 19500,
#     'km': 8000,
#     'karobka': 'avtomat'
# }
# son = 0

# mashina = [car0,car1,car2,car3]
# for mashi in mashina:
#     if mashi['karobka'] == 'avtomat':
#      son += 1

# print("Avtomat mashinalar soni:", son)    



# 30-maslani tushunmadim