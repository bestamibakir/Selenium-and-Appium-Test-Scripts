# Selenium & Appium Test Scripts

Bu proje Selenium ve Appium ile test otomasyonu örneklerini içermektedir.

## 📁 Dosyalar

- `main.py`: Selenium ile Google arama otomasyonu örneği
- `appium_main.py`: Appium ile Yemeksepeti uygulaması indirme ve giriş otomasyonu

## 🛠️ Gereksinimler

- Python 3.x
- Selenium
- Appium Python Client
- Chrome WebDriver (Selenium için)
- Android Emulator veya Cihaz (Appium için)
- Appium Server (Appium için)

## 📦 Kurulum

1. Repoyu klonlayın:
```bash
git clone https://github.com/bestamibakir/Selenium-and-Appium-Test-Scripts.git
cd Selenium-and-Appium-Test-Scripts
```

2. Gerekli paketleri yükleyin:
```bash
pip install -r requirements.txt
```

3. Environment değişkenlerini ayarlayın:
```bash
cp .env.example .env
# .env dosyasını düzenleyip kendi bilgilerinizi girin
```

## 🚀 Kullanım

### Selenium Testi (Google Arama)
```bash
python main.py
```

### Appium Testi (Yemeksepeti)
```bash
# Önce Appium server'ı başlatın
appium

# Sonra test scriptini çalıştırın
python appium_main.py
```

## ⚙️ Konfigürasyon

`appium_main.py` dosyasında emülatör ayarlarını düzenleyebilirsiniz:
- `device_name`: Emülatör adı
- `udid`: Emülatör UDID

## 📝 Notlar

- `.env` dosyası hassas bilgiler içerdiği için GitHub'a yüklenmez
- Testleri çalıştırmadan önce emülatörün açık olduğundan emin olun
- Appium testleri için Appium server'ın çalışıyor olması gerekir

## 🔒 Güvenlik

Hassas bilgilerinizi (email, şifre) `.env` dosyasında saklayın ve asla GitHub'a yüklemeyin.

