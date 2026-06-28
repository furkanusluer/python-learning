# key - value
# plaka kodu - il
# 34 - Istanbul
# plakalar = {'aksaray': 68,'ankara': 6}
# print(plakalar['aksaray'])
# print(plakalar['ankara'])

# plakalar['rize'] = 47
# print(plakalar)

ogrenciler = {100: {
    'yas' : 4,
    'ad' : 'furkan',
    'soyad' : 'usluer',
    'notlar': [ 70,80,90]
},
101:{
    'yas' : 10,
    'ad' : 'ada',
    'soyad' : 'turan'

}}
sonuc = ogrenciler[100]['ad']
sonuc = ogrenciler[100]['notlar'][1]
print(sonuc)