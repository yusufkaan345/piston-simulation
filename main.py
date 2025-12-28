# Ana Pompa Uygulaması - Modüler Versiyon

import tkinter as tk
from tkinter import messagebox
import numpy as np

from config.settings import DEFAULT_VALUES, WINDOW_TITLE, COLORS, DEFAULT_ANIM_SPEED
from config.settings import DEFAULT_FLUID_ALPHA, DEFAULT_FLUID_SPEED_MULTIPLIER
from config.settings import VALVE_HEAD_MIN_RATIO, MAX_STROKE_RATIO

from modules.models import PompaParametreleri, AnimasyonDurumu
from modules.ui import UIKurulucu
from modules.animation import AnimasyonKontrolcusu, HesaplamalarModulu, MetnGuncelleme
from modules.drawing import SilindirCizici, SuCizici, PistonCizici, KrankMekanizmasi
from modules.components import ValfSistemi, BoruSistemi

class PistonluPompaUygulamasi:
    """Ana pompa uygulaması sınıfı"""
    
    def __init__(self, root):
        self.root = root
        
        # Parametreler
        self.parametreler = PompaParametreleri(DEFAULT_VALUES)
        self.durum = AnimasyonDurumu()
        
        # Çizim bileşenleri
        self.silindir_cizici = SilindirCizici()
        self.su_cizici = SuCizici()
        self.piston_cizici = PistonCizici()
        self.krank = KrankMekanizmasi()
        self.valfler = ValfSistemi()
        self.borular = BoruSistemi()
        
        # Animasyon kontrolcüsü
        self.anim_kontrol = AnimasyonKontrolcusu()
        
        # UI kurulumu
        self.ui = UIKurulucu(root, DEFAULT_VALUES, COLORS)
        self.left_frame, self.center_frame, self.right_frame = self.ui.setup_main_ui()
        
        # UI bileşenlerini oluştur
        self.ui.create_input_fields(self.left_frame)
        self.fig, self.ax_main, self.ax_graph, self.canvas = self.ui.setup_animation_area(self.center_frame)
        self.ui.create_control_panel(self.right_frame)
        
        # Denetçileri bağla
        self.baglanti_kurulumu()
        
        # İlk çizimi yap
        self.pompayi_ciz()
    
    def baglanti_kurulumu(self):
        """UI bileşenlerini fonksiyonlara bağlar"""
        self.ui.widgets['ciz_button'].config(command=self.pompayi_ciz)
        self.ui.widgets['varsayilan_button'].config(command=self.varsayilanlari_yukle)
        
        self.ui.widgets['baslat_button'].config(command=self.animasyon_baslat)
        self.ui.widgets['durdur_button'].config(command=self.animasyon_durdur)
        self.ui.widgets['sifirla_button'].config(command=self.animasyon_sifirla)
    
    def parametreleri_guncelle(self):
        """UI'den parametreleri günceller"""
        try:
            self.parametreler.silindir_cap = self.ui.vars['silindir_cap'].get()
            self.parametreler.silindir_boy = self.ui.vars['silindir_boy'].get()
            self.parametreler.strok_boy = self.ui.vars['strok_boy'].get()
            self.parametreler.devir_sayisi = self.ui.vars['devir_sayisi'].get()
            self.parametreler.valf_aciklik = np.radians(self.ui.vars['valf_aciklik'].get())
            
            self.parametreler.emme_yuva_cap = self.ui.vars['emme_yuva_cap'].get()
            self.parametreler.emme_valf_bas_cap = self.ui.vars['emme_valf_bas_cap'].get()
            self.parametreler.emme_boru_cap = self.ui.vars['emme_boru_cap'].get()
            
            self.parametreler.tahliye_yuva_cap = self.ui.vars['tahliye_yuva_cap'].get()
            self.parametreler.tahliye_valf_bas_cap = self.ui.vars['tahliye_valf_bas_cap'].get()
            self.parametreler.tahliye_boru_cap = self.ui.vars['tahliye_boru_cap'].get()
            
            self.parametreler.sivi_rengi = self.ui.vars['sivi_rengi'].get()
            self.parametreler.sivi_alpha = self.ui.vars['sivi_alpha'].get()
            self.parametreler.akis_hizi_carpi = self.ui.vars['akis_hizi'].get()
        except tk.TclError:
            pass
    
    def parametreleri_dogrula(self):
        """Parametreleri doğrular"""
        errors = self.parametreler.validate()
        
        if errors:
            self.ui.show_error("Hata", "\n".join(errors))
            return False
        
        # Ek kontroller
        if self.parametreler.emme_valf_bas_cap < self.parametreler.emme_yuva_cap * VALVE_HEAD_MIN_RATIO:
            yeni_cap = self.parametreler.emme_yuva_cap * VALVE_HEAD_MIN_RATIO
            self.ui.show_warning("Uyarı", "Emme valfı baş çapı ayarlandı")
            self.parametreler.emme_valf_bas_cap = yeni_cap
            self.ui.vars['emme_valf_bas_cap'].set(yeni_cap)
        
        if self.parametreler.tahliye_valf_bas_cap < self.parametreler.tahliye_yuva_cap * VALVE_HEAD_MIN_RATIO:
            yeni_cap = self.parametreler.tahliye_yuva_cap * VALVE_HEAD_MIN_RATIO
            self.ui.show_warning("Uyarı", "Tahliye valfı baş çapı ayarlandı")
            self.parametreler.tahliye_valf_bas_cap = yeni_cap
            self.ui.vars['tahliye_valf_bas_cap'].set(yeni_cap)
        
        if self.parametreler.strok_boy > self.parametreler.silindir_boy * MAX_STROKE_RATIO:
            yeni_strok = self.parametreler.silindir_boy * MAX_STROKE_RATIO
            self.ui.show_warning("Uyarı", "Strok boyu ayarlandı")
            self.parametreler.strok_boy = yeni_strok
            self.ui.vars['strok_boy'].set(yeni_strok)
        
        return True
    
    def pompayi_ciz(self):
        """Pompayı çizer"""
        try:
            # Animasyonu durdur
            self.animasyon_durdur()
            
            # Parametreleri güncelle
            self.parametreleri_guncelle()
            
            # Parametreleri doğrula
            if not self.parametreleri_dogrula():
                return
            
            # Çizimleri temizle
            self.ax_main.clear()
            self.ax_graph.clear()
            
            # Değerleri al (kısayol)
            cx, cy = 0, 0
            cap = self.parametreler.silindir_cap
            boy = self.parametreler.silindir_boy
            strok = self.parametreler.strok_boy
            
            # Silindir çiz
            self.silindir_cizici.ciz_silindir(self.ax_main, cx, cy, cap, boy, COLORS)
            
            # Su çiz
            self.su_cizici.ciz_su(self.ax_main, cx, cy, cap, strok,
                                 self.parametreler.sivi_rengi, self.parametreler.sivi_alpha)
            
            # Piston konumunu ayarla (orta pozisyon)
            self.durum.piston_y_konum = cy + (boy - strok)/2
            
            # Piston çiz
            self.piston_cizici.ciz_piston(self.ax_main, cx, self.durum.piston_y_konum,
                                         cap, strok, COLORS)
            
            # Krank mekanizmasını çiz
            self.krank.ciz_krank_mekanizmasi(self.ax_main, cx, cy, boy, strok,
                                            self.durum.piston_y_konum, cap,
                                            self.durum.stroke_acisi, COLORS)
            
            # Valfleri çiz
            self.valfler.ciz_valfler(self.ax_main, cx, cy, cap,
                                    self.parametreler.emme_yuva_cap,
                                    self.parametreler.emme_valf_bas_cap,
                                    self.parametreler.tahliye_yuva_cap,
                                    self.parametreler.tahliye_valf_bas_cap, COLORS)
            
            # Boru sistemini çiz
            self.borular.ciz_boru_sistemi(self.ax_main, cx, cy, cap, boy,
                                         self.parametreler.emme_boru_cap,
                                         self.parametreler.tahliye_boru_cap,
                                         self.valfler.emme_yuva_x, self.valfler.emme_yuva_y,
                                         self.valfler.tahliye_yuva_x, self.valfler.tahliye_yuva_y,
                                         self.parametreler.sivi_rengi,
                                         self.parametreler.sivi_alpha, COLORS)
            
            # Grafiği çiz
            self.ciz_grafik()
            
            # Eksenleri ayarla
            self.ax_main.set_aspect('equal', 'box')
            margin = cap * 2.5
            self.ax_main.set_xlim(cx - margin, cx + margin)
            self.ax_main.set_ylim(cy - boy * 0.5, cy + boy * 1.4)
            self.ax_main.axis('off')
            
            # Başlık
            title_text = (
                f"ANİMASYONLU PİSTONLU POMPA\n"
                f"Devir: {self.parametreler.devir_sayisi:.0f} RPM | Strok: {strok:.0f}mm"
            )
            self.ax_main.set_title(title_text, fontsize=14, fontweight='bold', pad=20)
            
            # Durum ve performans metinlerini güncelle
            self.guncelle_durum()
            self.guncelle_performans()
            
            # Canvas'ı güncelle
            self.canvas.draw()
            
        except Exception as e:
            self.ui.show_error("Hata", f"Çizim sırasında hata oluştu:\n{str(e)}")
    
    def ciz_grafik(self):
        """Performans grafiğini çizer"""
        veri = HesaplamalarModulu.hesapla_grafik_verileri(
            self.parametreler.devir_sayisi,
            self.parametreler.strok_boy,
            self.parametreler.silindir_cap
        )
        
        t = veri['zaman']
        piston_konum = veri['piston_konum']
        debi = veri['debi']
        emme_valf = veri['emme_valf']
        tahliye_valf = veri['tahliye_valf']
        
        # Piston konumu grafiği
        self.ax_graph.plot(t, piston_konum/self.parametreler.strok_boy, 'b-', 
                          linewidth=2, label='Piston Konumu')
        
        # Debi grafiği
        self.ax_graph.plot(t, debi/np.max(np.abs(debi)), 'r-', linewidth=2, label='Debi (Normalize)')
        
        # Valf durumları
        self.ax_graph.fill_between(t, 0, emme_valf, alpha=0.3, color='green', label='Emme Valfı Açık')
        self.ax_graph.fill_between(t, 0, tahliye_valf, alpha=0.3, color='orange', label='Tahliye Valfı Açık')
        
        self.ax_graph.set_xlabel('Krank Açısı (rad)')
        self.ax_graph.set_ylabel('Normalize Değerler')
        self.ax_graph.set_title('Pompa Performans Grafiği')
        self.ax_graph.legend(loc='upper right')
        self.ax_graph.grid(True, alpha=0.3)
        
        # X ekseni açıklamaları
        self.ax_graph.set_xticks([0, np.pi/2, np.pi, 3*np.pi/2, 2*np.pi, 
                                  5*np.pi/2, 3*np.pi, 7*np.pi/2, 4*np.pi])
        self.ax_graph.set_xticklabels(['0°', '90°', '180°', '270°', '360°', 
                                       '450°', '540°', '630°', '720°'])
        
        # Mevcut konumu göster
        self.grafik_nokta, = self.ax_graph.plot([0], [0], 'ko', markersize=10, zorder=5)
    
    def animasyon_baslat(self):
        """Animasyonu başlatır"""
        if self.durum.aktif:
            return
        
        self.parametreleri_guncelle()
        self.durum.aktif = True
        
        interval = 1000 / (self.parametreler.devir_sayisi * self.ui.vars['anim_hizi'].get())
        
        anim = self.anim_kontrol.baslat(self.fig, self.animasyon_cercevesi,
                                       frames=360, interval=interval)
        
        self.canvas.draw()
        self.guncelle_durum()
    
    def animasyon_durdur(self):
        """Animasyonu durdurur"""
        self.durum.aktif = False
        self.anim_kontrol.durdur()
        self.guncelle_durum()
    
    def animasyon_sifirla(self):
        """Animasyonu sıfırlar"""
        self.animasyon_durdur()
        self.durum.reset()
        self.pompayi_ciz()
    
    def animasyon_cercevesi(self, frame):
        """Her bir animasyon karesini günceller"""
        if not self.durum.aktif:
            return
        
        try:
            self.parametreleri_guncelle()
            
            # Krank açısı
            self.durum.stroke_acisi = frame % 360
            
            # Piston konumunu hesapla
            self.durum.piston_y_konum = HesaplamalarModulu.hesapla_piston_konumu(
                self.parametreler.strok_boy,
                self.parametreler.silindir_boy,
                self.durum.stroke_acisi
            )
            
            # Piston güncelle
            self.piston_cizici.update_piston(self.durum.piston_y_konum,
                                            self.parametreler.silindir_cap)
            
            # Su güncelle
            self.su_cizici.update_su(self.durum.piston_y_konum, 0,
                                    self.parametreler.silindir_cap,
                                    self.parametreler.sivi_rengi,
                                    self.parametreler.sivi_alpha)
            
            # Krank güncelle
            self.krank.update_krank(0, 0, self.parametreler.silindir_boy,
                                   self.parametreler.strok_boy,
                                   self.durum.piston_y_konum,
                                   self.parametreler.silindir_cap,
                                   self.durum.stroke_acisi)
            
            # Valf durumlarını güncelle
            self.durum.emme_acik, self.durum.tahliye_acik = \
                HesaplamalarModulu.hesapla_valf_durumları(self.durum.stroke_acisi)
            
            self.valfler.update_valf_durum(self.durum.emme_acik, self.durum.tahliye_acik,
                                          self.parametreler.emme_valf_bas_cap,
                                          self.parametreler.tahliye_valf_bas_cap)
            
            # Akışı güncelle
            self.borular.update_akis(self.durum.emme_acik, self.durum.tahliye_acik,
                                    self.parametreler.akis_hizi_carpi,
                                    self.parametreler.sivi_rengi,
                                    self.parametreler.sivi_alpha)
            
            # Grafiği güncelle
            grafik_aci = np.radians(self.durum.stroke_acisi * 2)
            piston_konum = self.parametreler.strok_boy/2 * (1 - np.cos(grafik_aci))
            self.grafik_nokta.set_xdata([grafik_aci])
            self.grafik_nokta.set_ydata([piston_konum/self.parametreler.strok_boy])
            
            # Metinleri güncelle
            self.guncelle_durum()
            self.guncelle_performans()
            
            self.canvas.draw_idle()
            
        except Exception as e:
            print(f"Animasyon hatası: {e}")
    
    def guncelle_durum(self):
        """Durum metnini günceller"""
        # Su yüksekliği
        su_yuksekligi = 0
        if self.su_cizici.su_patch:
            su_yuksekligi = self.su_cizici.su_patch.get_height()
        
        # Depo ve boru bilgileri
        emme_depo_height = 0
        emme_boru_width = 0
        emme_boru_govde_width = 1
        
        if self.borular.emme_depo_su:
            emme_depo_height = self.borular.emme_depo_su.get_height()
        if self.borular.emme_boru_sivi:
            emme_boru_width = self.borular.emme_boru_sivi.get_width()
        if self.borular.emme_boru_govde:
            emme_boru_govde_width = self.borular.emme_boru_govde.get_width()
        
        tahliye_depo_height = 0
        tahliye_boru_width = 0
        tahliye_boru_govde_width = 1
        
        if self.borular.tahliye_depo_su:
            tahliye_depo_height = self.borular.tahliye_depo_su.get_height()
        if self.borular.tahliye_boru_sivi:
            tahliye_boru_width = self.borular.tahliye_boru_sivi.get_width()
        if self.borular.tahliye_boru_govde:
            tahliye_boru_govde_width = self.borular.tahliye_boru_govde.get_width()
        
        durum = MetnGuncelleme.olustur_durum_metni(
            self.durum.aktif, self.parametreler.devir_sayisi, self.durum.stroke_acisi,
            self.durum.emme_acik, self.durum.piston_y_konum, su_yuksekligi,
            emme_depo_height, emme_boru_govde_width, emme_boru_width,
            tahliye_depo_height, tahliye_boru_govde_width, tahliye_boru_width,
            self.parametreler.silindir_boy, self.parametreler.strok_boy,
            self.parametreler.silindir_cap
        )
        
        self.ui.update_text_widget('durum_text', durum)
    
    def guncelle_performans(self):
        """Performans metnini günceller"""
        perf_vars = HesaplamalarModulu.hesapla_performans(
            self.parametreler.silindir_cap, self.parametreler.strok_boy,
            self.parametreler.devir_sayisi,
            self.parametreler.emme_boru_cap, self.parametreler.tahliye_boru_cap
        )
        
        emme_boru_width = 0
        emme_boru_govde_width = 1
        if self.borular.emme_boru_sivi and self.borular.emme_boru_govde:
            emme_boru_width = self.borular.emme_boru_sivi.get_width()
            emme_boru_govde_width = self.borular.emme_boru_govde.get_width()
        
        tahliye_boru_width = 0
        tahliye_boru_govde_width = 1
        if self.borular.tahliye_boru_sivi and self.borular.tahliye_boru_govde:
            tahliye_boru_width = self.borular.tahliye_boru_sivi.get_width()
            tahliye_boru_govde_width = self.borular.tahliye_boru_govde.get_width()
        
        perf = MetnGuncelleme.olustur_perf_metni(
            perf_vars,
            self.parametreler.emme_yuva_cap, self.parametreler.emme_valf_bas_cap,
            self.parametreler.emme_boru_cap,
            self.parametreler.tahliye_yuva_cap, self.parametreler.tahliye_valf_bas_cap,
            self.parametreler.tahliye_boru_cap,
            self.durum.emme_acik, self.durum.tahliye_acik,
            self.parametreler.akis_hizi_carpi,
            emme_boru_width, emme_boru_govde_width,
            tahliye_boru_width, tahliye_boru_govde_width
        )
        
        self.ui.update_text_widget('perf_text', perf)
    
    def varsayilanlari_yukle(self):
        """Varsayılan değerleri yükler"""
        for key, value in DEFAULT_VALUES.items():
            if key in self.ui.vars:
                self.ui.vars[key].set(value)
        
        self.ui.vars['sivi_rengi'].set("#2980b9")
        self.ui.vars['sivi_alpha'].set(DEFAULT_FLUID_ALPHA)
        self.ui.vars['akis_hizi'].set(DEFAULT_FLUID_SPEED_MULTIPLIER)
        
        self.pompayi_ciz()

def main():
    """Ana giriş noktası"""
    root = tk.Tk()
    app = PistonluPompaUygulamasi(root)
    root.mainloop()

if __name__ == "__main__":
    main()
