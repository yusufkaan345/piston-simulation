# Valf ve boru sistemi çizimi

import numpy as np
import matplotlib.patches as patches
import matplotlib.colors as mcolors
from matplotlib.patches import FancyArrowPatch

class ValfSistemi:
    """Emme ve tahliye valflerini yönetir"""
    
    def __init__(self):
        self.emme_yuva = None
        self.emme_valf_bas = None
        self.tahliye_yuva = None
        self.tahliye_valf_bas = None
        
        self.emme_yuva_x = 0
        self.emme_yuva_y = 0
        self.tahliye_yuva_x = 0
        self.tahliye_yuva_y = 0
    
    def ciz_valfler(self, ax, cx, cy, silindir_cap, emme_yuva_cap, emme_valf_bas_cap,
                   tahliye_yuva_cap, tahliye_valf_bas_cap, colors):
        """Valf sistemini çizer"""
        yuva_uzaklik = silindir_cap * 0.3
        
        # Emme yuvası ve valfı (sol taraf)
        self.emme_yuva_x = cx - silindir_cap/4
        self.emme_yuva_y = cy - yuva_uzaklik
        
        emme_yuva = patches.Circle(
            (self.emme_yuva_x, self.emme_yuva_y),
            emme_yuva_cap/2,
            linewidth=2,
            edgecolor=colors['emme'],
            facecolor=mcolors.to_rgba(colors['emme'], alpha=0.3),
            zorder=4
        )
        ax.add_patch(emme_yuva)
        
        self.emme_valf_bas = patches.Circle(
            (self.emme_yuva_x, self.emme_yuva_y - emme_valf_bas_cap/2),
            emme_valf_bas_cap/2,
            linewidth=2,
            edgecolor=mcolors.to_rgba(colors['emme'], alpha=0.8),
            facecolor=mcolors.to_rgba(colors['emme'], alpha=0.5),
            zorder=5
        )
        ax.add_patch(self.emme_valf_bas)
        
        ax.text(self.emme_yuva_x, self.emme_yuva_y - emme_valf_bas_cap,
               f'EMME\nØ{emme_yuva_cap:.0f}mm',
               ha='center', va='top', fontsize=8, fontweight='bold',
               color=colors['emme'], zorder=6)
        
        # Tahliye yuvası ve valfı (sağ taraf)
        self.tahliye_yuva_x = cx + silindir_cap/4
        self.tahliye_yuva_y = cy - yuva_uzaklik
        
        tahliye_yuva = patches.Circle(
            (self.tahliye_yuva_x, self.tahliye_yuva_y),
            tahliye_yuva_cap/2,
            linewidth=2,
            edgecolor=colors['tahliye'],
            facecolor=mcolors.to_rgba(colors['tahliye'], alpha=0.3),
            zorder=4
        )
        ax.add_patch(tahliye_yuva)
        
        self.tahliye_valf_bas = patches.Circle(
            (self.tahliye_yuva_x, self.tahliye_yuva_y + tahliye_valf_bas_cap/2),
            tahliye_valf_bas_cap/2,
            linewidth=2,
            edgecolor=mcolors.to_rgba(colors['tahliye'], alpha=0.8),
            facecolor=mcolors.to_rgba(colors['tahliye'], alpha=0.5),
            zorder=5
        )
        ax.add_patch(self.tahliye_valf_bas)
        
        ax.text(self.tahliye_yuva_x, self.tahliye_yuva_y + tahliye_valf_bas_cap,
               f'TAHLİYE\nØ{tahliye_yuva_cap:.0f}mm',
               ha='center', va='bottom', fontsize=8, fontweight='bold',
               color=colors['tahliye'], zorder=6)
        
        # Silindirden yuvalara bağlantı kanalları
        baglanti_kalinlik = min(emme_yuva_cap, tahliye_yuva_cap) / 3
        
        emme_baglanti = patches.FancyBboxPatch(
            (self.emme_yuva_x - baglanti_kalinlik/2, cy),
            baglanti_kalinlik,
            self.emme_yuva_y - cy,
            linewidth=1,
            edgecolor=colors['emme'],
            facecolor=mcolors.to_rgba(colors['emme'], alpha=0.2),
            boxstyle="round,pad=0.02",
            zorder=3
        )
        ax.add_patch(emme_baglanti)
        
        tahliye_baglanti = patches.FancyBboxPatch(
            (self.tahliye_yuva_x - baglanti_kalinlik/2, cy),
            baglanti_kalinlik,
            self.tahliye_yuva_y - cy,
            linewidth=1,
            edgecolor=colors['tahliye'],
            facecolor=mcolors.to_rgba(colors['tahliye'], alpha=0.2),
            boxstyle="round,pad=0.02",
            zorder=3
        )
        ax.add_patch(tahliye_baglanti)
        
        return {
            'emme_yuva': emme_yuva,
            'emme_valf': self.emme_valf_bas,
            'tahliye_yuva': tahliye_yuva,
            'tahliye_valf': self.tahliye_valf_bas,
            'emme_baglanti': emme_baglanti,
            'tahliye_baglanti': tahliye_baglanti
        }
    
    def update_valf_durum(self, emme_acik, tahliye_acik, emme_valf_bas_cap, tahliye_valf_bas_cap):
        """Valf durumunu günceller"""
        if self.emme_valf_bas:
            if emme_acik:
                target_y = self.emme_yuva_y - emme_valf_bas_cap * 1.2
            else:
                target_y = self.emme_yuva_y - emme_valf_bas_cap/2
            self.emme_valf_bas.center = (self.emme_yuva_x, target_y)
        
        if self.tahliye_valf_bas:
            if tahliye_acik:
                target_y = self.tahliye_yuva_y + tahliye_valf_bas_cap * 1.2
            else:
                target_y = self.tahliye_yuva_y + tahliye_valf_bas_cap/2
            self.tahliye_valf_bas.center = (self.tahliye_yuva_x, target_y)

class BoruSistemi:
    """Emme ve tahliye boru sistemlerini yönetir"""
    
    def __init__(self):
        self.emme_boru_govde = None
        self.emme_boru_sivi = None
        self.emme_depo = None
        self.emme_depo_su = None
        self.emme_baglanti = None
        self.emme_baglanti_sivi = None
        
        self.tahliye_boru_govde = None
        self.tahliye_boru_sivi = None
        self.tahliye_depo = None
        self.tahliye_depo_su = None
        self.tahliye_baglanti = None
        self.tahliye_baglanti_sivi = None
        
        self.sivi_bolgeleri = []
        self.emme_ok = None
        self.tahliye_ok = None
    
    def ciz_boru_sistemi(self, ax, cx, cy, silindir_cap, silindir_boy,
                        emme_boru_cap, tahliye_boru_cap,
                        emme_yuva_x, emme_yuva_y, tahliye_yuva_x, tahliye_yuva_y,
                        sivi_rengi, sivi_alpha, colors):
        """Boru sistemini çizer"""
        boru_rengi = colors['boru']
        boru_alpha = 0.3
        
        # EMME BORU SİSTEMİ
        emme_boru_genislik = emme_boru_cap
        emme_boru_x = emme_yuva_x - emme_boru_genislik * 2
        emme_boru_y = emme_yuva_y
        
        # Emme borusu gövdesi
        self.emme_boru_govde = patches.Rectangle(
            (emme_boru_x - silindir_cap * 1.5, emme_boru_y - emme_boru_genislik/2),
            silindir_cap * 1.5, emme_boru_genislik,
            linewidth=2,
            edgecolor=boru_rengi,
            facecolor=mcolors.to_rgba(boru_rengi, alpha=boru_alpha),
            zorder=1
        )
        ax.add_patch(self.emme_boru_govde)
        
        # Emme borusu sıvısı
        self.emme_boru_sivi = patches.Rectangle(
            (emme_boru_x - silindir_cap * 1.5, emme_boru_y - emme_boru_genislik/2),
            silindir_cap * 1.5, emme_boru_genislik,
            linewidth=0,
            edgecolor=sivi_rengi,
            facecolor=mcolors.to_rgba(sivi_rengi, alpha=sivi_alpha),
            zorder=1.5
        )
        ax.add_patch(self.emme_boru_sivi)
        
        # Emme deposu
        self.emme_depo = patches.Rectangle(
            (emme_boru_x - silindir_cap * 2.5, cy - silindir_boy * 0.3),
            silindir_cap, silindir_boy * 0.6,
            linewidth=2,
            edgecolor=boru_rengi,
            facecolor=mcolors.to_rgba(boru_rengi, alpha=0.2),
            zorder=1
        )
        ax.add_patch(self.emme_depo)
        
        # Emme deposu sıvısı
        self.emme_depo_su = patches.Rectangle(
            (emme_boru_x - silindir_cap * 2.5, cy - silindir_boy * 0.3),
            silindir_cap, silindir_boy * 0.4,
            linewidth=0,
            edgecolor=sivi_rengi,
            facecolor=mcolors.to_rgba(sivi_rengi, alpha=sivi_alpha),
            zorder=1.5
        )
        ax.add_patch(self.emme_depo_su)
        
        ax.text(emme_boru_x - silindir_cap * 2, cy - silindir_boy * 0.4,
               'EMME\nDEPOSU', ha='center', va='top',
               fontsize=8, fontweight='bold', color=boru_rengi)
        
        # Emme bağlantısı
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
        ax.add_patch(self.emme_baglanti)
        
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
        ax.add_patch(self.emme_baglanti_sivi)
        
        # TAHLIYE BORU SİSTEMİ
        tahliye_boru_genislik = tahliye_boru_cap
        tahliye_boru_x = tahliye_yuva_x + tahliye_boru_genislik * 2
        
        # Tahliye borusu gövdesi
        self.tahliye_boru_govde = patches.Rectangle(
            (tahliye_yuva_x, tahliye_yuva_y - tahliye_boru_genislik/2),
            silindir_cap * 1.5, tahliye_boru_genislik,
            linewidth=2,
            edgecolor=boru_rengi,
            facecolor=mcolors.to_rgba(boru_rengi, alpha=boru_alpha),
            zorder=1
        )
        ax.add_patch(self.tahliye_boru_govde)
        
        # Tahliye borusu sıvısı (başlangıçta boş)
        self.tahliye_boru_sivi = patches.Rectangle(
            (tahliye_yuva_x, tahliye_yuva_y - tahliye_boru_genislik/2),
            0, tahliye_boru_genislik,
            linewidth=0,
            edgecolor=sivi_rengi,
            facecolor=mcolors.to_rgba(sivi_rengi, alpha=sivi_alpha),
            zorder=1.5
        )
        ax.add_patch(self.tahliye_boru_sivi)
        
        # Tahliye deposu
        self.tahliye_depo = patches.Rectangle(
            (tahliye_boru_x + silindir_cap * 1.5, cy - silindir_boy * 0.3),
            silindir_cap, silindir_boy * 0.6,
            linewidth=2,
            edgecolor=boru_rengi,
            facecolor=mcolors.to_rgba(boru_rengi, alpha=0.2),
            zorder=1
        )
        ax.add_patch(self.tahliye_depo)
        
        # Tahliye deposu sıvısı (başlangıçta boş)
        self.tahliye_depo_su = patches.Rectangle(
            (tahliye_boru_x + silindir_cap * 1.5, cy - silindir_boy * 0.3),
            silindir_cap, 0,
            linewidth=0,
            edgecolor=sivi_rengi,
            facecolor=mcolors.to_rgba(sivi_rengi, alpha=sivi_alpha),
            zorder=1.5
        )
        ax.add_patch(self.tahliye_depo_su)
        
        ax.text(tahliye_boru_x + silindir_cap * 2, cy - silindir_boy * 0.4,
               'TAHLİYE\nDEPOSU', ha='center', va='top',
               fontsize=8, fontweight='bold', color=boru_rengi)
        
        # Tahliye bağlantısı
        self.tahliye_baglanti = patches.Rectangle(
            (tahliye_boru_x + silindir_cap * 1.5 - tahliye_boru_genislik/2, 
             tahliye_yuva_y - tahliye_boru_genislik/2),
            tahliye_boru_genislik,
            (cy - silindir_boy * 0.3) - (tahliye_yuva_y - tahliye_boru_genislik/2),
            linewidth=2,
            edgecolor=boru_rengi,
            facecolor=mcolors.to_rgba(boru_rengi, alpha=boru_alpha),
            zorder=1
        )
        ax.add_patch(self.tahliye_baglanti)
        
        self.tahliye_baglanti_sivi = patches.Rectangle(
            (tahliye_boru_x + silindir_cap * 1.5 - tahliye_boru_genislik/2, 
             tahliye_yuva_y - tahliye_boru_genislik/2),
            tahliye_boru_genislik, 0,
            linewidth=0,
            edgecolor=sivi_rengi,
            facecolor=mcolors.to_rgba(sivi_rengi, alpha=sivi_alpha),
            zorder=1.5
        )
        ax.add_patch(self.tahliye_baglanti_sivi)
        
        # Boru yön okları
        self.emme_ok = patches.FancyArrowPatch(
            (emme_boru_x - silindir_cap * 1.5, emme_boru_y),
            (emme_yuva_x, emme_boru_y),
            arrowstyle='->', mutation_scale=20,
            color=colors['emme'], linewidth=2,
            zorder=5
        )
        ax.add_patch(self.emme_ok)
        
        self.tahliye_ok = patches.FancyArrowPatch(
            (tahliye_yuva_x, tahliye_yuva_y),
            (tahliye_boru_x + silindir_cap * 1.5, tahliye_yuva_y),
            arrowstyle='->', mutation_scale=20,
            color=colors['tahliye'], linewidth=2,
            zorder=5
        )
        ax.add_patch(self.tahliye_ok)
        
        # Sıvı bölgeleri
        self.sivi_bolgeleri = [
            self.emme_boru_sivi, self.emme_baglanti_sivi, self.emme_depo_su,
            self.tahliye_boru_sivi, self.tahliye_baglanti_sivi, self.tahliye_depo_su
        ]
        
        return {
            'emme_boru': self.emme_boru_govde,
            'emme_depo': self.emme_depo,
            'tahliye_boru': self.tahliye_boru_govde,
            'tahliye_depo': self.tahliye_depo
        }
    
    def update_akis(self, emme_acik, tahliye_acik, akis_hizi, sivi_rengi, sivi_alpha):
        """Akışı günceller"""
        if emme_acik:
            if self.emme_boru_sivi:
                current_width = self.emme_boru_sivi.get_width()
                new_width = max(0, current_width - 3 * akis_hizi)
                self.emme_boru_sivi.set_width(new_width)
                self.emme_boru_sivi.set_x(self.emme_boru_sivi.get_x() + (current_width - new_width))
            
            if self.emme_baglanti_sivi:
                current_height = self.emme_baglanti_sivi.get_height()
                new_height = max(0, current_height - 2 * akis_hizi)
                self.emme_baglanti_sivi.set_height(new_height)
            
            if self.emme_depo_su:
                current_height = self.emme_depo_su.get_height()
                new_height = max(0, current_height - 1 * akis_hizi)
                self.emme_depo_su.set_height(new_height)
            
            if self.tahliye_boru_sivi:
                self.tahliye_boru_sivi.set_width(0)
            if self.tahliye_baglanti_sivi:
                self.tahliye_baglanti_sivi.set_height(0)
        
        elif tahliye_acik:
            if self.tahliye_boru_sivi:
                current_width = self.tahliye_boru_sivi.get_width()
                new_width = min(self.tahliye_boru_govde.get_width(), 
                              current_width + 3 * akis_hizi)
                self.tahliye_boru_sivi.set_width(new_width)
            
            if self.tahliye_baglanti_sivi:
                current_height = self.tahliye_baglanti_sivi.get_height()
                new_height = min(abs(self.tahliye_baglanti.get_height()), 
                               current_height + 2 * akis_hizi)
                self.tahliye_baglanti_sivi.set_height(new_height)
            
            if self.tahliye_depo_su:
                current_height = self.tahliye_depo_su.get_height()
                tahliye_max = abs(self.tahliye_depo.get_height())
                new_height = min(tahliye_max, current_height + 2 * akis_hizi)
                self.tahliye_depo_su.set_height(new_height)
            
            if self.emme_boru_sivi:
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
