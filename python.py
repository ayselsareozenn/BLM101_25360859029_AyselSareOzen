def ASCII_goster(metin):                                       #def fonksiyon yapmak için kullanılır.
    print("\n--- ASCII TABLOSU ---")
    print("Karakter | Ondalik hali | İkilik hali")

    for karakter in metin:                                      #metindeki karakterleri tek tek dolaşır.
        sayi = ord(karakter)                                    #ord fonksiyonu ASCII şekline getirir.
        ikilik = format(sayi, "08b")                            #format fonksiyonu ikilik sisteme çevirir.
                                                                #08b sayının en az 8 basamaklı gösterimini sağlar.
        print(karakter   , "     |     ", sayi    , "     |    ", ikilik)


def sezar_sifrelemesi(metin, anahtar):
    sonuc = ""                                                     #boş metin oluşturdum.

    for harf in metin:
        if 'A' <= harf <= 'Z':
            yeni = chr((ord(harf) - 65 + anahtar) % 26 + 65)       #ord harfin sayısal değerini buldu, -65 A harfini sıfır konumuna getirdi, anahtarla harfi kaydırdım,+65 tekrar ASCII değerine dönüştürmeye hazırladı ve chr sayıyı harfe dönüştürdü.
            sonuc = sonuc + yeni                                   # %26 harfin dışına çıkmasını önler.
    
        elif 'a' <= harf <= 'z':           
            yeni = chr((ord(harf) - 97 + anahtar) % 26 + 97)       #aynı işlem,tek farkı küçük harflerin ASCII başlangıcı 97 olduğu için 97 kullandım.
            sonuc = sonuc + yeni

        else:
            sonuc = sonuc + harf                                   #harf değilse olduğu gibi bırakır.

    return sonuc


def sezar_coz(metin, anahtar):
    sonuc = sezar_sifrelemesi(metin, -anahtar)                     #burda geri kaydırdığımız için - kullandım.
    return sonuc


while True:                                                          
    print("\n===== ASCII VE SEZAR ŞİFRELEME =====")
    print("1- ASCII değerlerini göster")
    print("2- Metni şifrele")
    print("3- Şifreli metni çöz")

    secim = input("Seçiminiz: ")

    if secim == "1":
        metin = input("Metninizi giriniz: ")
        ASCII_goster(metin)

    elif secim == "2":
        metin = input("Şifrelenecek metni giriniz: ")
        anahtar = input("Anahtar sayisini giriniz: ")

        if anahtar.isdigit():                                     # .isdigit rakam kontrolü yapar.
            anahtar = int(anahtar)                                
            sonuc = sezar_sifrelemesi(metin, anahtar)
            print("Şifrelenmiş metin:", sonuc)

        else:
            print("Lütfen anahtari sayi giriniz!!!!!!")

    elif secim == "3":
        metin = input("Çözülecek metni giriniz: ")
        anahtar = input("Anahtar sayisini giriniz: ")

        if anahtar.isdigit():
            anahtar = int(anahtar)
            sonuc = sezar_coz(metin, anahtar)
            print("Çözülmüş metin:", sonuc)

        else:
            print("Lütfen anahtari  sayi giriniz!!")

       
    else:
     print(":( Hatali seçim yaptiniz !!!!!")
