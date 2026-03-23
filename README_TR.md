# 🚀 FitGirl & FuckingFast Otomatik İndirme Botu (IDM Uyumlu)

Bu araç, FitGirl Repacks sitesindeki FuckingFast.co linklerini otomatik ve hızlı bir şekilde indirmenizi sağlar.

Normal şartlarda büyük boyutlu oyunları indirirken karşımıza onlarca farklı link çıkar. Her bir link için tek tek tıklamak, 'Download' butonuna basmak ve araya giren can sıkıcı reklamları atlamak çok büyük bir zaman kaybıdır. Geliştirdiğimiz bu betik (script), tam olarak bu sorunu çözerek tüm süreci sizin yerinize zahmetsizce ve otomatik olarak halleder.

Tercihinize göre dosyaları ister doğrudan tarayıcınızın (Chrome) kendi indirme yöneticisiyle indirebilir, isterseniz de **Internet Download Manager (IDM)** kullanarak sıraya ekleyebilirsiniz. 

Uygulamayı ilk çalıştırdığınızda sistem sizi IDM eklenti kurulum sayfasına yönlendirecektir. Eğer IDM kullanmak istiyorsanız eklentiyi kurabilir, tercih etmiyorsanız eklentiyi kurmadan doğrudan `ENTER` tuşuna basarak işleme devam edebilirsiniz.

💡 **Geliştirici Tavsiyesi:** İndirme işlemlerini IDM ile yapmak çok daha etkilidir. İndirmeler ekrana geldikçe 'Daha Sonra İndir' butonuna basarak tüm dosyaları tek bir kuyrukta listeleyebilir ve dilediğiniz zaman maksimum hızda topluca indirebilirsiniz.

---

## ⚡ Kullanım (Kod veya Kurulum Gerektirmez!)

Python vb. hiçbir şey yüklemenize gerek yok! Direkt `.exe` olarak tıklayıp çalıştırabilirsiniz:

1. **[Releases (Sürümler)](#)** bölümünden uygulamanın son sürümünü (`IDM_Bot.exe` veya Zip arşivini) bilgisayarınıza indirin.
2. Programı bir klasöre çıkartın ve `IDM_Bot.exe` dosyasına çift tıklayarak çalıştırın.
3. Size açılan siyah ekranda **FitGirl Pastebin Linki**ni soracaktır (örn: `https://paste.fitgirl-repacks.site/?88387d...`). Orayı yapıştırıp `ENTER`'a basın.
4. Bot kendi kendine gidip bütün linkleri listeleyecek ve indirmeye başlayacaktır!

*(Eğer elinizde önceden alt alta hazır URL listesi varsa, programın yanına `linkler.txt` adında bir dosya oluşturup içine yapıştırarak link sorusunu boş geçip direkt indirebilirsiniz).*

---

## 👨‍💻 Geliştiriciler İçin (Kaynak Koddan Çalıştırma)

Eğer kodu geliştirmek veya `.py` formatında çalıştırmak isterseniz:

1. **Python Kurun** (Kurulum sırasında *Add to PATH* işaretli olmalıdır).
2. Terminali açın ve kütüphaneleri yükleyin:
   ```bash
   pip install selenium webdriver-manager
   ```
3. Ana kodu çalıştırın:
   ```bash
   python idm_otomasyon.py
   ```
*(Bot, her iki ihtimalde de çalıştırıldığı klasörü merkeze alır ve tüm profil/ayar dosyalarını `.py` veya `.exe` nin tam yanına çıkarır.)*
