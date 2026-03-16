[app]
# Uygulama adı
title = Not Defteri

# Paket adı (küçük harf, boşluksuz)
package.name = notdefteri

# Java paket adı
package.domain = org.notdefteri

# Ana Python dosyası
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json

# Uygulama versiyonu
version = 1.0.0

# Gerekli Python paketleri
requirements = python3,kivy==2.3.0,kivymd

# İzinler
android.permissions = WRITE_EXTERNAL_STORAGE, READ_EXTERNAL_STORAGE

# Android ayarları
android.minapi = 21
android.ndk = 25b
android.sdk = 33
android.ndk_api = 21
android.archs = arm64-v8a, armeabi-v7a

# Yönlendirme (portrait = dikey)
orientation = portrait

# Tam ekran
fullscreen = 0

# Uygulama ikonu (varsa)
# icon.filename = %(source.dir)s/assets/icon.png

# Splash ekranı (varsa)
# presplash.filename = %(source.dir)s/assets/splash.png

# Özellikler
android.features = android.hardware.touchscreen

[buildozer]
# Buildozer log seviyesi (0=error, 1=info, 2=debug)
log_level = 2

# Uyarıları hata olarak sayma
warn_on_root = 1
