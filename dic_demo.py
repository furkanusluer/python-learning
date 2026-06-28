# urunler = {}
# # burda for u bildiğim için kullandım kod kalabalığı olmasın diye
# for i in range(3):
#     id = input('id: ')
#     ad = input('ad: ')
#     fiyat = input('fiyat: ')

#     urunler[id] = {
#         'ad': ad,
#         'fiyat': fiyat
#     }
# print(urunler)

urunler = {'100': {'ad': 'armut', 'fiyat': '12'}, '101': {'ad': 'elma', 'fiyat': '23'}, '102': {'ad': 'erik', 'fiyat': '58'}}
id =input("öğrenmek istediğiniz ürününün id'sini giriniz: ")
urun = urunler[id]
print(f'idsi: {id}, adı: {urun['ad']}, fiyatı: {urun["fiyat"]}')