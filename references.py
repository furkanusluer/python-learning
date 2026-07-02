# value types => string, number
x = 5
y = 25

x = y

y = 10 
x = 15

print(x,y)

# refernce types => list

a = ["apple","banana"]
b = ["apple","banana"]

a = b 

b[0] = "melon"

print(a, b)

"""# ==============================================================================
# PYTHON'DA VALUE (DEĞER) VE REFERENCE (REFERANS) MANTIĞI
# ==============================================================================
# Python'da değişkenler verileri doğrudan içlerinde saklamaz.
# Değişkenler, verinin bellekteki adresini gösteren etiketlerdir (referanslar).
# Davranış, verinin "mutable" (değiştirilebilir) veya "immutable" (değiştirilemez) 
# olmasına göre ikiye ayrılır.

# ------------------------------------------------------------------------------
# 1. DEĞİŞTİRİLEMEZ (IMMUTABLE) TİPLER: Değer Mantığı (Value Type) Benzeri Davranış
# ------------------------------------------------------------------------------
# Türler: int, float, str, tuple, bool
# Özellik: Bu nesnelerin içeriği değiştirilemez. 
# Yeni bir değer atandığında, değişken bellekte tamamen yeni bir nesneye yönlendirilir.

# ÖRNEK:
x = 10
y = x       # y, şu an x ile aynı bellek adresini işaret ediyor.

y = 20      # y'ye yeni değer verilince bellekte 20 nesnesi oluşur ve y oraya geçer.
            # x bu durumdan kesinlikle etkilenmez.

print(f"x: {x}")  # Çıktı: 10
print(f"y: {y}")  # Çıktı: 20


# ------------------------------------------------------------------------------
# 2. DEĞİŞTİRİLEBİLİR (MUTABLE) TİPLER: Referans Mantığı (Reference Type)
# ------------------------------------------------------------------------------
# Türler: list, dict, set
# Özellik: Bu nesnelerin içeriği değiştirildiğinde, aynı bellek adresi güncellenir.
# Bir değişkeni diğerine atarsanız, ikisi de aynı nesneyi işaret eder (Referans).
# Birinde yapılan değişiklik, diğerini de doğrudan etkiler.

# ÖRNEK:
liste1 = [1, 2, 3]
liste2 = liste1  # liste2, liste1'in bellek adresini (referansını) kopyalar.

liste2.append(4) # liste2 üzerinden veri ekliyoruz.

print(f"liste1: {liste1}")  # Çıktı: [1, 2, 3, 4] -> liste1 de değişti!
print(f"liste2: {liste2}")  # Çıktı: [1, 2, 3, 4]


# ------------------------------------------------------------------------------
# NOT: Orijinal Veriyi Korumak İçin Kopyalama (Shallow Copy)
# ------------------------------------------------------------------------------
# Mutable tiplerde referansın değil, verinin kopyalanması isteniyorsa .copy() 
# metodu veya dilimleme [:] yöntemi kullanılmalıdır.

orijinal = [5, 6, 7]
kopya = orijinal.copy()  # Bellekte tamamen bağımsız yeni bir liste oluşturur.

kopya.append(8)
print(f"Orijinal: {orijinal}")  # Çıktı: [5, 6, 7] -> Orijinal liste korundu.
print(f"Kopya:    {kopya}")     # Çıktı: [5, 6, 7, 8]
"""
