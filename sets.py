meyveler = { "elma", "armut", "kiraz", "kavun" }
sebzeler = { "bezelye", "soğan" }

# sonuc = meyveler[0] setler indekslenemez, sıralanamaz

# sonuc = "elma" in meyveler
# meyveler.add("karpuz")

sonuc = meyveler

sonuc = meyveler.union(sebzeler)

print(sonuc)
print(type(sonuc))

