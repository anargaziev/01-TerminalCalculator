import math
import streamlit as st


def guzel_goster(sayi):
    sayi = round(sayi, 4)
    if sayi.is_integer():
        return int(sayi)
    return sayi


def hesapla(sayi1, sayi2, islem):
    if islem == "+":
        return sayi1 + sayi2, None
    elif islem == "-":
        return sayi1 - sayi2, None
    elif islem == "*":
        return sayi1 * sayi2, None
    elif islem in ["/", "%", "//"]:
        if sayi2 == 0:
            return None, "Sıfıra bölünemez!"
        if islem == "/":
            return sayi1 / sayi2, None
        if islem == "%":
            return sayi1 % sayi2, None
        return sayi1 // sayi2, None
    elif islem == "**":
        if sayi1 < 0 and not sayi2.is_integer():
            return None, "Negatif sayının kesirli kuvveti alınamaz!"
        return sayi1 ** sayi2, None
    elif islem == "kok":
        if sayi1 < 0:
            return None, "Negatif sayının karekökü alınamaz!"
        return math.sqrt(sayi1), None


st.title("🧮 Hesap Makinesi")
st.write("Sayıları yazın, işlemi seçin ve = düğmesine basın.")

s1, s2, s3, s4, s5 = st.columns([3, 2, 3, 1, 3], vertical_alignment="center")

metin1 = s1.text_input("Birinci sayı", placeholder="8", label_visibility="collapsed")
islem = s2.selectbox(
    "İşlem",
    ["+", "-", "*", "/", "**", "%", "//", "kok"],
    label_visibility="collapsed"
)
metin2 = s3.text_input("İkinci sayı", placeholder="4", label_visibility="collapsed")

if s4.button("="):
    try:
        sayi1 = float(metin1)
        sayi2 = float(metin2) if islem != "kok" else 0.0
    except ValueError:
        st.error("Hata: Lütfen geçerli bir sayı girin!")
    else:
        sonuc, hata = hesapla(sayi1, sayi2, islem)
        if hata:
            st.error("Hata: " + hata)
        else:
            s5.markdown(f"## {guzel_goster(sonuc)}")