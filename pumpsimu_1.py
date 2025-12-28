import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.animation import FuncAnimation
import matplotlib.patches as patches
import numpy as np
from matplotlib.patches import FancyArrowPatch, Arc, Polygon
import matplotlib.colors as mcolors
import random

class PistonluPompaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Pistonlu Pompa Tasarım ve Animasyon Uygulaması")
        self.root.geometry("1600x900")
        
        # Animasyon değişkenleri
        self.animasyon_aktif = False
        self.animation = None
        self.piston_y_konum = 0
        self.stroke_acisi = 0
        self.emme_acik = True
        self.tahliye_acik = False
        self.su_seviyesi = 0  # Silindirdeki su seviyesi
        self.akim_bolgeleri = []  # Akış bölgeleri
        self.akis_yonleri = []  # Akış yönleri
        self.sivi_bolgeleri = []  # Sıvı dolu bölgeler
        
        # Varsayılan değerler
        self.default_values = {
            'emme_yuva_cap': 25,      # Emme yuvası çapı (ince çap)
            'emme_valf_bas_cap': 35,  # Emme valfı baş çapı
            'emme_boru_cap': 25,      # Emme borusu iç çapı
            
            'tahliye_yuva_cap': 20,   # Tahliye yuvası çapı (ince çap)
            'tahliye_valf_bas_cap': 30, # Tahliye valfı baş çapı
            'tahliye_boru_cap': 20,   # Tahliye borusu iç çapı
            
            'silindir_cap': 80,       # Silindir çapı
            'silindir_boy': 200,      # Silindir boyu
            'strok_boy': 150,         # Strok boyu (mm)
            'devir_sayisi': 60,       # RPM
            'valf_aciklik': 30        # derece
        }
        
        self.setup_ui()
    
    def setup_ui(self):
        # Ana frame'ler
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Sol panel - Giriş parametreleri
        left_frame = ttk.LabelFrame(main_frame, text="Pompa Parametreleri", padding="15")
        left_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        
        # Orta panel - Çizim ve animasyon
        center_frame = ttk.LabelFrame(main_frame, text="Pompa Animasyonu", padding="10")
        center_frame.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), padx=10)
        
        # Sağ panel - Bilgiler ve kontroller
        right_frame = ttk.LabelFrame(main_frame, text="Kontrol Paneli ve Bilgiler", padding="15")
        right_frame.grid(row=0, column=2, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(10, 0))
        
        # Giriş parametreleri alanları
        self.create_input_fields(left_frame)
        
        # Çizim ve animasyon alanı
        self.setup_animation_area(center_frame)
        
        # Kontrol paneli ve bilgiler
        self.create_control_panel(right_frame)
        
        # Grid yapılandırması
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=3)
        main_frame.columnconfigure(2, weight=1)
        main_frame.rowconfigure(0, weight=1)
    
    def create_input_fields(self, parent):
        # Silindir parametreleri
        silindir_frame = ttk.LabelFrame(parent, text="Silindir Özellikleri", padding="10")
        silindir_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Label(silindir_frame, text="Silindir Çapı (mm):").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.silindir_cap_var = tk.DoubleVar(value=self.default_values['silindir_cap'])
        ttk.Entry(silindir_frame, textvariable=self.silindir_cap_var, width=15).grid(row=0, column=1, pady=5, padx=(5, 15))
        
        ttk.Label(silindir_frame, text="Silindir Boyu (mm):").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.silindir_boy_var = tk.DoubleVar(value=self.default_values['silindir_boy'])
        ttk.Entry(silindir_frame, textvariable=self.silindir_boy_var, width=15).grid(row=1, column=1, pady=5, padx=(5, 15))
        
        # Strok ve devir parametreleri
        strok_frame = ttk.LabelFrame(parent, text="Hareket Parametreleri", padding="10")
        strok_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Label(strok_frame, text="Strok Boyu (mm):").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.strok_boy_var = tk.DoubleVar(value=self.default_values['strok_boy'])
        strok_scale = ttk.Scale(strok_frame, from_=50, to=300, 
                               variable=self.strok_boy_var, 
                               orient=tk.HORIZONTAL, length=150)
        strok_scale.grid(row=0, column=1, pady=5, padx=(5, 15))
        ttk.Label(strok_frame, textvariable=self.strok_boy_var).grid(row=0, column=2, pady=5)
        
        ttk.Label(strok_frame, text="Devir Sayısı (RPM):").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.devir_sayisi_var = tk.DoubleVar(value=self.default_values['devir_sayisi'])
        devir_scale = ttk.Scale(strok_frame, from_=10, to=300, 
                               variable=self.devir_sayisi_var, 
                               orient=tk.HORIZONTAL, length=150)
        devir_scale.grid(row=1, column=1, pady=5, padx=(5, 15))
        ttk.Label(strok_frame, textvariable=self.devir_sayisi_var).grid(row=1, column=2, pady=5)
        
        # Emme Valf Parametreleri
        emme_valf_frame = ttk.LabelFrame(parent, text="Emme Valf Özellikleri", padding="10")
        emme_valf_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Label(emme_valf_frame, text="Emme Yuvası Çapı (mm):").grid(row=0, column=0, sticky=tk.W, pady=3)
        self.emme_yuva_cap_var = tk.DoubleVar(value=self.default_values['emme_yuva_cap'])
        ttk.Entry(emme_valf_frame, textvariable=self.emme_yuva_cap_var, width=15).grid(row=0, column=1, pady=3, padx=(5, 15))
        
        ttk.Label(emme_valf_frame, text="Emme Valfı Baş Çapı (mm):").grid(row=1, column=0, sticky=tk.W, pady=3)
        self.emme_valf_bas_cap_var = tk.DoubleVar(value=self.default_values['emme_valf_bas_cap'])
        ttk.Entry(emme_valf_frame, textvariable=self.emme_valf_bas_cap_var, width=15).grid(row=1, column=1, pady=3, padx=(5, 15))
        
        ttk.Label(emme_valf_frame, text="Emme Borusu İç Çapı (mm):").grid(row=2, column=0, sticky=tk.W, pady=3)
        self.emme_boru_cap_var = tk.DoubleVar(value=self.default_values['emme_boru_cap'])
        ttk.Entry(emme_valf_frame, textvariable=self.emme_boru_cap_var, width=15).grid(row=2, column=1, pady=3, padx=(5, 15))
        
        # Tahliye Valf Parametreleri
        tahliye_valf_frame = ttk.LabelFrame(parent, text="Tahliye Valf Özellikleri", padding="10")
        tahliye_valf_frame.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Label(tahliye_valf_frame, text="Tahliye Yuvası Çapı (mm):").grid(row=0, column=0, sticky=tk.W, pady=3)
        self.tahliye_yuva_cap_var = tk.DoubleVar(value=self.default_values['tahliye_yuva_cap'])
        ttk.Entry(tahliye_valf_frame, textvariable=self.tahliye_yuva_cap_var, width=15).grid(row=0, column=1, pady=3, padx=(5, 15))
        
        ttk.Label(tahliye_valf_frame, text="Tahliye Valfı Baş Çapı (mm):").grid(row=1, column=0, sticky=tk.W, pady=3)
        self.tahliye_valf_bas_cap_var = tk.DoubleVar(value=self.default_values['tahliye_valf_bas_cap'])
        ttk.Entry(tahliye_valf_frame, textvariable=self.tahliye_valf_bas_cap_var, width=15).grid(row=1, column=1, pady=3, padx=(5, 15))
        
        ttk.Label(tahliye_valf_frame, text="Tahliye Borusu İç Çapı (mm):").grid(row=2, column=0, sticky=tk.W, pady=3)
        self.tahliye_boru_cap_var = tk.DoubleVar(value=self.default_values['tahliye_boru_cap'])
        ttk.Entry(tahliye_valf_frame, textvariable=self.tahliye_boru_cap_var, width=15).grid(row=2, column=1, pady=3, padx=(5, 15))
        
        # Valf açıklık açısı
        valf_aciklik_frame = ttk.LabelFrame(parent, text="Valf Açıklık Açısı", padding="10")
        valf_aciklik_frame.grid(row=4, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Label(valf_aciklik_frame, text="Valf Açıklık Açısı (°):").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.valf_aciklik_var = tk.DoubleVar(value=self.default_values['valf_aciklik'])
        valf_aciklik_scale = ttk.Scale(valf_aciklik_frame, from_=10, to=60, 
                                       variable=self.valf_aciklik_var, 
                                       orient=tk.HORIZONTAL, length=150)
        valf_aciklik_scale.grid(row=0, column=1, pady=5, padx=(5, 15))
        ttk.Label(valf_aciklik_frame, textvariable=self.valf_aciklik_var).grid(row=0, column=2, pady=5)
        
        # Sıvı özellikleri
        su_frame = ttk.LabelFrame(parent, text="Sıvı Özellikleri", padding="10")
        su_frame.grid(row=5, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Label(su_frame, text="Sıvı Rengi:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.sivi_rengi_var = tk.StringVar(value="#2980b9")
        ttk.Entry(su_frame, textvariable=self.sivi_rengi_var, width=15).grid(row=0, column=1, pady=5, padx=(5, 15))
        
        ttk.Label(su_frame, text="Sıvı Şeffaflığı:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.sivi_alpha_var = tk.DoubleVar(value=0.7)
        alpha_scale = ttk.Scale(su_frame, from_=0.1, to=1.0, 
                               variable=self.sivi_alpha_var, 
                               orient=tk.HORIZONTAL, length=150)
        alpha_scale.grid(row=1, column=1, pady=5, padx=(5, 15))
        
        ttk.Label(su_frame, text="Akış Hızı Çarpanı:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.akis_hizi_var = tk.DoubleVar(value=1.0)
        akis_scale = ttk.Scale(su_frame, from_=0.5, to=3.0, 
                               variable=self.akis_hizi_var, 
                               orient=tk.HORIZONTAL, length=150)
        akis_scale.grid(row=2, column=1, pady=5, padx=(5, 15))
        
        # Butonlar
        button_frame = ttk.Frame(parent, padding="10")
        button_frame.grid(row=6, column=0, sticky=(tk.W, tk.E))
        
        ttk.Button(button_frame, text="Pompayı Çiz", 
                  command=self.pompayi_ciz, width=15).pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(button_frame, text="Varsayılanları Yükle", 
                  command=self.varsayilanlari_yukle, width=15).pack(side=tk.LEFT)
    
    def setup_animation_area(self, parent):
        # Matplotlib figürü oluştur
        self.fig, (self.ax_main, self.ax_graph) = plt.subplots(2, 1, figsize=(10, 10), 
                                                              gridspec_kw={'height_ratios': [3, 1]})
        self.fig.patch.set_facecolor('#f0f0f0')
        self.fig.subplots_adjust(hspace=0.3)
        
        # Canvas oluştur
        self.canvas = FigureCanvasTkAgg(self.fig, parent)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # İlk çizimi yap
        self.pompayi_ciz()
    
    def create_control_panel(self, parent):
        # Animasyon kontrolleri
        anim_frame = ttk.LabelFrame(parent, text="Animasyon Kontrolleri", padding="10")
        anim_frame.pack(fill=tk.X, pady=(0, 10))
        
        control_frame = ttk.Frame(anim_frame)
        control_frame.pack(fill=tk.X)
        
        ttk.Button(control_frame, text="▶ Başlat", 
                  command=self.animasyon_baslat, width=12).pack(side=tk.LEFT, padx=(0, 5))
        
        ttk.Button(control_frame, text="⏸ Durdur", 
                  command=self.animasyon_durdur, width=12).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(control_frame, text="⏹ Sıfırla", 
                  command=self.animasyon_sifirla, width=12).pack(side=tk.LEFT, padx=(5, 0))
        
        # Hız kontrolü
        hiz_frame = ttk.Frame(anim_frame)
        hiz_frame.pack(fill=tk.X, pady=(10, 0))
        
        ttk.Label(hiz_frame, text="Animasyon Hızı:").pack(side=tk.LEFT)
        self.anim_hizi_var = tk.DoubleVar(value=1.0)
        hiz_scale = ttk.Scale(hiz_frame, from_=0.1, to=5.0, 
                             variable=self.anim_hizi_var,
                             orient=tk.HORIZONTAL, length=150)
        hiz_scale.pack(side=tk.LEFT, padx=5)
        
        # Pompa durum göstergesi
        durum_frame = ttk.LabelFrame(parent, text="Pompa Durumu", padding="10")
        durum_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.durum_text = tk.Text(durum_frame, height=6, width=30, wrap=tk.WORD)
        self.durum_text.pack(fill=tk.BOTH, expand=True)
        
        # Performans göstergeleri
        perf_frame = ttk.LabelFrame(parent, text="Performans Hesaplamaları", padding="10")
        perf_frame.pack(fill=tk.BOTH, expand=True)
        
        self.perf_text = tk.Text(perf_frame, height=12, width=30, wrap=tk.WORD)
        self.perf_text.pack(fill=tk.BOTH, expand=True)
        
        # Durum metinlerini güncelle
        self.update_durum_text()
        self.update_perf_text()
    
    def varsayilanlari_yukle(self):
        self.emme_yuva_cap_var.set(self.default_values['emme_yuva_cap'])
        self.emme_valf_bas_cap_var.set(self.default_values['emme_valf_bas_cap'])
        self.emme_boru_cap_var.set(self.default_values['emme_boru_cap'])
        
        self.tahliye_yuva_cap_var.set(self.default_values['tahliye_yuva_cap'])
        self.tahliye_valf_bas_cap_var.set(self.default_values['tahliye_valf_bas_cap'])
        self.tahliye_boru_cap_var.set(self.default_values['tahliye_boru_cap'])
        
        self.silindir_cap_var.set(self.default_values['silindir_cap'])
        self.silindir_boy_var.set(self.default_values['silindir_boy'])
        self.strok_boy_var.set(self.default_values['strok_boy'])
        self.devir_sayisi_var.set(self.default_values['devir_sayisi'])
        self.valf_aciklik_var.set(self.default_values['valf_aciklik'])
        
        self.sivi_rengi_var.set("#2980b9")
        self.sivi_alpha_var.set(0.7)
        self.akis_hizi_var.set(1.0)
        
        self.pompayi_ciz()
    
    def pompayi_ciz(self):
        try:
            # Animasyonu durdur
            self.animasyon_durdur()
            
            # Değerleri al
            emme_yuva_cap = self.emme_yuva_cap_var.get()
            emme_valf_bas_cap = self.emme_valf_bas_cap_var.get()
            emme_boru_cap = self.emme_boru_cap_var.get()
            
            tahliye_yuva_cap = self.tahliye_yuva_cap_var.get()
            tahliye_valf_bas_cap = self.tahliye_valf_bas_cap_var.get()
            tahliye_boru_cap = self.tahliye_boru_cap_var.get()
            
            silindir_cap = self.silindir_cap_var.get()
            silindir_boy = self.silindir_boy_var.get()
            strok_boy = self.strok_boy_var.get()
            devir_sayisi = self.devir_sayisi_var.get()
            valf_aciklik = np.radians(self.valf_aciklik_var.get())
            
            # Değer kontrolü
            valfler = [emme_yuva_cap, emme_valf_bas_cap, emme_boru_cap,
                      tahliye_yuva_cap, tahliye_valf_bas_cap, tahliye_boru_cap,
                      silindir_cap, silindir_boy, strok_boy, devir_sayisi]
            
            if any(v <= 0 for v in valfler):
                messagebox.showerror("Hata", "Tüm değerler pozitif olmalıdır!")
                return
            
            # Valf baş çap kontrolü
            if emme_valf_bas_cap < emme_yuva_cap:
                messagebox.showwarning("Uyarı", "Emme valfı baş çapı yuvadan küçük olamaz!")
                emme_valf_bas_cap = emme_yuva_cap * 1.2
                self.emme_valf_bas_cap_var.set(emme_valf_bas_cap)
            
            if tahliye_valf_bas_cap < tahliye_yuva_cap:
                messagebox.showwarning("Uyarı", "Tahliye valfı baş çapı yuvadan küçük olamaz!")
                tahliye_valf_bas_cap = tahliye_yuva_cap * 1.2
                self.tahliye_valf_bas_cap_var.set(tahliye_valf_bas_cap)
            
            if strok_boy > silindir_boy * 0.8:
                messagebox.showwarning("Uyarı", "Strok boyu silindir boyunun %80'inden fazla olamaz!")
                strok_boy = silindir_boy * 0.8
                self.strok_boy_var.set(strok_boy)
            
            # Çizimleri temizle
            self.ax_main.clear()
            self.ax_graph.clear()
            
            # Akış bölgelerini temizle
            self.akim_bolgeleri = []
            self.akis_yonleri = []
            self.sivi_bolgeleri = []
            
            # Silindir merkezi
            center_x = 0
            center_y = 0
            
            # Silindir çizimi
            self.ciz_silindir(center_x, center_y, silindir_cap, silindir_boy)
            
            # Su çizimi (başlangıçta pistonun altında)
            self.su_seviyesi = center_y + (silindir_boy - strok_boy)/2
            self.ciz_su(center_x, center_y, silindir_cap, silindir_boy, strok_boy)
            
            # Piston çizimi (orta konumda başlat)
            self.piston_y_konum = center_y + (silindir_boy - strok_boy)/2
            self.ciz_piston(center_x, self.piston_y_konum, silindir_cap, strok_boy)
            
            # Krank mekanizması çiz
            self.ciz_krank_mekanizmasi(center_x, center_y, silindir_boy, strok_boy)
            
            # Emme ve tahliye yuvalarını silindirin ALT ucuna yerleştir
            # Emme yuvası (sol taraf) - Silindirin ALTINDA
            self.emme_yuva_x = center_x - silindir_cap/4
            self.emme_yuva_y = center_y - silindir_cap * 0.2
            
            # Tahliye yuvası (sağ taraf) - Silindirin ALTINDA
            self.tahliye_yuva_x = center_x + silindir_cap/4
            self.tahliye_yuva_y = center_y - silindir_cap * 0.2
            
            # Valf çizimleri (eksenine paralel)
            self.ciz_paralel_valfler(center_x, center_y, silindir_cap, silindir_boy,
                                   emme_yuva_cap, emme_valf_bas_cap,
                                   tahliye_yuva_cap, tahliye_valf_bas_cap,
                                   valf_aciklik)
            
            # Boru sistemleri
            self.ciz_boru_sistemi(center_x, center_y, silindir_cap, silindir_boy,
                                 emme_boru_cap, tahliye_boru_cap)
            
            # Ölçü çizgileri
            self.ciz_olculer(center_x, center_y, silindir_cap, silindir_boy,
                           emme_yuva_cap, tahliye_yuva_cap, strok_boy)
            
            # Grafik çiz
            self.ciz_grafik(devir_sayisi, strok_boy, silindir_cap)
            
            # Eksenleri ve görünümü ayarla
            self.ax_main.set_aspect('equal', 'box')
            margin = silindir_cap * 2.5
            self.ax_main.set_xlim(center_x - margin, center_x + margin)
            self.ax_main.set_ylim(center_y - silindir_boy * 0.5, center_y + silindir_boy * 1.4)
            self.ax_main.axis('off')
            
            # Başlık
            title_text = (
                f"ANİMASYONLU PİSTONLU POMPA\n"
                f"Devir: {devir_sayisi} RPM | Strok: {strok_boy}mm"
            )
            self.ax_main.set_title(title_text, fontsize=14, fontweight='bold', pad=20)
            
            # Durum ve performans metinlerini güncelle
            self.update_durum_text()
            self.update_perf_text()
            
            # Canvas'ı güncelle
            self.canvas.draw()
            
        except Exception as e:
            messagebox.showerror("Hata", f"Çizim sırasında hata oluştu:\n{str(e)}")
    
    def ciz_silindir(self, cx, cy, cap, boy):
        """Silindiri çizer"""
        # Silindir gövdesi
        silindir = patches.Rectangle(
            (cx - cap/2, cy),
            cap,
            boy,
            linewidth=3,
            edgecolor='#2c3e50',
            facecolor='#ecf0f1',
            alpha=0.8,
            zorder=1
        )
        self.ax_main.add_patch(silindir)
        
        # Silindir başlıkları
        alt_kapak = patches.Rectangle(
            (cx - cap/2 - cap*0.1, cy - cap*0.1),
            cap * 1.2,
            cap * 0.2,
            linewidth=2,
            edgecolor='#34495e',
            facecolor='#bdc3c7',
            zorder=2
        )
        self.ax_main.add_patch(alt_kapak)
        
        ust_kapak = patches.Rectangle(
            (cx - cap/2 - cap*0.1, cy + boy - cap*0.1),
            cap * 1.2,
            cap * 0.2,
            linewidth=2,
            edgecolor='#34495e',
            facecolor='#bdc3c7',
            zorder=2
        )
        self.ax_main.add_patch(ust_kapak)
        
        # Silindir etiketi
        self.ax_main.text(cx, cy + boy/2, 'SİLİNDİR',
                         ha='center', va='center', fontsize=11, fontweight='bold',
                         color='#2c3e50', rotation=90, zorder=5)
    
    def ciz_su(self, cx, cy, silindir_cap, silindir_boy, strok_boy):
        """Silindir içindeki suyu çizer"""
        # Su seviyesini hesapla (piston altında)
        su_yuksekligi = strok_boy * 0.5  # Başlangıçta strokun yarısı kadar su
        
        # Su rengi
        su_rengi = self.sivi_rengi_var.get()
        su_alpha = self.sivi_alpha_var.get()
        
        # Su gövdesi
        self.su_patch = patches.Rectangle(
            (cx - silindir_cap/2 * 0.98, cy),
            silindir_cap * 0.96,
            su_yuksekligi,
            linewidth=0,
            edgecolor=su_rengi,
            facecolor=su_rengi,
            alpha=su_alpha,
            zorder=1.5
        )
        self.ax_main.add_patch(self.su_patch)
        
        # Su yüzeyi
        self.su_yuzeyi = self.ax_main.plot(
            [cx - silindir_cap/2 * 0.98, cx + silindir_cap/2 * 0.98],
            [cy + su_yuksekligi, cy + su_yuksekligi],
            color='#3498db', linewidth=2, zorder=2
        )[0]
    
    def ciz_piston(self, cx, y_pos, silindir_cap, strok_boy):
        """Pistonu çizer"""
        # Piston yüksekliği
        piston_yukseklik = silindir_cap * 0.3
        
        # Piston gövdesi
        self.piston_patch = patches.Rectangle(
            (cx - silindir_cap/2 * 0.95, y_pos),
            silindir_cap * 0.95,
            piston_yukseklik,
            linewidth=2,
            edgecolor='#c0392b',
            facecolor='#e74c3c',
            alpha=0.9,
            zorder=3
        )
        self.ax_main.add_patch(self.piston_patch)
        
        # Piston segmanları
        self.segman_patches = []
        for i in range(3):
            segman_y = y_pos + piston_yukseklik * (0.2 + i * 0.3)
            segman = patches.Rectangle(
                (cx - silindir_cap/2 * 0.98, segman_y),
                silindir_cap * 0.96,
                piston_yukseklik * 0.1,
                linewidth=1,
                edgecolor='#7f8c8d',
                facecolor='#95a5a6',
                zorder=4
            )
            self.ax_main.add_patch(segman)
            self.segman_patches.append(segman)
        
        # Piston etiketi
        self.piston_label = self.ax_main.text(cx, y_pos + piston_yukseklik/2, 'PİSTON',
                                             ha='center', va='center', fontsize=10, fontweight='bold',
                                             color='white', zorder=5)
        
        # Piston çubuğu
        cubuk_boy = silindir_cap * 0.5
        self.piston_cubugu = patches.Rectangle(
            (cx - silindir_cap * 0.05, y_pos + piston_yukseklik),
            silindir_cap * 0.1,
            cubuk_boy,
            linewidth=2,
            edgecolor='#7f8c8d',
            facecolor='#95a5a6',
            zorder=2
        )
        self.ax_main.add_patch(self.piston_cubugu)
    
    def ciz_krank_mekanizmasi(self, cx, cy, silindir_boy, strok_boy):
        """Krank mekanizmasını çizer"""
        # Silindir çapını al
        silindir_cap = self.silindir_cap_var.get()
        
        # Krank mili yüksekliği
        krank_y = cy + silindir_boy + strok_boy * 0.3
        
        # Krank mili
        krank_cap = strok_boy * 0.1
        self.krank_mili = patches.Circle(
            (cx, krank_y),
            krank_cap,
            linewidth=2,
            edgecolor='#2c3e50',
            facecolor='#7f8c8d',
            zorder=2
        )
        self.ax_main.add_patch(self.krank_mili)
        
        # Krank kolu (bağlantı çubuğu)
        kol_uzunluk = strok_boy * 1.2
        self.krank_kolu, = self.ax_main.plot([cx, cx], 
                                            [self.piston_y_konum + silindir_cap * 0.3 + silindir_cap * 0.5, krank_y],
                                            'k-', linewidth=3, zorder=2)
        
        # Krank mili etiketi
        self.ax_main.text(cx, krank_y + krank_cap * 1.5, 'KRANK MİLİ',
                         ha='center', va='bottom', fontsize=9, fontweight='bold',
                         color='#2c3e50')
        
        # Krank açısı gösterimi
        self.stroke_acisi = 0  # Derece olarak
        krank_radius = strok_boy / 2
        
        # Krank çapı
        krank_cizgisi = Arc((cx, krank_y), krank_radius*2, krank_radius*2,
                           angle=0, theta1=0, theta2=360,
                           linewidth=1, color='gray', linestyle='--', zorder=1)
        self.ax_main.add_patch(krank_cizgisi)
        
        # Krank açısı ok işareti
        angle_rad = np.radians(self.stroke_acisi)
        angle_x = cx + krank_radius * np.cos(angle_rad)
        angle_y = krank_y + krank_radius * np.sin(angle_rad)
        
        self.krank_acisi_cizgisi, = self.ax_main.plot([cx, angle_x], [krank_y, angle_y],
                                                     'r-', linewidth=2, zorder=3)
        
        # Açı değeri
        self.krank_acisi_text = self.ax_main.text(cx + krank_radius * 1.3, krank_y,
                                                 f'{self.stroke_acisi:.0f}°',
                                                 ha='center', va='center', fontsize=10,
                                                 fontweight='bold', color='red')
    
    def ciz_paralel_valfler(self, cx, cy, silindir_cap, silindir_boy,
                           emme_yuva_cap, emme_valf_bas_cap,
                           tahliye_yuva_cap, tahliye_valf_bas_cap,
                           aciklik):
        """Eksenine paralel açılıp kapanan valfleri çizer"""
        # Silindir altındaki yuva pozisyonları
        yuva_uzaklik = silindir_cap * 0.3
        
        # Emme yuvası ve valfı (sol taraf)
        self.emme_yuva_x = cx - silindir_cap/4
        self.emme_yuva_y = cy - yuva_uzaklik
        self.emme_yuva_cap = emme_yuva_cap
        self.emme_valf_bas_cap = emme_valf_bas_cap
        
        # Emme yuvasını çiz (silindire bağlı)
        emme_yuva = patches.Circle(
            (self.emme_yuva_x, self.emme_yuva_y),
            emme_yuva_cap/2,
            linewidth=2,
            edgecolor='#27ae60',
            facecolor=mcolors.to_rgba('#27ae60', alpha=0.3),
            zorder=4
        )
        self.ax_main.add_patch(emme_yuva)
        
        # Emme valf başını çiz (kapalı pozisyonda başlangıç)
        self.emme_valf_bas = patches.Circle(
            (self.emme_yuva_x, self.emme_yuva_y - emme_valf_bas_cap/2),
            emme_valf_bas_cap/2,
            linewidth=2,
            edgecolor=mcolors.to_rgba('#27ae60', alpha=0.8),
            facecolor=mcolors.to_rgba('#27ae60', alpha=0.5),
            zorder=5
        )
        self.ax_main.add_patch(self.emme_valf_bas)
        
        # Emme valf etiketi
        self.ax_main.text(self.emme_yuva_x, self.emme_yuva_y - emme_valf_bas_cap,
                         f'EMME\nØ{emme_yuva_cap:.0f}mm',
                         ha='center', va='top', fontsize=8, fontweight='bold',
                         color='#27ae60', zorder=6)
        
        # Tahliye yuvası ve valfı (sağ taraf)
        self.tahliye_yuva_x = cx + silindir_cap/4
        self.tahliye_yuva_y = cy - yuva_uzaklik
        self.tahliye_yuva_cap = tahliye_yuva_cap
        self.tahliye_valf_bas_cap = tahliye_valf_bas_cap
        
        # Tahliye yuvasını çiz
        tahliye_yuva = patches.Circle(
            (self.tahliye_yuva_x, self.tahliye_yuva_y),
            tahliye_yuva_cap/2,
            linewidth=2,
            edgecolor='#e67e22',
            facecolor=mcolors.to_rgba('#e67e22', alpha=0.3),
            zorder=4
        )
        self.ax_main.add_patch(tahliye_yuva)
        
        # Tahliye valf başını çiz (kapalı pozisyonda başlangıç)
        self.tahliye_valf_bas = patches.Circle(
            (self.tahliye_yuva_x, self.tahliye_yuva_y + tahliye_valf_bas_cap/2),
            tahliye_valf_bas_cap/2,
            linewidth=2,
            edgecolor=mcolors.to_rgba('#e67e22', alpha=0.8),
            facecolor=mcolors.to_rgba('#e67e22', alpha=0.5),
            zorder=5
        )
        self.ax_main.add_patch(self.tahliye_valf_bas)
        
        # Tahliye valf etiketi
        self.ax_main.text(self.tahliye_yuva_x, self.tahliye_yuva_y + tahliye_valf_bas_cap,
                         f'TAHLİYE\nØ{tahliye_yuva_cap:.0f}mm',
                         ha='center', va='bottom', fontsize=8, fontweight='bold',
                         color='#e67e22', zorder=6)
        
        # Silindirden yuvalara bağlantı kanalları
        baglanti_kalinlik = min(emme_yuva_cap, tahliye_yuva_cap) / 3
        
        # Emme bağlantısı
        emme_baglanti = patches.FancyBboxPatch(
            (self.emme_yuva_x - baglanti_kalinlik/2, cy),
            baglanti_kalinlik,
            self.emme_yuva_y - cy,
            linewidth=1,
            edgecolor='#27ae60',
            facecolor=mcolors.to_rgba('#27ae60', alpha=0.2),
            boxstyle="round,pad=0.02",
            zorder=3
        )
        self.ax_main.add_patch(emme_baglanti)
        
        # Tahliye bağlantısı
        tahliye_baglanti = patches.FancyBboxPatch(
            (self.tahliye_yuva_x - baglanti_kalinlik/2, cy),
            baglanti_kalinlik,
            self.tahliye_yuva_y - cy,
            linewidth=1,
            edgecolor='#e67e22',
            facecolor=mcolors.to_rgba('#e67e22', alpha=0.2),
            boxstyle="round,pad=0.02",
            zorder=3
        )
        self.ax_main.add_patch(tahliye_baglanti)
    
    def ciz_boru_sistemi(self, cx, cy, silindir_cap, silindir_boy,
                        emme_boru_cap, tahliye_boru_cap):
        """Boru sistemini çizer - içinden sıvı akışı görünecek"""
        # Boru rengi
        boru_rengi = '#1a5276'
        boru_alpha = 0.3
        sivi_rengi = self.sivi_rengi_var.get()
        sivi_alpha = self.sivi_alpha_var.get()
        
        # Emme boru sistemi
        emme_boru_genislik = emme_boru_cap
        
        # Ana emme borusu (emme deposundan valfe)
        emme_boru_x = self.emme_yuva_x - emme_boru_genislik * 2
        emme_boru_y = self.emme_yuva_y
        
        # Emme borusu gövdesi
        self.emme_boru_govde = patches.Rectangle(
            (emme_boru_x - silindir_cap * 1.5, emme_boru_y - emme_boru_genislik/2),
            silindir_cap * 1.5,
            emme_boru_genislik,
            linewidth=2,
            edgecolor=boru_rengi,
            facecolor=mcolors.to_rgba(boru_rengi, alpha=boru_alpha),
            zorder=1
        )
        self.ax_main.add_patch(self.emme_boru_govde)
        
        # Emme borusu içindeki sıvı (başlangıçta dolu)
        self.emme_boru_sivi = patches.Rectangle(
            (emme_boru_x - silindir_cap * 1.5, emme_boru_y - emme_boru_genislik/2),
            silindir_cap * 1.5,
            emme_boru_genislik,
            linewidth=0,
            edgecolor=sivi_rengi,
            facecolor=mcolors.to_rgba(sivi_rengi, alpha=sivi_alpha),
            zorder=1.5
        )
        self.ax_main.add_patch(self.emme_boru_sivi)
        
        # Emme deposu
        self.emme_depo = patches.Rectangle(
            (emme_boru_x - silindir_cap * 2.5, cy - silindir_boy * 0.3),
            silindir_cap,
            silindir_boy * 0.6,
            linewidth=2,
            edgecolor=boru_rengi,
            facecolor=mcolors.to_rgba(boru_rengi, alpha=0.2),
            zorder=1
        )
        self.ax_main.add_patch(self.emme_depo)
        
        # Emme deposundaki su
        self.emme_depo_su = patches.Rectangle(
            (emme_boru_x - silindir_cap * 2.5, cy - silindir_boy * 0.3),
            silindir_cap,
            silindir_boy * 0.4,
            linewidth=0,
            edgecolor=sivi_rengi,
            facecolor=mcolors.to_rgba(sivi_rengi, alpha=sivi_alpha),
            zorder=1.5
        )
        self.ax_main.add_patch(self.emme_depo_su)
        
        # Emme deposu etiketi
        self.ax_main.text(emme_boru_x - silindir_cap * 2, cy - silindir_boy * 0.4,
                         'EMME\nDEPOSU', ha='center', va='top',
                         fontsize=8, fontweight='bold', color=boru_rengi)
        
        # Emme deposundan boruya bağlantı
        self.emme_baglanti = patches.Rectangle(
            (emme_boru_x - silindir_cap * 2.5 + silindir_cap/2 - emme_boru_genislik/2, 
             cy - silindir_boy * 0.3 + silindir_boy * 0.6),
            emme_boru_genislik,
            emme_boru_y - (cy - silindir_boy * 0.3 + silindir_boy * 0.6),
            linewidth=2,
            edgecolor=boru_rengi,
            facecolor=mcolors.to_rgba(boru_rengi, alpha=boru_alpha),
            zorder=1
        )
        self.ax_main.add_patch(self.emme_baglanti)
        
        # Emme bağlantısındaki sıvı
        self.emme_baglanti_sivi = patches.Rectangle(
            (emme_boru_x - silindir_cap * 2.5 + silindir_cap/2 - emme_boru_genislik/2, 
             cy - silindir_boy * 0.3 + silindir_boy * 0.6),
            emme_boru_genislik,
            emme_boru_y - (cy - silindir_boy * 0.3 + silindir_boy * 0.6),
            linewidth=0,
            edgecolor=sivi_rengi,
            facecolor=mcolors.to_rgba(sivi_rengi, alpha=sivi_alpha),
            zorder=1.5
        )
        self.ax_main.add_patch(self.emme_baglanti_sivi)
        
        # Tahliye boru sistemi
        tahliye_boru_genislik = tahliye_boru_cap
        
        # Ana tahliye borusu (valften tahliye deposuna)
        tahliye_boru_x = self.tahliye_yuva_x + tahliye_boru_genislik * 2
        
        # Tahliye borusu gövdesi
        self.tahliye_boru_govde = patches.Rectangle(
            (self.tahliye_yuva_x, self.tahliye_yuva_y - tahliye_boru_genislik/2),
            silindir_cap * 1.5,
            tahliye_boru_genislik,
            linewidth=2,
            edgecolor=boru_rengi,
            facecolor=mcolors.to_rgba(boru_rengi, alpha=boru_alpha),
            zorder=1
        )
        self.ax_main.add_patch(self.tahliye_boru_govde)
        
        # Tahliye borusu içindeki sıvı (başlangıçta boş)
        self.tahliye_boru_sivi = patches.Rectangle(
            (self.tahliye_yuva_x, self.tahliye_yuva_y - tahliye_boru_genislik/2),
            0,  # Başlangıçta boş
            tahliye_boru_genislik,
            linewidth=0,
            edgecolor=sivi_rengi,
            facecolor=mcolors.to_rgba(sivi_rengi, alpha=sivi_alpha),
            zorder=1.5
        )
        self.ax_main.add_patch(self.tahliye_boru_sivi)
        
        # Tahliye deposu
        self.tahliye_depo = patches.Rectangle(
            (tahliye_boru_x + silindir_cap * 1.5, cy - silindir_boy * 0.3),
            silindir_cap,
            silindir_boy * 0.6,
            linewidth=2,
            edgecolor=boru_rengi,
            facecolor=mcolors.to_rgba(boru_rengi, alpha=0.2),
            zorder=1
        )
        self.ax_main.add_patch(self.tahliye_depo)
        
        # Tahliye deposundaki su (başlangıçta boş)
        self.tahliye_depo_su = patches.Rectangle(
            (tahliye_boru_x + silindir_cap * 1.5, cy - silindir_boy * 0.3),
            silindir_cap,
            0,
            linewidth=0,
            edgecolor=sivi_rengi,
            facecolor=mcolors.to_rgba(sivi_rengi, alpha=sivi_alpha),
            zorder=1.5
        )
        self.ax_main.add_patch(self.tahliye_depo_su)
        
        # Tahliye deposu etiketi
        self.ax_main.text(tahliye_boru_x + silindir_cap * 2, cy - silindir_boy * 0.4,
                         'TAHLİYE\nDEPOSU', ha='center', va='top',
                         fontsize=8, fontweight='bold', color=boru_rengi)
        
        # Borudan tahliye deposuna bağlantı
        self.tahliye_baglanti = patches.Rectangle(
            (tahliye_boru_x + silindir_cap * 1.5 - tahliye_boru_genislik/2, 
             self.tahliye_yuva_y - tahliye_boru_genislik/2),
            tahliye_boru_genislik,
            (cy - silindir_boy * 0.3) - (self.tahliye_yuva_y - tahliye_boru_genislik/2),
            linewidth=2,
            edgecolor=boru_rengi,
            facecolor=mcolors.to_rgba(boru_rengi, alpha=boru_alpha),
            zorder=1
        )
        self.ax_main.add_patch(self.tahliye_baglanti)
        
        # Tahliye bağlantısındaki sıvı (başlangıçta boş)
        self.tahliye_baglanti_sivi = patches.Rectangle(
            (tahliye_boru_x + silindir_cap * 1.5 - tahliye_boru_genislik/2, 
             self.tahliye_yuva_y - tahliye_boru_genislik/2),
            tahliye_boru_genislik,
            0,
            linewidth=0,
            edgecolor=sivi_rengi,
            facecolor=mcolors.to_rgba(sivi_rengi, alpha=sivi_alpha),
            zorder=1.5
        )
        self.ax_main.add_patch(self.tahliye_baglanti_sivi)
        
        # Boru yön okları
        self.emme_ok = patches.FancyArrowPatch(
            (emme_boru_x - silindir_cap * 1.5, emme_boru_y),
            (self.emme_yuva_x, emme_boru_y),
            arrowstyle='->', mutation_scale=20,
            color='#27ae60', linewidth=2,
            zorder=5
        )
        self.ax_main.add_patch(self.emme_ok)
        
        self.tahliye_ok = patches.FancyArrowPatch(
            (self.tahliye_yuva_x, self.tahliye_yuva_y),
            (tahliye_boru_x + silindir_cap * 1.5, self.tahliye_yuva_y),
            arrowstyle='->', mutation_scale=20,
            color='#e67e22', linewidth=2,
            zorder=5
        )
        self.ax_main.add_patch(self.tahliye_ok)
        
        # Sıvı bölgelerini kaydet
        self.sivi_bolgeleri = [
            self.emme_boru_sivi, self.emme_baglanti_sivi, self.emme_depo_su,
            self.tahliye_boru_sivi, self.tahliye_baglanti_sivi, self.tahliye_depo_su
        ]
        
        # Akış yönleri
        self.akis_yonleri = [
            ('emme', self.emme_ok),  # Emme yönü
            ('tahliye', self.tahliye_ok)  # Tahliye yönü
        ]
    
    def ciz_olculer(self, cx, cy, silindir_cap, silindir_boy,
                   emme_yuva_cap, tahliye_yuva_cap, strok_boy):
        """Ölçü çizgilerini çizer"""
        olcu_stili = {'arrowstyle': '<->', 'color': 'black', 
                     'linewidth': 1, 'mutation_scale': 10}
        
        # Silindir çapı ölçüsü
        self.ax_main.annotate('', 
                            xy=(cx - silindir_cap/2, cy - silindir_cap),
                            xytext=(cx + silindir_cap/2, cy - silindir_cap),
                            arrowprops=olcu_stili)
        self.ax_main.text(cx, cy - silindir_cap * 1.1,
                         f'Ø{silindir_cap} mm', ha='center', va='top',
                         fontsize=10, fontweight='bold',
                         bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.7))
        
        # Strok boyu ölçüsü
        strok_ust = cy + (silindir_boy - strok_boy)/2 + strok_boy
        strok_alt = cy + (silindir_boy - strok_boy)/2
        
        self.ax_main.annotate('',
                            xy=(cx + silindir_cap/2 * 1.5, strok_alt),
                            xytext=(cx + silindir_cap/2 * 1.5, strok_ust),
                            arrowprops=olcu_stili)
        self.ax_main.text(cx + silindir_cap/2 * 1.7, cy + (silindir_boy - strok_boy)/2 + strok_boy/2,
                         f'Strok: {strok_boy} mm', ha='left', va='center',
                         fontsize=10, fontweight='bold', rotation=90,
                         bbox=dict(boxstyle='round,pad=0.3', facecolor='lightblue', alpha=0.7))
    
    def ciz_grafik(self, devir_sayisi, strok_boy, silindir_cap):
        """Performans grafiğini çizer"""
        # Zaman ekseni (2 devir)
        t = np.linspace(0, 2 * 2*np.pi, 200)
        
        # Piston konumu (sinüs dalgası)
        piston_konum = strok_boy/2 * (1 - np.cos(t))
        
        # Hacimsel debi (piston hızının türevi)
        piston_hizi = np.gradient(piston_konum, t) * (devir_sayisi / 60) * (2*np.pi)
        debi = piston_hizi * np.pi * (silindir_cap/2)**2 / 1000  # L/s
        
        # Valf durumları
        emme_valf = (np.sin(t) > 0).astype(float) * 0.8 + 0.2
        tahliye_valf = (np.sin(t) < 0).astype(float) * 0.8 + 0.2
        
        self.ax_graph.clear()
        
        # Piston konumu grafiği
        self.ax_graph.plot(t, piston_konum/strok_boy, 'b-', linewidth=2, label='Piston Konumu')
        
        # Debi grafiği
        self.ax_graph.plot(t, debi/np.max(debi), 'r-', linewidth=2, label='Debi (Normalize)')
        
        # Valf durumları
        self.ax_graph.fill_between(t, 0, emme_valf, alpha=0.3, color='green', label='Emme Valfı Açık')
        self.ax_graph.fill_between(t, 0, tahliye_valf, alpha=0.3, color='orange', label='Tahliye Valfı Açık')
        
        self.ax_graph.set_xlabel('Krank Açısı (rad)')
        self.ax_graph.set_ylabel('Normalize Değerler')
        self.ax_graph.set_title('Pompa Performans Grafiği')
        self.ax_graph.legend(loc='upper right')
        self.ax_graph.grid(True, alpha=0.3)
        
        # X ekseni açıklamaları
        self.ax_graph.set_xticks([0, np.pi/2, np.pi, 3*np.pi/2, 2*np.pi, 5*np.pi/2, 3*np.pi, 7*np.pi/2, 4*np.pi])
        self.ax_graph.set_xticklabels(['0°', '90°', '180°', '270°', '360°', '450°', '540°', '630°', '720°'])
        
        # Mevcut konumu göster
        self.grafik_nokta, = self.ax_graph.plot([0], [0], 'ko', markersize=10, zorder=5)
    
    def animasyon_baslat(self):
        """Animasyonu başlatır"""
        if self.animasyon_aktif:
            return
        
        self.animasyon_aktif = True
        
        # Animasyon hızını ayarla
        interval = 1000 / (self.devir_sayisi_var.get() * self.anim_hizi_var.get())
        
        # Yeni animasyon oluştur
        self.animation = FuncAnimation(
            self.fig, self.animasyon_cercevesi,
            frames=360, interval=interval, blit=False
        )
        
        self.canvas.draw()
        self.update_durum_text()
    
    def animasyon_durdur(self):
        """Animasyonu durdurur"""
        self.animasyon_aktif = False
        if self.animation:
            self.animation.event_source.stop()
        self.update_durum_text()
    
    def animasyon_sifirla(self):
        """Animasyonu sıfırlar"""
        self.animasyon_durdur()
        self.stroke_acisi = 0
        self.piston_y_konum = 0
        self.su_seviyesi = 0
        self.pompayi_ciz()
        self.update_durum_text()
    
    def animasyon_cercevesi(self, frame):
        """Animasyon için her bir kareyi günceller"""
        if not self.animasyon_aktif:
            return
        
        try:
            # Güncel değerleri al
            strok_boy = self.strok_boy_var.get()
            silindir_boy = self.silindir_boy_var.get()
            valf_aciklik = np.radians(self.valf_aciklik_var.get())
            devir_sayisi = self.devir_sayisi_var.get()
            silindir_cap = self.silindir_cap_var.get()
            su_rengi = self.sivi_rengi_var.get()
            su_alpha = self.sivi_alpha_var.get()
            akis_hizi = self.akis_hizi_var.get()
            
            # Krank açısını güncelle
            self.stroke_acisi = frame % 360
            
            # Piston konumunu hesapla (sinüs hareketi)
            angle_rad = np.radians(self.stroke_acisi)
            piston_offset = strok_boy/2 * (1 - np.cos(angle_rad))
            
            # Silindir merkezi
            cy = 0
            self.piston_y_konum = cy + (silindir_boy - strok_boy)/2 + piston_offset
            
            # Pistonu güncelle
            if hasattr(self, 'piston_patch'):
                piston_yukseklik = silindir_cap * 0.3
                self.piston_patch.set_y(self.piston_y_konum)
                
                # Segmanları güncelle
                for i, segman in enumerate(self.segman_patches):
                    segman.set_y(self.piston_y_konum + piston_yukseklik * (0.2 + i * 0.3))
                
                # Piston etiketini güncelle
                self.piston_label.set_position((0, self.piston_y_konum + piston_yukseklik/2))
                
                # Piston çubuğunu güncelle
                if hasattr(self, 'piston_cubugu'):
                    self.piston_cubugu.set_y(self.piston_y_konum + piston_yukseklik)
            
            # Su seviyesini güncelle
            if hasattr(self, 'su_patch'):
                # Pistonun altındaki su seviyesi
                su_yuksekligi = max(0, self.piston_y_konum - cy - 5)  # 5mm boşluk bırak
                self.su_patch.set_height(su_yuksekligi)
                
                # Su yüzeyini güncelle
                if hasattr(self, 'su_yuzeyi'):
                    self.su_yuzeyi.set_ydata([cy + su_yuksekligi, cy + su_yuksekligi])
                
                # Su rengini güncelle
                self.su_patch.set_facecolor(su_rengi)
                self.su_patch.set_alpha(su_alpha)
                self.su_patch.set_edgecolor(su_rengi)
            
            # Krank mekanizmasını güncelle
            if hasattr(self, 'krank_kolu'):
                krank_y = cy + silindir_boy + strok_boy * 0.3
                self.krank_kolu.set_ydata([self.piston_y_konum + silindir_cap * 0.3 + silindir_cap * 0.5, krank_y])
            
            # Krank açısı çizgisini güncelle
            if hasattr(self, 'krank_acisi_cizgisi'):
                krank_radius = strok_boy / 2
                krank_y = cy + silindir_boy + strok_boy * 0.3
                angle_x = 0 + krank_radius * np.cos(angle_rad)
                angle_y = krank_y + krank_radius * np.sin(angle_rad)
                
                self.krank_acisi_cizgisi.set_xdata([0, angle_x])
                self.krank_acisi_cizgisi.set_ydata([krank_y, angle_y])
                
                # Açı değerini güncelle
                self.krank_acisi_text.set_text(f'{self.stroke_acisi:.0f}°')
                self.krank_acisi_text.set_position((0 + krank_radius * 1.3, krank_y))
            
            # Valf durumlarını güncelle
            self.emme_acik = (0 <= self.stroke_acisi < 180)
            self.tahliye_acik = (180 <= self.stroke_acisi < 360)
            
            # Valf pozisyonlarını güncelle (eksenine paralel hareket)
            if hasattr(self, 'emme_valf_bas'):
                # Emme valfı - eksenine paralel hareket (yukarı-aşağı)
                if self.emme_acik:
                    # Açık pozisyon: yukarıda (yuvadan uzak)
                    target_y = self.emme_yuva_y - self.emme_valf_bas_cap * 1.2
                else:
                    # Kapalı pozisyon: yuvaya yakın
                    target_y = self.emme_yuva_y - self.emme_valf_bas_cap/2
                
                self.emme_valf_bas.center = (self.emme_yuva_x, target_y)
            
            if hasattr(self, 'tahliye_valf_bas'):
                # Tahliye valfı - eksenine paralel hareket (yukarı-aşağı)
                if self.tahliye_acik:
                    # Açık pozisyon: aşağıda (yuvadan uzak)
                    target_y = self.tahliye_yuva_y + self.tahliye_valf_bas_cap * 1.2
                else:
                    # Kapalı pozisyon: yuvaya yakın
                    target_y = self.tahliye_yuva_y + self.tahliye_valf_bas_cap/2
                
                self.tahliye_valf_bas.center = (self.tahliye_yuva_x, target_y)
            
            # Borulardaki sıvı akışını güncelle
            self.update_sivi_akisi(akis_hizi)
            
            # Su seviyelerini güncelle
            self.update_su_seviyeleri()
            
            # Grafikteki noktayı güncelle
            grafik_aci = np.radians(self.stroke_acisi * 2)  # 2x hızla
            if hasattr(self, 'grafik_nokta'):
                piston_konum = strok_boy/2 * (1 - np.cos(grafik_aci))
                self.grafik_nokta.set_xdata([grafik_aci])
                self.grafik_nokta.set_ydata([piston_konum/strok_boy])
            
            # Durum metnini güncelle
            self.update_durum_text()
            
            # Performans metnini güncelle
            self.update_perf_text()
            
            # Canvas'ı güncelle
            self.canvas.draw_idle()
            
        except Exception as e:
            print(f"Animasyon hatası: {e}")
    
    def update_sivi_akisi(self, akis_hizi):
        """Borulardaki sıvı akışını günceller"""
        try:
            # Sıvı rengi
            sivi_rengi = self.sivi_rengi_var.get()
            sivi_alpha = self.sivi_alpha_var.get()
            
            # Emme aşamasında
            if self.emme_acik:
                # Emme borularında sıvı azalıyor (silindire akıyor)
                if hasattr(self, 'emme_boru_sivi'):
                    current_width = self.emme_boru_sivi.get_width()
                    new_width = max(0, current_width - 3 * akis_hizi)
                    self.emme_boru_sivi.set_width(new_width)
                    self.emme_boru_sivi.set_x(self.emme_boru_sivi.get_x() + (current_width - new_width))
                
                if hasattr(self, 'emme_baglanti_sivi'):
                    current_height = self.emme_baglanti_sivi.get_height()
                    new_height = max(0, current_height - 2 * akis_hizi)
                    self.emme_baglanti_sivi.set_height(new_height)
                
                # Emme deposundaki su azalıyor
                if hasattr(self, 'emme_depo_su'):
                    current_height = self.emme_depo_su.get_height()
                    new_height = max(0, current_height - 1 * akis_hizi)
                    self.emme_depo_su.set_height(new_height)
                
                # Tahliye borularında sıvı hareketi yok
                if hasattr(self, 'tahliye_boru_sivi'):
                    self.tahliye_boru_sivi.set_width(0)
                if hasattr(self, 'tahliye_baglanti_sivi'):
                    self.tahliye_baglanti_sivi.set_height(0)
            
            # Basma aşamasında
            elif self.tahliye_acik:
                # Tahliye borularında sıvı artıyor (silindirden akıyor)
                if hasattr(self, 'tahliye_boru_sivi'):
                    current_width = self.tahliye_boru_sivi.get_width()
                    new_width = min(self.tahliye_boru_govde.get_width(), 
                                  current_width + 3 * akis_hizi)
                    self.tahliye_boru_sivi.set_width(new_width)
                
                if hasattr(self, 'tahliye_baglanti_sivi'):
                    current_height = self.tahliye_baglanti_sivi.get_height()
                    new_height = min(abs(self.tahliye_baglanti.get_height()), 
                                   current_height + 2 * akis_hizi)
                    self.tahliye_baglanti_sivi.set_height(new_height)
                
                # Tahliye deposundaki su artıyor
                if hasattr(self, 'tahliye_depo_su'):
                    current_height = self.tahliye_depo_su.get_height()
                    new_height = min(self.silindir_boy_var.get() * 0.6, 
                                   current_height + 2 * akis_hizi)
                    self.tahliye_depo_su.set_height(new_height)
                
                # Emme borularında sıvı hareketi yok (sadece renk güncelle)
                if hasattr(self, 'emme_boru_sivi'):
                    # Çok az sıvı kalabilir
                    current_width = self.emme_boru_sivi.get_width()
                    if current_width < self.emme_boru_govde.get_width() * 0.1:
                        new_width = min(self.emme_boru_govde.get_width(),
                                      current_width + 0.5 * akis_hizi)
                        self.emme_boru_sivi.set_width(new_width)
            
            # Sıvı renklerini güncelle
            for sivi_bolge in self.sivi_bolgeleri:
                if sivi_bolge:
                    sivi_bolge.set_facecolor(mcolors.to_rgba(sivi_rengi, alpha=sivi_alpha))
                    sivi_bolge.set_edgecolor(sivi_rengi)
            
        except Exception as e:
            print(f"Sıvı akışı hatası: {e}")
    
    def update_su_seviyeleri(self):
        """Su seviyelerini günceller"""
        try:
            # Emme deposundaki su seviyesi
            if hasattr(self, 'emme_depo_su'):
                # Emme aşamasında su seviyesi azalır
                if self.emme_acik:
                    yeni_yukseklik = max(0, self.emme_depo_su.get_height() - 1.0)
                    self.emme_depo_su.set_height(yeni_yukseklik)
                # Basma aşamasında çok az artabilir (sızıntı)
                else:
                    yeni_yukseklik = min(self.silindir_boy_var.get() * 0.6, 
                                       self.emme_depo_su.get_height() + 0.1)
                    self.emme_depo_su.set_height(yeni_yukseklik)
            
            # Tahliye deposundaki su seviyesi
            if hasattr(self, 'tahliye_depo_su'):
                # Basma aşamasında su seviyesi artar
                if self.tahliye_acik:
                    yeni_yukseklik = min(self.silindir_boy_var.get() * 0.6, 
                                       self.tahliye_depo_su.get_height() + 1.5)
                    self.tahliye_depo_su.set_height(yeni_yukseklik)
                # Emme aşamasında çok az azalabilir (sızıntı)
                else:
                    yeni_yukseklik = max(0, self.tahliye_depo_su.get_height() - 0.1)
                    self.tahliye_depo_su.set_height(yeni_yukseklik)
        except:
            pass
    
    def update_durum_text(self):
        """Durum metnini günceller"""
        durum = ""
        
        if self.animasyon_aktif:
            durum += "📊 ANİMASYON ÇALIŞIYOR\n"
            durum += f"🔧 Devir: {self.devir_sayisi_var.get():.0f} RPM\n"
            durum += f"📐 Krank Açısı: {self.stroke_acisi:.0f}°\n"
            
            if self.emme_acik:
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
            
            durum += f"\n📍 Piston Konumu: {self.piston_y_konum:.0f} mm"
            durum += f"\n💧 Silindirdeki Su: {self.su_patch.get_height():.0f} mm"
            
            # Su seviyeleri
            if hasattr(self, 'emme_depo_su'):
                emme_yuzde = int(self.emme_depo_su.get_height() / (self.silindir_boy_var.get() * 0.6) * 100)
                durum += f"\n📉 Emme Deposu: %{emme_yuzde}"
                if hasattr(self, 'emme_boru_sivi'):
                    boru_doluluk = int(self.emme_boru_sivi.get_width() / self.emme_boru_govde.get_width() * 100)
                    durum += f" | Boru: %{boru_doluluk}"
            
            if hasattr(self, 'tahliye_depo_su'):
                tahliye_yuzde = int(self.tahliye_depo_su.get_height() / (self.silindir_boy_var.get() * 0.6) * 100)
                durum += f"\n📈 Tahliye Deposu: %{tahliye_yuzde}"
                if hasattr(self, 'tahliye_boru_sivi'):
                    boru_doluluk = int(self.tahliye_boru_sivi.get_width() / self.tahliye_boru_govde.get_width() * 100)
                    durum += f" | Boru: %{boru_doluluk}"
        else:
            durum += "⏸ ANİMASYON DURDU\n"
            durum += "▶ Butonuna basarak başlatın\n\n"
            durum += "📋 POMPA PARAMETRELERİ:\n"
            durum += f"• Strok Boyu: {self.strok_boy_var.get():.0f} mm\n"
            durum += f"• Devir Sayısı: {self.devir_sayisi_var.get():.0f} RPM\n"
            durum += f"• Silindir Çapı: {self.silindir_cap_var.get():.0f} mm\n"
            durum += f"• Silindir Boyu: {self.silindir_boy_var.get():.0f} mm"
        
        if hasattr(self, 'durum_text'):
            self.durum_text.delete(1.0, tk.END)
            self.durum_text.insert(1.0, durum)
            self.durum_text.config(state=tk.DISABLED)
    
    def update_perf_text(self):
        """Performans metnini günceller"""
        # Değerleri al
        emme_yuva_cap = self.emme_yuva_cap_var.get()
        emme_valf_bas_cap = self.emme_valf_bas_cap_var.get()
        emme_boru_cap = self.emme_boru_cap_var.get()
        
        tahliye_yuva_cap = self.tahliye_yuva_cap_var.get()
        tahliye_valf_bas_cap = self.tahliye_valf_bas_cap_var.get()
        tahliye_boru_cap = self.tahliye_boru_cap_var.get()
        
        silindir_cap = self.silindir_cap_var.get()
        silindir_boy = self.silindir_boy_var.get()
        strok_boy = self.strok_boy_var.get()
        devir_sayisi = self.devir_sayisi_var.get()
        
        # Hesaplamalar
        piston_alan = np.pi * (silindir_cap/2)**2  # mm²
        strok_hacim = piston_alan * strok_boy / 1e6  # Litre
        dakika_debisi = strok_hacim * (devir_sayisi / 2)  # L/dak (2 strok = 1 devir)
        saat_debisi = dakika_debisi * 60  # L/saat
        
        # Boru kesit alanları
        emme_boru_alan = np.pi * (emme_boru_cap/2)**2
        tahliye_boru_alan = np.pi * (tahliye_boru_cap/2)**2
        
        # Akış hızları
        piston_hiz_ort = (2 * strok_boy * devir_sayisi) / (60 * 1000)  # m/s
        emme_akis_hizi = dakika_debisi / (emme_boru_alan * 60) * 1000 if emme_boru_alan > 0 else 0
        tahliye_akis_hizi = dakika_debisi / (tahliye_boru_alan * 60) * 1000 if tahliye_boru_alan > 0 else 0
        
        # Güç gereksinimi
        basinç_varsayilan = 5  # bar
        guc_watt = (strok_hacim * 1e-3 * basinç_varsayilan * 1e5 * devir_sayisi) / (60 * 2 * 0.7)
        
        perf_text = f"""
📈 PERFORMANS HESAPLAMALARI
────────────────────────
Temel Parametreler:
• Piston Alanı: {piston_alan:.0f} mm²
• Strok Hacmi: {strok_hacim:.3f} L
• Devir: {devir_sayisi:.0f} RPM

Debi Hesapları:
• Dakika Debi: {dakika_debisi:.2f} L/dak
• Saat Debi: {saat_debisi:.2f} L/saat
• Piston Ort. Hız: {piston_hiz_ort:.2f} m/s

Emme Sistemi:
• Yuvası: Ø{emme_yuva_cap:.1f} mm
• Valf Başı: Ø{emme_valf_bas_cap:.1f} mm
• Boru İçi: Ø{emme_boru_cap:.1f} mm
• Akış Hızı: {emme_akis_hizi:.1f} m/s

Tahliye Sistemi:
• Yuvası: Ø{tahliye_yuva_cap:.1f} mm
• Valf Başı: Ø{tahliye_valf_bas_cap:.1f} mm
• Boru İçi: Ø{tahliye_boru_cap:.1f} mm
• Akış Hızı: {tahliye_akis_hizi:.1f} m/s

Valf Konfigürasyonu:
• Emme Valf: {'AÇIK' if self.emme_acik else 'KAPALI'}
• Tahliye Valf: {'AÇIK' if self.tahliye_acik else 'KAPALI'}
• Valf Tipi: Eksene Paralel Hareket

Akış Durumu:
• Emme Boru Doluluk: {int(getattr(self.emme_boru_sivi, 'get_width', lambda: 0)() / getattr(self.emme_boru_govde, 'get_width', lambda: 1)() * 100) if hasattr(self, 'emme_boru_sivi') and hasattr(self, 'emme_boru_govde') else 0}%
• Tahliye Boru Doluluk: {int(getattr(self.tahliye_boru_sivi, 'get_width', lambda: 0)() / getattr(self.tahliye_boru_govde, 'get_width', lambda: 1)() * 100) if hasattr(self, 'tahliye_boru_sivi') and hasattr(self, 'tahliye_boru_govde') else 0}%

Verimlilik:
• Teorik Debi: {dakika_debisi:.1f} L/dak
• Pratik Debi (%85): {dakika_debisi*0.85:.1f} L/dak
• Akış Çarpanı: {self.akis_hizi_var.get():.1f}x
"""
        
        if hasattr(self, 'perf_text'):
            self.perf_text.delete(1.0, tk.END)
            self.perf_text.insert(1.0, perf_text)
            self.perf_text.config(state=tk.DISABLED)

def main():
    root = tk.Tk()
    app = PistonluPompaApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()