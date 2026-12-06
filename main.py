import math
while True:
    try:
        sayi1 = float(input("Birinci sayıyı girin: "))
        sayi2 = float(input("İkinci sayıyı girin: "))
    except ValueError:
        print("Hata: Lütfen geçerli bir sayı girin!")
        continue

    islem = input("İşlem seçin (+, -, *, /, **, %, //, kok): ")

    if islem == "+":
        sonuc = sayi1 + sayi2
    elif islem == "-":
        sonuc = sayi1 - sayi2
    elif islem == "*":
        sonuc = sayi1 * sayi2
    elif islem == "/":
        if sayi2 == 0:
            print("Hata: Sıfıra bölünemez!")
            continue
        sonuc = sayi1 / sayi2
    elif islem == "**":
        if sayi1 < 0 and not sayi2.is_integer():
            print("Hata: Negatif sayının kesirli kuvveti alınamaz!")
            continue
        sonuc = sayi1 ** sayi2
    elif islem == "%":
        if sayi2 == 0:
            print("Hata: Sıfıra bölünemez!")
            continue
        sonuc = sayi1 % sayi2
    elif islem == "//":
        if sayi2 == 0:
            print("Hata: Sıfıra bölünemez!")
            continue
        sonuc = sayi1 // sayi2
    elif islem == "kok":
        if sayi1 < 0:
            print("Hata: Negatif sayının karekökü alınamaz!")
            continue
        sonuc = math.sqrt(sayi1)
    else:
        print("Hata: Geçersiz işlem!")
        continue

    print("Sonuç:", round(sonuc, 4))

    devam = input("Devam etmek istiyor musunuz? (e/h): ").lower()
    if devam == "h":
        print("Güle güle!")
        break
