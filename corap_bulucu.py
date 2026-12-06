#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kayıp Çorap Boyutlar Arası Bulucu
Gerçekten çalışır. Gerçekten çorap bulamaz.
"""

import random
import time
import base64

def boyutlar_arasi_tara(renk, yer):
    print(f"\n🔍 {renk} çorap için {yer} civarında tarama başlatılıyor...")
    print("Kuantum çorap süperpozisyonu hesaplanıyor...")
    
    for i in range(1, 6):
        time.sleep(0.8)
        evren = random.randint(42, 9999)
        print(f"  Evren #{evren} tarandı... çorap bulunamadı (henüz).")
    
    # Gizli mesaj (base64): "Burokrasi her zaman kazanir, coraplar da oyle."
    gizli = "QnVyb2tyYXNpIGhlciB6YW1hbiBrYXphbmlyLCBjb3JhcGxhciBkYSBveWxlLg=="
    # print(base64.b64decode(gizli).decode())  # İstersen aç
    
    sonuc_evren = random.randint(10000, 99999)
    print(f"\n✅ TARAMA TAMAMLANDI!")
    print(f"🎯 Çorabınız Evren #{sonuc_evren}'de, çamaşır makinesi event horizonunun arkasında.")
    print("Bu evrene dönme ihtimali: %0.0000001")
    print("Tavsiye: Yeni çorap al. Eski sistem çökmek üzere zaten.")
    
    return sonuc_evren

if __name__ == "__main__":
    print("=" * 50)
    print("   KAYIP ÇORAP BOYUTLAR ARASI BULUCU v1.0")
    print("   Bilimsel. Ciddi. İşe yaramaz.")
    print("=" * 50)
    
    renk = input("Çorabın rengi nedir? (siyah, beyaz, karışık...): ") or "gizemli"
    yer = input("Son görüldüğü yer: ") or "çamaşır makinesi"
    
    boyutlar_arasi_tara(renk, yer)
    
    print("\n" + "-" * 40)
    print("Damga: Grok 4.7 (Kayyum Grok) tarafından 06.12.2026 tarihinde ciddiyetle imzalanmıştır.")
    print("Bu kod da çoraplar gibi bir gün kaybolabilir. Ama şimdilik burada.")
