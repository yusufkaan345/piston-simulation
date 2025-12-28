# Veri modelleri ve sınıflar

class PompaParametreleri:
    """Pompa tasarım parametrelerini yönetir"""
    
    def __init__(self, default_values):
        # Silindir parametreleri
        self.silindir_cap = default_values['silindir_cap']
        self.silindir_boy = default_values['silindir_boy']
        
        # Hareket parametreleri
        self.strok_boy = default_values['strok_boy']
        self.devir_sayisi = default_values['devir_sayisi']
        self.valf_aciklik = default_values['valf_aciklik']
        
        # Emme valf parametreleri
        self.emme_yuva_cap = default_values['emme_yuva_cap']
        self.emme_valf_bas_cap = default_values['emme_valf_bas_cap']
        self.emme_boru_cap = default_values['emme_boru_cap']
        
        # Tahliye valf parametreleri
        self.tahliye_yuva_cap = default_values['tahliye_yuva_cap']
        self.tahliye_valf_bas_cap = default_values['tahliye_valf_bas_cap']
        self.tahliye_boru_cap = default_values['tahliye_boru_cap']
        
        # Sıvı özellikleri
        self.sivi_rengi = "#2980b9"
        self.sivi_alpha = 0.7
        self.akis_hizi_carpi = 1.0
    
    def validate(self):
        """Parametreleri doğrular"""
        errors = []
        
        if self.silindir_cap <= 0 or self.silindir_boy <= 0 or self.strok_boy <= 0:
            errors.append("Silindir boyutları pozitif olmalıdır!")
        
        if self.strok_boy > self.silindir_boy * 0.8:
            errors.append("Strok boyu silindir boyunun %80'inden fazla olamaz!")
        
        if self.emme_valf_bas_cap < self.emme_yuva_cap * 1.2:
            errors.append("Emme valfı baş çapı yuvadan %.20f oranında küçük olamaz!")
        
        if self.tahliye_valf_bas_cap < self.tahliye_yuva_cap * 1.2:
            errors.append("Tahliye valfı baş çapı yuvadan %.20f oranında küçük olamaz!")
        
        return errors

class AnimasyonDurumu:
    """Animasyon durumunu yönetir"""
    
    def __init__(self):
        self.aktif = False
        self.stroke_acisi = 0
        self.piston_y_konum = 0
        self.su_seviyesi = 0
        self.emme_acik = True
        self.tahliye_acik = False
        
        # Akış bölgeleri
        self.akim_bolgeleri = []
        self.akis_yonleri = []
        self.sivi_bolgeleri = []
    
    def reset(self):
        """Durumu sıfırlar"""
        self.aktif = False
        self.stroke_acisi = 0
        self.piston_y_konum = 0
        self.su_seviyesi = 0
        self.emme_acik = True
        self.tahliye_acik = False
        self.akim_bolgeleri = []
        self.akis_yonleri = []
        self.sivi_bolgeleri = []

class PompaGrafigiVerileri:
    """Pompa grafiği için verileri yönetir"""
    
    def __init__(self):
        self.piston_konum_verileri = []
        self.debi_verileri = []
        self.emme_valf_durum = []
        self.tahliye_valf_durum = []
        self.zaman_verileri = []
