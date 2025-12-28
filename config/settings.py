# Varsayılan parametreler ve ayarlar

DEFAULT_VALUES = {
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

# UI ayarları
WINDOW_WIDTH = 1600
WINDOW_HEIGHT = 900
WINDOW_TITLE = "Pistonlu Pompa Tasarım ve Animasyon Uygulaması"

# Renk şeması
COLORS = {
    'silindir_edge': '#2c3e50',
    'silindir_fill': '#ecf0f1',
    'kapak': '#bdc3c7',
    'kapak_edge': '#34495e',
    'piston': '#e74c3c',
    'piston_edge': '#c0392b',
    'segment': '#95a5a6',
    'segment_edge': '#7f8c8d',
    'emme': '#27ae60',
    'tahliye': '#e67e22',
    'boru': '#1a5276',
    'su_default': '#2980b9',
}

# Animasyon ayarları
ANIMATION_FRAMES = 360
DEFAULT_ANIM_SPEED = 1.0
DEFAULT_FLUID_ALPHA = 0.7
DEFAULT_FLUID_SPEED_MULTIPLIER = 1.0

# Pressure ve verimlilik
DEFAULT_PRESSURE_BAR = 5  # bar
EFFICIENCY = 0.85  # %85 verimlilik
MECHANICAL_EFFICIENCY = 0.7

# Yapılandırma doğrulama sınırları
VALVE_HEAD_MIN_RATIO = 1.2  # Valf başı minimum/yuva çapı oranı
MAX_STROKE_RATIO = 0.8  # Maksimum strok/silindir boyu oranı
