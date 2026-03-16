# Not Defteri - Android APK

Kivy ile yazılmış, Android'de çalışan mobil not defteri uygulaması.

## Özellikler

- Not ekleme, düzenleme, silme
- Notlarda arama
- Notlar yerel `notes.json` dosyasına kaydedilir
- Material Design renkler

## APK Derleme

### Gereksinimler

```bash
pip install buildozer
sudo apt install -y git zip unzip openjdk-17-jdk python3-pip autoconf libtool
```

### Derleme Adımları

```bash
cd notes_app

# İlk derleme (~10-20 dk, internet gerekli)
buildozer android debug

# APK çıktısı:
# bin/notdefteri-1.0.0-arm64-v8a_armeabi-v7a-debug.apk
```

### Telefona Yükleme

```bash
# USB ile bağlıyken (ADB gerekli)
buildozer android deploy run

# Ya da APK'yı telefona kopyalayıp manuel yükleyin
# (Bilinmeyen kaynaklar iznini açmayı unutmayın)
```

## Bilgisayarda Test Etme

```bash
pip install kivy
python main.py
```
