import tkinter as tk
from tkinter import ttk, messagebox

class StokTakipUygulamasi:
    def __init__(self, root):
        self.root = root
        self.root.title("Stok Takip Programı v1.0")
        self.root.geometry("800x600")
        
        # Veri depolama
        self.urunler = {}
        
        # Arayüz bileşenleri
        self._arayuz_olustur()
        
    def _arayuz_olustur(self):
        # Ana çerçeve
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Ürün giriş alanı
        giris_frame = ttk.LabelFrame(main_frame, text="Yeni Ürün Ekle/Güncelle", padding="10")
        giris_frame.grid(row=0, column=0, sticky="ew", pady=5)
        
        ttk.Label(giris_frame, text="Ürün Adı:").grid(row=0, column=0, sticky="w")
        self.urun_adi = ttk.Entry(giris_frame, width=30)
        self.urun_adi.grid(row=0, column=1, padx=5)
        
        ttk.Label(giris_frame, text="Miktar:").grid(row=1, column=0, sticky="w")
        self.miktar = ttk.Entry(giris_frame, width=10)
        self.miktar.grid(row=1, column=1, padx=5, sticky="w")
        
        ttk.Label(giris_frame, text="Fiyat:").grid(row=2, column=0, sticky="w")
        self.fiyat = ttk.Entry(giris_frame, width=10)
        self.fiyat.grid(row=2, column=1, padx=5, sticky="w")
        
        btn_frame = ttk.Frame(giris_frame)
        btn_frame.grid(row=3, column=0, columnspan=2, pady=5)
        
        ttk.Button(btn_frame, text="Ekle", command=self.urun_ekle).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Güncelle", command=self.urun_guncelle).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Sil", command=self.urun_sil).pack(side=tk.LEFT, padx=5)
        
        # Arama alanı
        arama_frame = ttk.Frame(main_frame)
        arama_frame.grid(row=1, column=0, sticky="ew", pady=5)
        
        ttk.Label(arama_frame, text="Ara:").pack(side=tk.LEFT)
        self.arama_kutusu = ttk.Entry(arama_frame, width=30)
        self.arama_kutusu.pack(side=tk.LEFT, padx=5)
        ttk.Button(arama_frame, text="Bul", command=self.urun_ara).pack(side=tk.LEFT)
        
        # Liste alanı
        liste_frame = ttk.LabelFrame(main_frame, text="Stok Durumu", padding="10")
        liste_frame.grid(row=2, column=0, sticky="nsew", pady=5)
        
        self.tree = ttk.Treeview(liste_frame, columns=("Ad", "Miktar", "Fiyat"), show="headings")
        self.tree.heading("Ad", text="Ürün Adı")
        self.tree.heading("Miktar", text="Stok Miktarı")
        self.tree.heading("Fiyat", text="Birim Fiyatı")
        self.tree.column("Ad", width=300)
        self.tree.column("Miktar", width=100, anchor="center")
        self.tree.column("Fiyat", width=100, anchor="e")
        self.tree.pack(fill=tk.BOTH, expand=True)
        
        # Çift tıklama olayı
        self.tree.bind("<Double-1>", self.tabloya_tiklandi)
        
        # Veri yükle
        self._verileri_yukle()
    
    def _verileri_yukle(self):
        # Örnek veriler
        ornek_urunler = {
            "Bilgisayar": {"miktar": 15, "fiyat": 7500.00},
            "Telefon": {"miktar": 25, "fiyat": 5200.00},
            "Yazıcı": {"miktar": 8, "fiyat": 1800.50}
        }
        self.urunler = ornek_urunler.copy()
        self._listeyi_guncelle()
    
    def _listeyi_guncelle(self):
        self.tree.delete(*self.tree.get_children())
        for urun, detay in self.urunler.items():
            self.tree.insert("", "end", values=(urun, detay["miktar"], f"{detay['fiyat']:.2f} ₺"))
    
    def urun_ekle(self):
        urun = self.urun_adi.get().strip()
        if not urun:
            messagebox.showwarning("Uyarı", "Ürün adı boş olamaz!")
            return
            
        try:
            miktar = int(self.miktar.get())
            fiyat = float(self.fiyat.get())
        except ValueError:
            messagebox.showerror("Hata", "Miktar ve fiyat sayısal değer olmalı!")
            return
            
        self.urunler[urun] = {"miktar": miktar, "fiyat": fiyat}
        self._listeyi_guncelle()
        messagebox.showinfo("Başarılı", "Ürün başarıyla eklendi!")
        self._temizle()
    
    def urun_guncelle(self):
        urun = self.urun_adi.get().strip()
        if not urun:
            messagebox.showwarning("Uyarı", "Ürün adı boş olamaz!")
            return
            
        if urun not in self.urunler:
            messagebox.showerror("Hata", "Ürün bulunamadı!")
            return
            
        try:
            miktar = int(self.miktar.get())
            fiyat = float(self.fiyat.get())
        except ValueError:
            messagebox.showerror("Hata", "Miktar ve fiyat sayısal değer olmalı!")
            return
            
        self.urunler[urun]["miktar"] = miktar
        self.urunler[urun]["fiyat"] = fiyat
        self._listeyi_guncelle()
        messagebox.showinfo("Başarılı", "Ürün başarıyla güncellendi!")
        self._temizle()
    
    def urun_sil(self):
        urun = self.urun_adi.get().strip()
        if not urun:
            messagebox.showwarning("Uyarı", "Ürün adı boş olamaz!")
            return
            
        if urun not in self.urunler:
            messagebox.showerror("Hata", "Ürün bulunamadı!")
            return
            
        if messagebox.askyesno("Onay", f"{urun} ürününü silmek istediğinize emin misiniz?"):
            del self.urunler[urun]
            self._listeyi_guncelle()
            messagebox.showinfo("Başarılı", "Ürün başarıyla silindi!")
            self._temizle()
    
    def urun_ara(self):
        arama = self.arama_kutusu.get().lower().strip()
        if not arama:
            self._listeyi_guncelle()
            return
            
        bulunan = []
        for urun, detay in self.urunler.items():
            if arama in urun.lower():
                bulunan.append((urun, detay["miktar"], detay["fiyat"]))
        
        self.tree.delete(*self.tree.get_children())
        for item in bulunan:
            self.tree.insert("", "end", values=(item[0], item[1], f"{item[2]:.2f} ₺"))
    
    def tabloya_tiklandi(self, event):
        secili = self.tree.item(self.tree.selection())
        if secili['values']:
            self._temizle()
            self.urun_adi.insert(0, secili['values'][0])
            self.miktar.insert(0, secili['values'][1])
            self.fiyat.insert(0, secili['values'][2][:-2].strip())
    
    def _temizle(self):
        self.urun_adi.delete(0, tk.END)
        self.miktar.delete(0, tk.END)
        self.fiyat.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = StokTakipUygulamasi(root)
    root.mainloop()

class FiyatObserver:
    def __init__(self):
        self._observers = []
    
    def register(self, callback):
        self._observers.append(callback)
    
    def notify(self, urun_id, yeni_fiyat):
        for callback in self._observers:
            callback(urun_id, yeni_fiyat)

class UrunYonetimi:
    def __init__(self):
        self.fiyat_observer = FiyatObserver()
        self.urunler = {1: {"ad": "Ürün 1", "fiyat": 100}}
    
    def fiyat_guncelle(self, urun_id, yeni_fiyat):
        if urun_id in self.urunler:
            self.urunler[urun_id]["fiyat"] = yeni_fiyat
            self.fiyat_observer.notify(urun_id, yeni_fiyat)
            self._kod_guncelle(urun_id, yeni_fiyat)
    
    def _kod_guncelle(self, urun_id, yeni_fiyat):
        print(f"Kod güncellendi: Ürün {urun_id} için yeni fiyat {yeni_fiyat}")

# Kullanım
urun_yonetimi = UrunYonetimi()
urun_yonetimi.fiyat_guncelle(1, 150)
