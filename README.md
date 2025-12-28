# Pistonlu Pompa Tasarım ve Animasyon Uygulaması

Modüler mimariye dönüştürülmüş geliştirilmiş versiyon.

## Proje Yapısı

```
piston-simulation/
├── main.py                          # Ana uygulama giriş noktası
├── config/
│   └── settings.py                 # Varsayılan parametreler ve ayarlar
├── modules/
│   ├── __init__.py
│   ├── models.py                   # Veri modelleri (PompaParametreleri, AnimasyonDurumu, vb.)
│   ├── ui.py                       # Tkinter UI bileşenleri
│   ├── drawing.py                  # Temel çizim bileşenleri (Silindir, Su, Piston, Krank)
│   ├── components.py               # Valf ve boru sistemi çizimi
│   └── animation.py                # Animasyon kontrolü ve hesaplamalar
├── pumpsimu_1.py                   # Orijinal tek dosya (yedek)
└── README.md                        # Bu dosya
```

## Modüller Açıklaması

### `config/settings.py`
- Tüm varsayılan parametreleri içerir
- Renk şeması tanımı
- Animasyon ayarları
- Verimlilik sabitleri

### `modules/models.py`
- **PompaParametreleri**: Pompa tasarım parametrelerini yönetir
- **AnimasyonDurumu**: Animasyon çalışma durumunu takip eder
- **PompaGrafigiVerileri**: Grafik verileri yönetir

### `modules/ui.py`
- **UIKurulucu**: Tkinter UI bileşenlerini oluşturur ve yönetir
- Giriş alanları, kontrol butonları, metin widget'ları

### `modules/drawing.py`
Temel çizim bileşenleri:
- **SilindirCizici**: Silindir geometrisi
- **SuCizici**: Su ve sıvı görünümü
- **PistonCizici**: Piston hareketi
- **KrankMekanizmasi**: Krank milinin animasyonu

### `modules/components.py`
Pompa bileşenleri:
- **ValfSistemi**: Emme ve tahliye valflerinin çizimi ve kontrolü
- **BoruSistemi**: Boru sisteminin çizimi ve sıvı akışı simülasyonu

### `modules/animation.py`
Animasyon ve hesaplamalar:
- **AnimasyonKontrolcusu**: Animasyon döngüsünü yönetir
- **HesaplamalarModulu**: Teknik hesaplamalar (piston konumu, performans, vb.)
- **MetnGuncelleme**: Durum ve performans metinlerini oluşturur

### `main.py`
- **PistonluPompaUygulamasi**: Ana sınıf, tüm modülleri koordine eder

## Çalıştırma

```bash
python main.py
```

## Avantajlar (Modüler Yapı)

✅ **Yönetilebilirlik**: Her modülün spesifik sorumluluğu var
✅ **Bakım Kolaylığı**: Değişiklikler belirli dosyalarda yapılır
✅ **Test Edilebilirlik**: Her modül bağımsız test edilebilir
✅ **Yeniden Kullanılabilirlik**: Modüller başka projelerde kullanılabilir
✅ **Ölçeklenebilirlik**: Yeni özellikler kolayca eklenebilir
✅ **Okunabilirlik**: Kod daha düzenli ve anlaşılır

## Yeniden Düzenleme İşlemi

Orijinal 1364 satırlık `pumpsimu_1.py` şu şekilde bölündü:

| Dosya | İçerik | Satır Sayısı |
|-------|--------|------------|
| config/settings.py | Parametreler ve ayarlar | ~45 |
| modules/models.py | Veri modelleri | ~75 |
| modules/ui.py | Kullanıcı Arayüzü | ~240 |
| modules/drawing.py | Temel çizim | ~220 |
| modules/components.py | Valf ve boru sistemi | ~350 |
| modules/animation.py | Animasyon ve hesaplamalar | ~250 |
| main.py | Ana uygulama | ~380 |

**Toplam**: Fonksiyonalite 100% aynı, kod daha organize

## Değişiklik Yapma Örnekleri

### 1. Renk Değiştirmek
`config/settings.py` dosyasında COLORS sözlüğünü düzenleyin:
```python
COLORS = {
    'silindir_edge': '#newcolor',
    # ...
}
```

### 2. Yeni Bir Hesaplama Eklemek
`modules/animation.py` içinde `HesaplamalarModulu` sınıfına yeni statik metot ekleyin:
```python
@staticmethod
def yeni_hesaplama():
    # kod
    return sonuc
```

### 3. UI Düzenini Değiştirmek
`modules/ui.py` içinde `UIKurulucu` sınıfını düzenleyin

### 4. Yeni Bir Çizim Elemanı Eklemek
`modules/drawing.py` veya `modules/components.py` içinde yeni sınıf oluşturun

## Uygulamanın Özellikleri

- 🔧 Gerçekçi piston-krank mekanizması
- 💧 Sıvı akışı simülasyonu
- 📊 Performans grafikleri
- ⚙️ Parametrik tasarım
- 🎨 Renkli görselleştirme
- 📈 Teknik hesaplamalar
- 🎬 Düzgün animasyon

## İhtiyaç Duyulan Kütüphaneler

```
matplotlib
numpy
tkinter (Python'un standart kütüphanesi)
```

## Notlar

- Orijinal `pumpsimu_1.py` dosyası `pumpsimu_1.py` olarak saklanmıştır
- Tüm işlevsellik korunmuştur
- Performans etkilenmemiştir
- Kodlar Python 3.7+ ile uyumludur

## Gelecek İyileştirmeler

- JSON konfigürasyonları yükleme/kaydetme
- Açıklamalı dokümantasyon
- Unit testler
- Ek optimizasyonlar
