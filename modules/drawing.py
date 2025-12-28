# Çizim fonksiyonları - geometri ve görünüm

import numpy as np
import matplotlib.patches as patches
import matplotlib.colors as mcolors
from matplotlib.patches import FancyArrowPatch, Arc

class SilindirCizici:
    """Silindir ve temel bileşenleri çizer"""
    
    @staticmethod
    def ciz_silindir(ax, cx, cy, cap, boy, colors):
        """Silindiri çizer"""
        # Silindir gövdesi
        silindir = patches.Rectangle(
            (cx - cap/2, cy),
            cap, boy,
            linewidth=3,
            edgecolor=colors['silindir_edge'],
            facecolor=colors['silindir_fill'],
            alpha=0.8,
            zorder=1
        )
        ax.add_patch(silindir)
        
        # Silindir başlıkları
        alt_kapak = patches.Rectangle(
            (cx - cap/2 - cap*0.1, cy - cap*0.1),
            cap * 1.2, cap * 0.2,
            linewidth=2,
            edgecolor=colors['kapak_edge'],
            facecolor=colors['kapak'],
            zorder=2
        )
        ax.add_patch(alt_kapak)
        
        ust_kapak = patches.Rectangle(
            (cx - cap/2 - cap*0.1, cy + boy - cap*0.1),
            cap * 1.2, cap * 0.2,
            linewidth=2,
            edgecolor=colors['kapak_edge'],
            facecolor=colors['kapak'],
            zorder=2
        )
        ax.add_patch(ust_kapak)
        
        # Silindir etiketi
        ax.text(cx, cy + boy/2, 'SİLİNDİR',
               ha='center', va='center', fontsize=11, fontweight='bold',
               color=colors['silindir_edge'], rotation=90, zorder=5)
        
        return {'silindir': silindir, 'alt_kapak': alt_kapak, 'ust_kapak': ust_kapak}

class SuCizici:
    """Su ve sıvı görünümünü yönetir"""
    
    def __init__(self):
        self.su_patch = None
        self.su_yuzeyi = None
    
    def ciz_su(self, ax, cx, cy, silindir_cap, strok_boy, sivi_rengi, sivi_alpha):
        """Silindir içindeki suyu çizer"""
        su_yuksekligi = strok_boy * 0.5
        
        self.su_patch = patches.Rectangle(
            (cx - silindir_cap/2 * 0.98, cy),
            silindir_cap * 0.96, su_yuksekligi,
            linewidth=0,
            edgecolor=sivi_rengi,
            facecolor=sivi_rengi,
            alpha=sivi_alpha,
            zorder=1.5
        )
        ax.add_patch(self.su_patch)
        
        self.su_yuzeyi = ax.plot(
            [cx - silindir_cap/2 * 0.98, cx + silindir_cap/2 * 0.98],
            [cy + su_yuksekligi, cy + su_yuksekligi],
            color='#3498db', linewidth=2, zorder=2
        )[0]
        
        return {'su_patch': self.su_patch, 'su_yuzeyi': self.su_yuzeyi}
    
    def update_su(self, piston_y, cy, silindir_cap, sivi_rengi, sivi_alpha):
        """Su seviyesini günceller"""
        if self.su_patch:
            su_yuksekligi = max(0, piston_y - cy - 5)
            self.su_patch.set_height(su_yuksekligi)
            self.su_patch.set_facecolor(sivi_rengi)
            self.su_patch.set_alpha(sivi_alpha)
            
            if self.su_yuzeyi:
                self.su_yuzeyi.set_ydata([cy + su_yuksekligi, cy + su_yuksekligi])

class PistonCizici:
    """Piston ve hareketi çizer"""
    
    def __init__(self):
        self.piston_patch = None
        self.segman_patches = []
        self.piston_label = None
        self.piston_cubugu = None
    
    def ciz_piston(self, ax, cx, y_pos, silindir_cap, strok_boy, colors):
        """Pistonu çizer"""
        piston_yukseklik = silindir_cap * 0.3
        
        # Piston gövdesi
        self.piston_patch = patches.Rectangle(
            (cx - silindir_cap/2 * 0.95, y_pos),
            silindir_cap * 0.95, piston_yukseklik,
            linewidth=2,
            edgecolor=colors['piston_edge'],
            facecolor=colors['piston'],
            alpha=0.9,
            zorder=3
        )
        ax.add_patch(self.piston_patch)
        
        # Piston segmanları
        self.segman_patches = []
        for i in range(3):
            segman_y = y_pos + piston_yukseklik * (0.2 + i * 0.3)
            segman = patches.Rectangle(
                (cx - silindir_cap/2 * 0.98, segman_y),
                silindir_cap * 0.96,
                piston_yukseklik * 0.1,
                linewidth=1,
                edgecolor=colors['segment_edge'],
                facecolor=colors['segment'],
                zorder=4
            )
            ax.add_patch(segman)
            self.segman_patches.append(segman)
        
        # Piston etiketi
        self.piston_label = ax.text(cx, y_pos + piston_yukseklik/2, 'PİSTON',
                                   ha='center', va='center', fontsize=10, fontweight='bold',
                                   color='white', zorder=5)
        
        # Piston çubuğu
        cubuk_boy = silindir_cap * 0.5
        self.piston_cubugu = patches.Rectangle(
            (cx - silindir_cap * 0.05, y_pos + piston_yukseklik),
            silindir_cap * 0.1, cubuk_boy,
            linewidth=2,
            edgecolor=colors['segment_edge'],
            facecolor=colors['segment'],
            zorder=2
        )
        ax.add_patch(self.piston_cubugu)
        
        return {
            'piston': self.piston_patch,
            'segmanlar': self.segman_patches,
            'etiket': self.piston_label,
            'cubuk': self.piston_cubugu
        }
    
    def update_piston(self, y_pos, silindir_cap):
        """Piston konumunu günceller"""
        if self.piston_patch:
            piston_yukseklik = silindir_cap * 0.3
            self.piston_patch.set_y(y_pos)
            
            for i, segman in enumerate(self.segman_patches):
                segman.set_y(y_pos + piston_yukseklik * (0.2 + i * 0.3))
            
            if self.piston_label:
                self.piston_label.set_position((self.piston_patch.get_x() + self.piston_patch.get_width()/2,
                                              y_pos + piston_yukseklik/2))
            
            if self.piston_cubugu:
                self.piston_cubugu.set_y(y_pos + piston_yukseklik)

class KrankMekanizmasi:
    """Krank mekanizması çizer ve günceller"""
    
    def __init__(self):
        self.krank_mili = None
        self.krank_kolu = None
        self.krank_acisi_cizgisi = None
        self.krank_acisi_text = None
    
    def ciz_krank_mekanizmasi(self, ax, cx, cy, silindir_boy, strok_boy, piston_y_konum, 
                             silindir_cap, stroke_acisi, colors):
        """Krank mekanizmasını çizer"""
        krank_y = cy + silindir_boy + strok_boy * 0.3
        krank_cap = strok_boy * 0.1
        
        # Krank mili
        self.krank_mili = patches.Circle(
            (cx, krank_y),
            krank_cap,
            linewidth=2,
            edgecolor=colors['silindir_edge'],
            facecolor=colors['segment'],
            zorder=2
        )
        ax.add_patch(self.krank_mili)
        
        # Krank kolu
        self.krank_kolu, = ax.plot([cx, cx], 
                                  [piston_y_konum + silindir_cap * 0.3 + silindir_cap * 0.5, krank_y],
                                  'k-', linewidth=3, zorder=2)
        
        ax.text(cx, krank_y + krank_cap * 1.5, 'KRANK MİLİ',
               ha='center', va='bottom', fontsize=9, fontweight='bold',
               color=colors['silindir_edge'])
        
        # Krank çapı
        krank_radius = strok_boy / 2
        krank_cizgisi = Arc((cx, krank_y), krank_radius*2, krank_radius*2,
                           angle=0, theta1=0, theta2=360,
                           linewidth=1, color='gray', linestyle='--', zorder=1)
        ax.add_patch(krank_cizgisi)
        
        # Krank açısı
        angle_rad = np.radians(stroke_acisi)
        angle_x = cx + krank_radius * np.cos(angle_rad)
        angle_y = krank_y + krank_radius * np.sin(angle_rad)
        
        self.krank_acisi_cizgisi, = ax.plot([cx, angle_x], [krank_y, angle_y],
                                           'r-', linewidth=2, zorder=3)
        
        self.krank_acisi_text = ax.text(cx + krank_radius * 1.3, krank_y,
                                       f'{stroke_acisi:.0f}°',
                                       ha='center', va='center', fontsize=10,
                                       fontweight='bold', color='red')
        
        return {
            'mili': self.krank_mili,
            'kolu': self.krank_kolu,
            'acisi_cizgisi': self.krank_acisi_cizgisi,
            'acisi_text': self.krank_acisi_text
        }
    
    def update_krank(self, cx, cy, silindir_boy, strok_boy, piston_y_konum, 
                    silindir_cap, stroke_acisi):
        """Krank mekanizmasını günceller"""
        krank_y = cy + silindir_boy + strok_boy * 0.3
        krank_radius = strok_boy / 2
        
        if self.krank_kolu:
            self.krank_kolu.set_ydata([piston_y_konum + silindir_cap * 0.3 + silindir_cap * 0.5, krank_y])
        
        if self.krank_acisi_cizgisi:
            angle_rad = np.radians(stroke_acisi)
            angle_x = cx + krank_radius * np.cos(angle_rad)
            angle_y = krank_y + krank_radius * np.sin(angle_rad)
            
            self.krank_acisi_cizgisi.set_xdata([cx, angle_x])
            self.krank_acisi_cizgisi.set_ydata([krank_y, angle_y])
            
            if self.krank_acisi_text:
                self.krank_acisi_text.set_text(f'{stroke_acisi:.0f}°')
                self.krank_acisi_text.set_position((cx + krank_radius * 1.3, krank_y))
