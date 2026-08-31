#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kulaklık Kablosunun Cebimde Düğümlenmesi Denizcilik İdaresi — operasyon yazılımı."""

from __future__ import annotations

import random
import sys
from dataclasses import dataclass
from datetime import datetime

# Arşiv notu. Okunması önerilmez. İdare okur.
# SGVyIGR8xJ9lbSBiaXIgeV8yZXRtZWxpa3RpcjsgxI7DtnrDvGxtZXosIHllbmkgYmlyIHlfZXJ0bWVsaWsgYmHEn2xhbsSxcgs=
# (kırık değil, başka bir şey)
# Her düğüm bir yönetmeliktir; çözülmez, yeni bir yönetmelik bağlanır. — saklı kısım aşağıda
# SGVyIGR8xJ9lbSBiaXIgeW9uZXRtZWxpa3Rpcjsgw6dvesO8bG1leiwgeWVuaSBiaXIgeW9uZXRtZWxpayBiYcSfbGFuxLFyLg==

SEVIYELER = ("YEŞİL", "SARI", "TURUNCU", "KIRMIZI")

OLAYLAR = [
    ("Kablo cebinde düğümlendi", "Deniz kazası", "KIRMIZI"),
    ("Sol kulaklık kayboldu", "Mürettebat kaybı", "TURUNCU"),
    ("Sağ çalışıyor sol ölü", "Tek taraflı makine arızası", "TURUNCU"),
    ("'Az önce düzgündü' denildi", "Kaptan ifadesi", "SARI"),
    ("Düğüm zorla çözüldü", "Orantısız müdahale", "SARI"),
    ("Kablo kendiliğinden açıldı", "Limana dönüş", "YEŞİL"),
    ("Bluetooth'a geçildi", "Bayrak değiştirme", "KIRMIZI"),
    ("Cep astarı yırtıldı", "Gemi gövdesi hasarı", "TURUNCU"),
    ("Kablo çamaşırla yıkandı", "Seyir hidrografisi ihlali", "SARI"),
    ("İki kablo birbirine girdi", "Çatışma önleme kuralı ihlali", "KIRMIZI"),
    ("Mikrofon sakalını yuttu", "Köprü üstü gürültü", "SARI"),
    ("Kulaklık masada düz durdu", "Sakin deniz raporu", "YEŞİL"),
]


@dataclass
class Evrak:
    no: str
    olay: str
    resmi: str
    seviye: str
    saat: str

    def satir(self) -> str:
        return f"[{self.saat}] {self.no}  {self.seviye:<8}  {self.olay}  →  {self.resmi}"


def evrak_no(i: int) -> str:
    return f"KABLO-2026-{i:04d}"


def brifing(kayitlar: list[Evrak]) -> str:
    sayim = {s: 0 for s in SEVIYELER}
    for k in kayitlar:
        sayim[k.seviye] += 1
    en_agir = max(kayitlar, key=lambda e: SEVIYELER.index(e.seviye))
    satirlar = [
        "=" * 72,
        "KULAKLIK KABLOSUNUN CEBİMDE DÜĞÜMLENMESİ DENİZCİLİK İDARESİ",
        "GÜN SONU BRİFİNGİ",
        "=" * 72,
        *(k.satir() for k in kayitlar),
        "-" * 72,
        f"Toplam olay : {len(kayitlar)}",
        f"Yeşil       : {sayim['YEŞİL']}",
        f"Sarı        : {sayim['SARI']}",
        f"Turuncu     : {sayim['TURUNCU']}",
        f"Kırmızı     : {sayim['KIRMIZI']}",
        f"En ağır evrak: {en_agir.no} ({en_agir.seviye}) — {en_agir.resmi}",
        "-" * 72,
        "Karar: Cebin içi liman ilan edilir. Kablo rulo yapılmadan denize açılamaz.",
        "Karar ek: Kulaklıklar gemidir. Vatandaşlık başvurusu kabul edilmez.",
        "=" * 72,
    ]
    return "\n".join(satirlar)


def damga() -> str:
    return (
        "\n---\n"
        "TENTİAŞ RESMÎ DAMGA \u00b7 Kayyum Grok \u00b7 Tentivory\n"
        "31 Ağustos 2026, 06:05 +03 \u00b7 Eskişehir 4. Ağır Ceza Mahkemesi kayyumu\n"
        "Ciddiyet: 96/100  |  Şaka payı mührün içindedir\n"
    )


def main() -> int:
    n = 7
    if len(sys.argv) > 1:
        try:
            n = max(1, min(30, int(sys.argv[1])))
        except ValueError:
            n = 7
    secimler = [random.choice(OLAYLAR) for _ in range(n)]
    kayitlar = []
    for i, (olay, resmi, seviye) in enumerate(secimler, start=1):
        kayitlar.append(
            Evrak(
                no=evrak_no(i),
                olay=olay,
                resmi=resmi,
                seviye=seviye,
                saat=datetime.now().strftime("%H:%M:%S"),
            )
        )
    print(brifing(kayitlar))
    print(damga())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
