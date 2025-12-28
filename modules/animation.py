# Animasyon ve güncelleme fonksiyonları

import numpy as np
from matplotlib.animation import FuncAnimation

class AnimasyonKontrolcusu:
    """Animasyon kontrolü ve çerçeve güncellemesi yönetir"""
    
    def __init__(self):
        self.animation = None
        self.aktif = False
    
    def baslat(self, fig, update_func, frames=360, interval=50):
        """Animasyonu başlatır"""
        self.animation = FuncAnimation(
            fig, update_func,
            frames=frames, interval=interval, blit=False
        )
        self.aktif = True
        return self.animation
    
    def durdur(self):
        """Animasyonu durdurur"""
        self.aktif = False
        if self.animation:
            self.animation.event_source.stop()

class HesaplamalarModulu:
    """Teknik hesaplamaları yönetir"""
    
    @staticmethod
    def hesapla_piston_konumu(strok_boy, silindir_boy, stroke_acisi):
        """Piston konumunu sinüs dalgasıyla hesaplar"""
        angle_rad = np.radians(stroke_acisi)
        piston_offset = strok_boy/2 * (1 - np.cos(angle_rad))
        cy = 0
        return cy + (silindir_boy - strok_boy)/2 + piston_offset
    
    @staticmethod
    def hesapla_valf_durumları(stroke_acisi):
        """Valf durumlarını belirler"""
        emme_acik = (0 <= stroke_acisi < 180)
        tahliye_acik = (180 <= stroke_acisi < 360)
        return emme_acik, tahliye_acik
    
    @staticmethod
    def hesapla_performans(silindir_cap, strok_boy, devir_sayisi, 
                          emme_boru_cap, tahliye_boru_cap,
                          basinc=5.0, verimlilik=0.85, mekanik_verimlilik=0.7):
        """Pompa performansını hesaplar"""
        # Alan hesaplamaları
        piston_alan = np.pi * (silindir_cap/2)**2  # mm²
        strok_hacim = piston_alan * strok_boy / 1e6  # Litre
        
        # Debi hesaplamaları
        dakika_debisi = strok_hacim * (devir_sayisi / 2)  # L/dak
        saat_debisi = dakika_debisi * 60  # L/saat
        
        # Boru kesit alanları
        emme_boru_alan = np.pi * (emme_boru_cap/2)**2 if emme_boru_cap > 0 else 1
        tahliye_boru_alan = np.pi * (tahliye_boru_cap/2)**2 if tahliye_boru_cap > 0 else 1
        
        # Akış hızları
        piston_hiz_ort = (2 * strok_boy * devir_sayisi) / (60 * 1000)  # m/s
        emme_akis_hizi = dakika_debisi / (emme_boru_alan * 60) * 1000
        tahliye_akis_hizi = dakika_debisi / (tahliye_boru_alan * 60) * 1000
        
        # Güç gereksinimi
        guc_watt = (strok_hacim * 1e-3 * basinc * 1e5 * devir_sayisi) / (60 * 2 * mekanik_verimlilik)
        
        return {
            'piston_alan': piston_alan,
            'strok_hacim': strok_hacim,
            'dakika_debisi': dakika_debisi,
            'saat_debisi': saat_debisi,
            'piston_hiz_ort': piston_hiz_ort,
            'emme_akis_hizi': emme_akis_hizi,
            'tahliye_akis_hizi': tahliye_akis_hizi,
            'guc_watt': guc_watt,
            'verimlilik': verimlilik
        }
    
    @staticmethod
    def hesapla_grafik_verileri(devir_sayisi, strok_boy, silindir_cap):
        """Grafik için verileri hesaplar"""
        t = np.linspace(0, 2 * 2*np.pi, 200)
        
        # Piston konumu (sinüs dalgası)
        piston_konum = strok_boy/2 * (1 - np.cos(t))
        
        # Hacimsel debi (piston hızının türevi)
        piston_hizi = np.gradient(piston_konum, t) * (devir_sayisi / 60) * (2*np.pi)
        debi = piston_hizi * np.pi * (silindir_cap/2)**2 / 1000  # L/s
        
        # Valf durumları
        emme_valf = (np.sin(t) > 0).astype(float) * 0.8 + 0.2
        tahliye_valf = (np.sin(t) < 0).astype(float) * 0.8 + 0.2
        
        return {
            'zaman': t,
            'piston_konum': piston_konum,
            'debi': debi,
            'emme_valf': emme_valf,
            'tahliye_valf': tahliye_valf
        }

class MetnGuncelleme:
    """Durum ve performans metinlerini yönetir"""
    
    @staticmethod
    def olustur_durum_metni(animasyon_aktif, devir_sayisi, stroke_acisi,
                           emme_acik, piston_y_konum, su_yuksekligi,
                           emme_depo_su_height, emme_boru_govde_width, emme_boru_sivi_width,
                           tahliye_depo_su_height, tahliye_boru_govde_width, tahliye_boru_sivi_width,
                           silindir_boy, strok_boy, silindir_cap):
        """Durum metnini oluşturur"""
        durum = ""
        
        if animasyon_aktif:
            durum += "📊 ANİMASYON ÇALIŞIYOR\n"
            durum += f"🔧 Devir: {devir_sayisi:.0f} RPM\n"
            durum += f"📐 Krank Açısı: {stroke_acisi:.0f}°\n"
            
            if emme_acik:
                durum += "🟢 EMME AŞAMASI\n"
                durum += "   • Emme valfı AÇIK\n"
                durum += "   • Tahliye valfı KAPALI\n"
                durum += "   • Sıvı emme deposundan silindire akıyor\n"
                durum += "   • Silindire sıvı doluyor\n"
            else:
                durum += "🔴 BASMA AŞAMASI\n"
                durum += "   • Emme valfı KAPALI\n"
                durum += "   • Tahliye valfı AÇIK\n"
                durum += "   • Sıvı silindirden tahliye deposuna akıyor\n"
                durum += "   • Sıvı dışarı basılıyor\n"
            
            durum += f"\n📍 Piston Konumu: {piston_y_konum:.0f} mm"
            durum += f"\n💧 Silindirdeki Su: {su_yuksekligi:.0f} mm"
            
            if emme_depo_su_height > 0 and silindir_boy * 0.6 > 0:
                emme_yuzde = int(emme_depo_su_height / (silindir_boy * 0.6) * 100)
                durum += f"\n📉 Emme Deposu: %{emme_yuzde}"
                if emme_boru_govde_width > 0:
                    boru_doluluk = int(emme_boru_sivi_width / emme_boru_govde_width * 100)
                    durum += f" | Boru: %{boru_doluluk}"
            
            if tahliye_depo_su_height > 0 and silindir_boy * 0.6 > 0:
                tahliye_yuzde = int(tahliye_depo_su_height / (silindir_boy * 0.6) * 100)
                durum += f"\n📈 Tahliye Deposu: %{tahliye_yuzde}"
                if tahliye_boru_govde_width > 0:
                    boru_doluluk = int(tahliye_boru_sivi_width / tahliye_boru_govde_width * 100)
                    durum += f" | Boru: %{boru_doluluk}"
        else:
            durum += "⏸ ANİMASYON DURDU\n"
            durum += "▶ Butonuna basarak başlatın\n\n"
            durum += "📋 POMPA PARAMETRELERİ:\n"
            durum += f"• Strok Boyu: {strok_boy:.0f} mm\n"
            durum += f"• Devir Sayısı: {devir_sayisi:.0f} RPM\n"
            durum += f"• Silindir Çapı: {silindir_cap:.0f} mm\n"
            durum += f"• Silindir Boyu: {silindir_boy:.0f} mm"
        
        return durum
    
    @staticmethod
    def olustur_perf_metni(parametreler, emme_yuva_cap, emme_valf_bas_cap, emme_boru_cap,
                          tahliye_yuva_cap, tahliye_valf_bas_cap, tahliye_boru_cap,
                          emme_acik, tahliye_acik, akis_hizi_carpi,
                          emme_boru_sivi_width=0, emme_boru_govde_width=1,
                          tahliye_boru_sivi_width=0, tahliye_boru_govde_width=1):
        """Performans metnini oluşturur"""
        perf = f"""
📈 PERFORMANS HESAPLAMALARI
────────────────────────
Temel Parametreler:
• Piston Alanı: {parametreler['piston_alan']:.0f} mm²
• Strok Hacmi: {parametreler['strok_hacim']:.3f} L
• Devir: {parametreler['dakika_debisi']/(parametreler['strok_hacim']*(0.5)):.0f} RPM

Debi Hesapları:
• Dakika Debi: {parametreler['dakika_debisi']:.2f} L/dak
• Saat Debi: {parametreler['saat_debisi']:.2f} L/saat
• Piston Ort. Hız: {parametreler['piston_hiz_ort']:.2f} m/s

Emme Sistemi:
• Yuvası: Ø{emme_yuva_cap:.1f} mm
• Valf Başı: Ø{emme_valf_bas_cap:.1f} mm
• Boru İçi: Ø{emme_boru_cap:.1f} mm
• Akış Hızı: {parametreler['emme_akis_hizi']:.1f} m/s

Tahliye Sistemi:
• Yuvası: Ø{tahliye_yuva_cap:.1f} mm
• Valf Başı: Ø{tahliye_valf_bas_cap:.1f} mm
• Boru İçi: Ø{tahliye_boru_cap:.1f} mm
• Akış Hızı: {parametreler['tahliye_akis_hizi']:.1f} m/s

Valf Konfigürasyonu:
• Emme Valf: {'AÇIK' if emme_acik else 'KAPALI'}
• Tahliye Valf: {'AÇIK' if tahliye_acik else 'KAPALI'}
• Valf Tipi: Eksene Paralel Hareket

Akış Durumu:
• Emme Boru Doluluk: {int(emme_boru_sivi_width / emme_boru_govde_width * 100) if emme_boru_govde_width > 0 else 0}%
• Tahliye Boru Doluluk: {int(tahliye_boru_sivi_width / tahliye_boru_govde_width * 100) if tahliye_boru_govde_width > 0 else 0}%

Verimlilik:
• Teorik Debi: {parametreler['dakika_debisi']:.1f} L/dak
• Pratik Debi (%{int(parametreler['verimlilik']*100)}): {parametreler['dakika_debisi']*parametreler['verimlilik']:.1f} L/dak
• Akış Çarpanı: {akis_hizi_carpi:.1f}x
"""
        return perf
