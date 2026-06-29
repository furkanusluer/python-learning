opel0bj = {
    "marka" : "Opel",
    "model" : "Corsa",
    "yil" : 2020
}

sonuc = opel0bj["marka"]
sonuc = opel0bj.get("marka") # Burda get() metodu aynı işleve sahip

# for x in opel0bj:
#     print(x)

# for x in opel0bj:
#     print(opel0bj[x])

# for x in opel0bj.values():
#     print(x)

# for x,y in opel0bj.items(): items metodu ile iki parametre girerek yan yana yazdırabiliriz
#     print(x,y) 

# sonuc = "marka" in opel0bj

# sonuc = len(opel0bj)

# opel0bj["renk"] = "kirmizi"
# opel0bj.pop("renk")
# popitem() objenin son değerini siler
# del komutu da aynı şekilde obje içerisinde bilgi ve objenin kendisini silebilir
# clear listeyi temizler
# obj = opel0bj.copy()    # mevcut objenin kopyasını çağırır ve değiştirmek orjinalini etkilemez

opel0bj.update({
    "marka" : "bmw"
})

print(sonuc)
print(opel0bj)
