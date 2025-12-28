# Kullanıcı Arayüzü modülü

import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

class UIKurulucu:
    """Tkinter UI bileşenlerini oluşturur"""
    
    def __init__(self, root, default_values, colors):
        self.root = root
        self.default_values = default_values
        self.colors = colors
        
        # UI değişkenleri
        self.vars = {}
        self.widgets = {}
    
    def setup_main_ui(self):
        """Ana UI'yi kurar"""
        self.root.title("Pistonlu Pompa Tasarım ve Animasyon Uygulaması")
        self.root.geometry("1600x900")
        
        # Ana frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Sol panel
        left_frame = ttk.LabelFrame(main_frame, text="Pompa Parametreleri", padding="15")
        left_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        
        # Orta panel
        center_frame = ttk.LabelFrame(main_frame, text="Pompa Animasyonu", padding="10")
        center_frame.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), padx=10)
        
        # Sağ panel
        right_frame = ttk.LabelFrame(main_frame, text="Kontrol Paneli ve Bilgiler", padding="15")
        right_frame.grid(row=0, column=2, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(10, 0))
        
        # Grid yapılandırması
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=3)
        main_frame.columnconfigure(2, weight=1)
        main_frame.rowconfigure(0, weight=1)
        
        return left_frame, center_frame, right_frame
    
    def create_input_fields(self, parent):
        """Giriş alanlarını oluşturur"""
        # Silindir parametreleri
        silindir_frame = ttk.LabelFrame(parent, text="Silindir Özellikleri", padding="10")
        silindir_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        self.vars['silindir_cap'] = tk.DoubleVar(value=self.default_values['silindir_cap'])
        self.vars['silindir_boy'] = tk.DoubleVar(value=self.default_values['silindir_boy'])
        
        ttk.Label(silindir_frame, text="Silindir Çapı (mm):").grid(row=0, column=0, sticky=tk.W, pady=5)
        ttk.Entry(silindir_frame, textvariable=self.vars['silindir_cap'], width=15).grid(row=0, column=1, pady=5, padx=(5, 15))
        
        ttk.Label(silindir_frame, text="Silindir Boyu (mm):").grid(row=1, column=0, sticky=tk.W, pady=5)
        ttk.Entry(silindir_frame, textvariable=self.vars['silindir_boy'], width=15).grid(row=1, column=1, pady=5, padx=(5, 15))
        
        # Strok ve devir parametreleri
        strok_frame = ttk.LabelFrame(parent, text="Hareket Parametreleri", padding="10")
        strok_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        self.vars['strok_boy'] = tk.DoubleVar(value=self.default_values['strok_boy'])
        self.vars['devir_sayisi'] = tk.DoubleVar(value=self.default_values['devir_sayisi'])
        
        ttk.Label(strok_frame, text="Strok Boyu (mm):").grid(row=0, column=0, sticky=tk.W, pady=5)
        strok_scale = ttk.Scale(strok_frame, from_=50, to=300, 
                               variable=self.vars['strok_boy'], 
                               orient=tk.HORIZONTAL, length=150)
        strok_scale.grid(row=0, column=1, pady=5, padx=(5, 15))
        ttk.Label(strok_frame, textvariable=self.vars['strok_boy']).grid(row=0, column=2, pady=5)
        
        ttk.Label(strok_frame, text="Devir Sayısı (RPM):").grid(row=1, column=0, sticky=tk.W, pady=5)
        devir_scale = ttk.Scale(strok_frame, from_=10, to=300, 
                               variable=self.vars['devir_sayisi'], 
                               orient=tk.HORIZONTAL, length=150)
        devir_scale.grid(row=1, column=1, pady=5, padx=(5, 15))
        ttk.Label(strok_frame, textvariable=self.vars['devir_sayisi']).grid(row=1, column=2, pady=5)
        
        # Emme Valf Parametreleri
        emme_valf_frame = ttk.LabelFrame(parent, text="Emme Valf Özellikleri", padding="10")
        emme_valf_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        self.vars['emme_yuva_cap'] = tk.DoubleVar(value=self.default_values['emme_yuva_cap'])
        self.vars['emme_valf_bas_cap'] = tk.DoubleVar(value=self.default_values['emme_valf_bas_cap'])
        self.vars['emme_boru_cap'] = tk.DoubleVar(value=self.default_values['emme_boru_cap'])
        
        ttk.Label(emme_valf_frame, text="Emme Yuvası Çapı (mm):").grid(row=0, column=0, sticky=tk.W, pady=3)
        ttk.Entry(emme_valf_frame, textvariable=self.vars['emme_yuva_cap'], width=15).grid(row=0, column=1, pady=3, padx=(5, 15))
        
        ttk.Label(emme_valf_frame, text="Emme Valfı Baş Çapı (mm):").grid(row=1, column=0, sticky=tk.W, pady=3)
        ttk.Entry(emme_valf_frame, textvariable=self.vars['emme_valf_bas_cap'], width=15).grid(row=1, column=1, pady=3, padx=(5, 15))
        
        ttk.Label(emme_valf_frame, text="Emme Borusu İç Çapı (mm):").grid(row=2, column=0, sticky=tk.W, pady=3)
        ttk.Entry(emme_valf_frame, textvariable=self.vars['emme_boru_cap'], width=15).grid(row=2, column=1, pady=3, padx=(5, 15))
        
        # Tahliye Valf Parametreleri
        tahliye_valf_frame = ttk.LabelFrame(parent, text="Tahliye Valf Özellikleri", padding="10")
        tahliye_valf_frame.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        self.vars['tahliye_yuva_cap'] = tk.DoubleVar(value=self.default_values['tahliye_yuva_cap'])
        self.vars['tahliye_valf_bas_cap'] = tk.DoubleVar(value=self.default_values['tahliye_valf_bas_cap'])
        self.vars['tahliye_boru_cap'] = tk.DoubleVar(value=self.default_values['tahliye_boru_cap'])
        
        ttk.Label(tahliye_valf_frame, text="Tahliye Yuvası Çapı (mm):").grid(row=0, column=0, sticky=tk.W, pady=3)
        ttk.Entry(tahliye_valf_frame, textvariable=self.vars['tahliye_yuva_cap'], width=15).grid(row=0, column=1, pady=3, padx=(5, 15))
        
        ttk.Label(tahliye_valf_frame, text="Tahliye Valfı Baş Çapı (mm):").grid(row=1, column=0, sticky=tk.W, pady=3)
        ttk.Entry(tahliye_valf_frame, textvariable=self.vars['tahliye_valf_bas_cap'], width=15).grid(row=1, column=1, pady=3, padx=(5, 15))
        
        ttk.Label(tahliye_valf_frame, text="Tahliye Borusu İç Çapı (mm):").grid(row=2, column=0, sticky=tk.W, pady=3)
        ttk.Entry(tahliye_valf_frame, textvariable=self.vars['tahliye_boru_cap'], width=15).grid(row=2, column=1, pady=3, padx=(5, 15))
        
        # Valf açıklık açısı
        valf_aciklik_frame = ttk.LabelFrame(parent, text="Valf Açıklık Açısı", padding="10")
        valf_aciklik_frame.grid(row=4, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        self.vars['valf_aciklik'] = tk.DoubleVar(value=self.default_values['valf_aciklik'])
        ttk.Label(valf_aciklik_frame, text="Valf Açıklık Açısı (°):").grid(row=0, column=0, sticky=tk.W, pady=5)
        valf_aciklik_scale = ttk.Scale(valf_aciklik_frame, from_=10, to=60, 
                                       variable=self.vars['valf_aciklik'], 
                                       orient=tk.HORIZONTAL, length=150)
        valf_aciklik_scale.grid(row=0, column=1, pady=5, padx=(5, 15))
        ttk.Label(valf_aciklik_frame, textvariable=self.vars['valf_aciklik']).grid(row=0, column=2, pady=5)
        
        # Sıvı özellikleri
        su_frame = ttk.LabelFrame(parent, text="Sıvı Özellikleri", padding="10")
        su_frame.grid(row=5, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        self.vars['sivi_rengi'] = tk.StringVar(value="#2980b9")
        self.vars['sivi_alpha'] = tk.DoubleVar(value=0.7)
        self.vars['akis_hizi'] = tk.DoubleVar(value=1.0)
        
        ttk.Label(su_frame, text="Sıvı Rengi:").grid(row=0, column=0, sticky=tk.W, pady=5)
        ttk.Entry(su_frame, textvariable=self.vars['sivi_rengi'], width=15).grid(row=0, column=1, pady=5, padx=(5, 15))
        
        ttk.Label(su_frame, text="Sıvı Şeffaflığı:").grid(row=1, column=0, sticky=tk.W, pady=5)
        alpha_scale = ttk.Scale(su_frame, from_=0.1, to=1.0, 
                               variable=self.vars['sivi_alpha'], 
                               orient=tk.HORIZONTAL, length=150)
        alpha_scale.grid(row=1, column=1, pady=5, padx=(5, 15))
        
        ttk.Label(su_frame, text="Akış Hızı Çarpanı:").grid(row=2, column=0, sticky=tk.W, pady=5)
        akis_scale = ttk.Scale(su_frame, from_=0.5, to=3.0, 
                               variable=self.vars['akis_hizi'], 
                               orient=tk.HORIZONTAL, length=150)
        akis_scale.grid(row=2, column=1, pady=5, padx=(5, 15))
        
        # Butonlar
        button_frame = ttk.Frame(parent, padding="10")
        button_frame.grid(row=6, column=0, sticky=(tk.W, tk.E))
        
        self.widgets['ciz_button'] = ttk.Button(button_frame, text="Pompayı Çiz", width=15)
        self.widgets['ciz_button'].pack(side=tk.LEFT, padx=(0, 10))
        
        self.widgets['varsayilan_button'] = ttk.Button(button_frame, text="Varsayılanları Yükle", width=15)
        self.widgets['varsayilan_button'].pack(side=tk.LEFT)
        
        return self.vars
    
    def setup_animation_area(self, parent):
        """Animasyon alanını kurar"""
        fig, (ax_main, ax_graph) = plt.subplots(2, 1, figsize=(10, 10), 
                                               gridspec_kw={'height_ratios': [3, 1]})
        fig.patch.set_facecolor('#f0f0f0')
        fig.subplots_adjust(hspace=0.3)
        
        canvas = FigureCanvasTkAgg(fig, parent)
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        return fig, ax_main, ax_graph, canvas
    
    def create_control_panel(self, parent):
        """Kontrol panelini oluşturur"""
        # Animasyon kontrolleri
        anim_frame = ttk.LabelFrame(parent, text="Animasyon Kontrolleri", padding="10")
        anim_frame.pack(fill=tk.X, pady=(0, 10))
        
        control_frame = ttk.Frame(anim_frame)
        control_frame.pack(fill=tk.X)
        
        self.widgets['baslat_button'] = ttk.Button(control_frame, text="▶ Başlat", width=12)
        self.widgets['baslat_button'].pack(side=tk.LEFT, padx=(0, 5))
        
        self.widgets['durdur_button'] = ttk.Button(control_frame, text="⏸ Durdur", width=12)
        self.widgets['durdur_button'].pack(side=tk.LEFT, padx=5)
        
        self.widgets['sifirla_button'] = ttk.Button(control_frame, text="⏹ Sıfırla", width=12)
        self.widgets['sifirla_button'].pack(side=tk.LEFT, padx=(5, 0))
        
        # Hız kontrolü
        hiz_frame = ttk.Frame(anim_frame)
        hiz_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.vars['anim_hizi'] = tk.DoubleVar(value=1.0)
        ttk.Label(hiz_frame, text="Animasyon Hızı:").pack(side=tk.LEFT)
        hiz_scale = ttk.Scale(hiz_frame, from_=0.1, to=5.0, 
                             variable=self.vars['anim_hizi'],
                             orient=tk.HORIZONTAL, length=150)
        hiz_scale.pack(side=tk.LEFT, padx=5)
        
        # Pompa durum göstergesi
        durum_frame = ttk.LabelFrame(parent, text="Pompa Durumu", padding="10")
        durum_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.widgets['durum_text'] = tk.Text(durum_frame, height=6, width=30, wrap=tk.WORD)
        self.widgets['durum_text'].pack(fill=tk.BOTH, expand=True)
        
        # Performans göstergeleri
        perf_frame = ttk.LabelFrame(parent, text="Performans Hesaplamaları", padding="10")
        perf_frame.pack(fill=tk.BOTH, expand=True)
        
        self.widgets['perf_text'] = tk.Text(perf_frame, height=12, width=30, wrap=tk.WORD)
        self.widgets['perf_text'].pack(fill=tk.BOTH, expand=True)
        
        return self.vars
    
    def update_text_widget(self, widget_name, text):
        """Metin widget'ını günceller"""
        if widget_name in self.widgets:
            widget = self.widgets[widget_name]
            widget.config(state=tk.NORMAL)
            widget.delete(1.0, tk.END)
            widget.insert(1.0, text)
            widget.config(state=tk.DISABLED)
    
    def show_error(self, title, message):
        """Hata mesajı gösterir"""
        messagebox.showerror(title, message)
    
    def show_warning(self, title, message):
        """Uyarı mesajı gösterir"""
        messagebox.showwarning(title, message)
