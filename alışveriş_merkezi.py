urunler=[]
fıyatlar=[]
adet=int(input("Kaç ürün eklemek istiyorsunuz: "))
for i in range(adet):
    urun=input("Ürün adı: ")
    fıyat=float(input("Ürün fiyatı: "))
    urunler.append(urun)
    fıyatlar.append(fıyat)

toplam=0
print("\nÜrünler ve fiyatları:")
for i in range(adet):
    print(f"{urunler[i]}: {fıyatlar[i]} TL")
    toplam+=fıyatlar[i]
print(f"\nToplam fiyat: {toplam} TL")