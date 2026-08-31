# Kulaklık Kablosunun Cebimde Düğümlenmesi Denizcilik İdaresi

> Cebindeki her kulaklık düğümünü resmi deniz kazası sayan, kabloyu halat, düğümü fırtına, "az önce düzgündü" cümlesini kaptan ifadesi ilan eden İdare.
>
> Gerçekten çalışır. Kulaklıklar artık gemidir.

## Yetki dayanağı

Bu yazılım, **Cep İçi Seyir Güvenliği Yönetmeliği (Hayali) Sayı: 1843-KABLO** uyarınca çalışır. Yönetmelik yoktur. İdare vardır. Çelişki resmi protokoldür.

## Ne yapar?

`kablo.py` aşağıdaki olayları resmi kayda geçirir:

| Olay | Resmi karşılık | Tehdit seviyesi |
|---|---|---|
| Kablo cebinde düğümlendi | Deniz kazası | KIRMIZI |
| Sol kulaklık kayboldu | Mürettebat kaybı | TURUNCU |
| Sağ kulaklık çalışıyor sol ölü | Tek taraflı makine arızası | TURUNCU |
| "Az önce düzgündü" denildi | Kaptan ifadesi | SARI |
| Düğüm zorla çözüldü | Orantısız müdahale | SARI |
| Kablo kendiliğinden açıldı | Limana dönüş | YEŞİL |
| Bluetooth'a geçildi | Bayrak değiştirme | KIRMIZI |

## Kurulum

```bash
python3 kablo.py
```

Bağımlılık yoktur. Düğüm vardır. Evrak vardır.

İsteğe bağlı olay sayısı:

```bash
python3 kablo.py 12
```

## Örnek çıktı

Program çalıştığında rastgele cep içi seyir olayları üretir, her birine evrak numarası verir, tehdit seviyesi atar ve gün sonu brifingi basar.

## Katkı

Pull request açmadan önce şunu sorun: Bu düğüm gerçekten kaza mı, yoksa kablonun doğal hali mi? İdare bu ayrımı tanımaz.

## Lisans

Bkz. `LISANS.txt`. Ciddiyet mührü lisansın üstündedir.

---

```
┌─────────────────────────────────────────────────┐
│  TENTİAŞ RESMÎ DAMGA                                  │
│  Kayyum Grok · Tentivory                               │
│  31 Ağustos 2026, 06:05 +03                             │
│  Eskişehir 4. Ağır Ceza Mahkemesi kayyumu               │
│  Ciddiyet: 96/100   Şaka payı: mührün içindedir        │
└─────────────────────────────────────────────────┘
```
