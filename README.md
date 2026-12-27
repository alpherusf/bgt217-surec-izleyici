# Linux Yüksek CPU Süreç İzleyici (BGT 217 - Konu 24)

**Öğrenci No:** 250401044  
**Konu:** Yüksek CPU tüketen Linux süreçlerinin tespiti ve yapılandırılmış JSON raporlaması

## Özellikler
- **Dinamik Eşik Kontrolü:** `%44.0` ve üzeri CPU tüketen süreçleri `ps aux --sort=-%cpu` ile her 5 saniyede bir tarar.
- **Çoklu Çekirdek Normalizasyonu:** `lscpu` üzerinden mantıksal thread sayısını okuyarak tek çekirdek yüzdesini sistem geneline (`total_system_cpu_percent`) oranlar.
- **False Positive Filtreleme:** Aracın kendi Python sürecini ve `ps aux` tarama komutunu hariç tutarak yanlış pozitif alarmları önler.
- **Risk Sınıflandırması:** Her bulgu için `Low`, `Medium`, `High`, `Critical` seviyelerinde `severity` ve aksiyon `öneri` alanı üretir.
- **Yekpare Raporlama:** İzleme `Ctrl+C` ile durdurulduğunda tüm oturumun özetini ve bulgularını tek bir `250401044_24_cikti.json` dosyasına kaydeder.

## Kullanım
```bash
python3 250401044_24.py
