# 🚀 FitGirl & FuckingFast Auto-Downloader Bot (IDM Supported)

This tool allows you to quickly and automatically download FuckingFast.co links from the FitGirl Repacks website.

Normally, when downloading large games, you are faced with dozens of different links. Clicking each link one by one, hitting the 'Download' button, and skipping annoying ads is a huge waste of time. This script solves exactly this problem by handling the entire process effortlessly on your behalf.

Depending on your preference, you can either download the files directly using your browser's (Chrome) built-in download manager, or you can add them to a queue using **Internet Download Manager (IDM)**. 

When you run the application for the first time, the system will redirect you to the IDM extension installation page. If you want to use IDM, you can install the extension; if not, you can simply skip the installation and press the `ENTER` key to proceed directly.

💡 **Developer Advice:** It is highly recommended to use IDM for downloads. As the downloads appear on the screen, you can press the 'Download Later' button to list all the files in a single queue and download them all together at maximum speed whenever you prefer.

---

## ⚡ Usage (No Code or Installation Required!)

You don't need to install Python or anything else! You can run it directly as a standalone `.exe`:

1. Download the latest version of the application (`IDM_Bot.exe` or Zip archive) from the **[Releases](#)** section to your computer.
2. Extract the program to a folder and double-click the `IDM_Bot.exe` file to run it.
3. The console screen that opens will ask for the **FitGirl Pastebin Link** (e.g., `https://paste.fitgirl-repacks.site/?88387d...`). Paste it there and press `ENTER`.
4. The bot will automatically fetch the links from the site and start downloading!

*(If you already have a ready-made line-by-line URL list from somewhere else, you can simply create a file named `linkler.txt` next to the program, paste your links inside, leave the link question empty, and start downloading directly).*

---

## 👨‍💻 For Developers (Running from Source Code)

If you want to modify the code or run it in pure `.py` format:

1. **Install Python** (Make sure *Add to PATH* is checked during installation).
2. Open your terminal and install the required libraries:
   ```bash
   pip install selenium webdriver-manager
   ```
3. Run the main code:
   ```bash
   python idm_otomasyon.py
   ```
*(The bot uses dynamic pathing, therefore it will keep its configurations inside its startup folder regardless of execution method.)*

<br><br><hr><br><br>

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
