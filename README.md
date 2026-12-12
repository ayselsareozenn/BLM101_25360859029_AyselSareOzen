# ASCII Dönüştürücü ve Sezar Şifreleme Uygulaması

Bu proje, kullanıcıdan alınan metinlerin **ASCII** (ondalık ve 8-bit ikilik/binary) karşılıklarını hesaplayan ve **Sezar Şifreleme (Caesar Cipher)** algoritması ile metin şifreleme ve şifre çözme işlemlerini gerçekleştiren konsol tabanlı bir Python uygulamasıdır.

---

## Projenin Amacı ve Özellikleri

* **ASCII ve İkilik Sistem Gösterimi:** Girilen metindeki her bir karakterin standart ASCII tablosundaki ondalık (`decimal`) sayısal değerini ve 8 basamaklı ikilik (`binary`) karşılığını tablo halinde listeler.
* **Sezar Şifreleme:** İngilizce alfabedeki büyük (`A-Z`) ve küçük (`a-z`) harfleri, kullanıcının belirlediği anahtar değeri kadar ileri kaydırarak şifreli metin üretir.
* **Şifre Çözme:** Şifrelenmiş metni, anahtar değeri kadar geri kaydırarak orijinal haline dönüştürür.
* **Girdi Kontrolü ve Menü Yapısı:** Anahtar girişlerinde sayısal doğrulama (`.isdigit()`) yapar ve kullanıcı `0` girene kadar kesintisiz çalışır.

---

## Algoritmik Mantık

Uygulama üç temel fonksiyon ve bir ana kontrol döngüsü üzerine kuruludur:

1. **`ASCII_goster(metin)`:**
   * Metindeki her karakter `for` döngüsü ile tek tek gezilir.
   * `ord(karakter)` fonksiyonu ile karakterin ASCII ondalık değeri elde edilir.
   * `format(sayi, "08b")` ifadesi ile ondalık sayı 8 bitlik ikilik sayı sistemine dönüştürülür ve ekrana yazdırılır.

2. **`sezar_sifrelemesi(metin, anahtar)`:**
   * Metindeki her karakterin büyük harf (`'A' <= harf <= 'Z'`) veya küçük harf (`'a' <= harf <= 'z'`) olup olmadığı kontrol edilir.
   * **Büyük harfler için:** `chr((ord(harf) - 65 + anahtar) % 26 + 65)` formülü uygulanır. ASCII tablosunda `'A'` harfi `65` olduğu için karakter `0-25` aralığına çekilir, anahtar eklenir, `% 26` (mod 26) ile alfabe sınırları içinde kalması sağlanır ve tekrar `65` eklenerek karaktere çevrilir.
   * **Küçük harfler için:** ASCII tablosunda `'a'` harfi `97` olduğundan aynı işlem `97` taban değeri ile (`chr((ord(harf) - 97 + anahtar) % 26 + 97)`) gerçekleştirilir.
   * Harf dışındaki karakterler (boşluk, rakam, noktalama işaretleri) değiştirilmeden sonuç metnine eklenir.

3. **`sezar_coz(metin, anahtar)`:**
   * Şifreleme işleminin tersini yapmak üzere `sezar_sifrelemesi(metin, -anahtar)` fonksiyonunu negatif anahtar değeriyle çağırarak harfleri geriye doğru kaydırır.

---

## Nasıl Çalıştırılır?

### Gereksinimler
* Bilgisayarınızda **Python 3.x** sürümünün kurulu olması yeterlidir. Harici bir kütüphane gerektirmez.

### Çalıştırma Adımları
1. Depoyu bilgisayarınıza indirin veya klonlayın:
