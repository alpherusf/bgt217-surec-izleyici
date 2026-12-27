import subprocess, json, time
from datetime import datetime

esik = 44.0
dosya = "250401044_24_cikti.json"

def cpu_sayisi():
    try:
        out = subprocess.run(["lscpu"], capture_output=True, text=True, check=True, timeout=5).stdout
        for s in out.splitlines():
            if s.startswith("CPU(s):"): return int(s.split(":")[1].strip())
    except Exception: pass
    return 1

def seviye_bul(cpu, cmd):
    if cpu >= 85: return "Critical", f"PID incelenmeli, yetkisizse kapatilmali ({cmd})."
    if cpu >= 70: return "High", f"Kullanici ve ag baglantilari kontrol edilmeli ({cmd})."
    if cpu >= 55: return "Medium", f"Planli islem olup olmadigi dogrulanmali ({cmd})."
    return "Low", f"Anlik sicrama ihtimaline karsi izlenmeli ({cmd})."

thread = cpu_sayisi()
baslangic = datetime.now()
tarama_sayisi = 0
tum_bulgular = []

print(f"Izleme basladi | Esik: %{esik} ve ustu | Thread: {thread} | Cikmak icin Ctrl+C\n")

try:
    while True:
        satirlar = subprocess.run(["ps", "aux", "--sort=-%cpu"], capture_output=True, text=True, check=True, timeout=5).stdout.splitlines()
        tarama_sayisi += 1
        anlik_zaman = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        baslik = satirlar[0]
        anlik_satirlar = []

        for s in satirlar[1:]:
            p = s.split(None, 10)
            if len(p) < 11: continue
            if "ps aux --sort=-%cpu" in p[10] or "250401044_24.py" in p[10]: continue
            cpu = float(p[2])
            if cpu >= esik:
                anlik_satirlar.append(s)
                sev, oneri = seviye_bul(cpu, p[10])
                tum_bulgular.append({
                    "tespit_zamani": anlik_zaman,
                    "user": p[0], "pid": int(p[1]), "cpu_percent": cpu,
                    "total_system_cpu_percent": round(cpu / thread, 2),
                    "mem_percent": float(p[3]), "vsz": int(p[4]), "rss": int(p[5]),
                    "tty": p[6], "stat": p[7], "start": p[8], "time": p[9],
                    "command": p[10], "severity": sev, "öneri": oneri
                })

        if anlik_satirlar:
            print(f"=== TARAMA #{tarama_sayisi} | {anlik_zaman} ===")
            print(baslik)
            for s in anlik_satirlar:
                print(s)
            print()

        time.sleep(5)
except KeyboardInterrupt:
    print("\nIzleme durduruldu.")
finally:
    if tum_bulgular:
        bitis = datetime.now()
        rapor = {
            "ogrenci_no": "250401044",
            "konu_no": 24,
            "baslangic_zamani": baslangic.strftime("%d-%m-%Y %H:%M:%S"),
            "bitis_zamani": bitis.strftime("%d-%m-%Y %H:%M:%S"),
            "izleme_suresi_saniye": int((bitis - baslangic).total_seconds()),
            "toplam_tarama_sayisi": tarama_sayisi,
            "cpu_esik_degeri": esik,
            "mantiksal_thread": thread,
            "toplam_bulgu_sayisi": len(tum_bulgular),
            "bulgular": tum_bulgular
        }
        with open(dosya, "w", encoding="utf-8") as f:
            json.dump(rapor, f, ensure_ascii=False, indent=4)
        print(f"Rapor kaydedildi: {dosya} ({tarama_sayisi} tarama, {len(tum_bulgular)} bulgu)")
    else:
        print(f"Esik (%{esik}) ve ustu surec tespit edilmedigi icin rapor olusturulmadi.")