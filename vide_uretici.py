import cv2
import numpy as np
import math

# Sahne ve Video Sabitleri
GENISLIK, YUKSEKLIK = 1280, 720
FPS = 30
SURE_SN = 20
TOPLAM_KARE = FPS * SURE_SN
CIKTI_DOSYASI = "sentetik_iha.mp4"


def gokyuzu_olustur(genislik, yukseklik):
    """Dikey renk geçişli gökyüzü ve sabit referans bulutları üretir."""
    gokyuzu = np.zeros((yukseklik, genislik, 3), dtype=np.uint8)

    # Üstten alta doğru gerçekçi atmosferik mavi geçişi (BGR)
    for y in range(yukseklik):
        oran = y / yukseklik
        b = int(215 + 30 * oran)
        g = int(155 + 55 * oran)
        r = int(85 + 75 * oran)
        gokyuzu[y, :] = (b, g, r)

    # Hızı ve önleme vektörünü gözle takip edebilmek için sabit bulut kümeleri
    bulutlar = [
        (240, 160, 55), (290, 150, 70), (345, 165, 50),
        (780, 210, 60), (835, 195, 80), (900, 215, 55),
        (520, 540, 50), (575, 525, 65), (625, 545, 45),
        (1060, 480, 55), (1115, 470, 70), (1165, 485, 50),
    ]
    for bx, by, yaricap in bulutlar:
        cv2.circle(gokyuzu, (bx, by), yaricap, (242, 245, 248), -1)

    # Bulut kenarlarını yumuşat
    gokyuzu = cv2.GaussianBlur(gokyuzu, (15, 15), 0)
    return gokyuzu


def noktayi_dondur(noktalar, cx, cy, aci_rad, olcek=1.0):
    """İHA poligon noktalarını uçuş açısına göre döndürür ve ölçekler."""
    cos_a = math.cos(aci_rad)
    sin_a = math.sin(aci_rad)
    donmus = []
    for x, y in noktalar:
        x_s = x * olcek
        y_s = y * olcek
        rx = cx + (x_s * cos_a - y_s * sin_a)
        ry = cy + (x_s * sin_a + y_s * cos_a)
        donmus.append([int(rx), int(ry)])
    return np.array(donmus, dtype=np.int32)


def iha_ciz(frame, cx, cy, aci_rad=0.0, olcek=1.0):
    """YOLOv8'in airplane sınıfını tetikleyecek sabit kanatlı İHA/Jet silüeti çizer."""
    # Merkez (0, 0) kabul edilerek tanımlanmış aerodinamik uçak parçaları
    govde = [
        (68, 0), (42, -7), (-52, -8), (-66, 0), (-52, 8), (42, 7)
    ]
    ana_kanatlar = [
        (14, 0), (-18, -64), (-32, -64), (-14, 0), (-32, 64), (-18, 64)
    ]
    kuyruk_yatay = [
        (-44, 0), (-60, -24), (-68, -24), (-58, 0), (-68, 24), (-60, 24)
    ]
    kokpit = [
        (36, 0), (22, -4), (8, -4), (14, 0), (8, 4), (22, 4)
    ]

    renk_govde = (38, 42, 48)      # Koyu antrasit gövde
    renk_kanat = (52, 56, 64)      # Hafif ton farkıyla derinlik
    renk_kokpit = (120, 145, 165)  # Kanopi yansıması

    cv2.fillPoly(frame, [noktayi_dondur(ana_kanatlar, cx, cy, aci_rad, olcek)], renk_kanat, cv2.LINE_AA)
    cv2.fillPoly(frame, [noktayi_dondur(kuyruk_yatay, cx, cy, aci_rad, olcek)], renk_kanat, cv2.LINE_AA)
    cv2.fillPoly(frame, [noktayi_dondur(govde, cx, cy, aci_rad, olcek)], renk_govde, cv2.LINE_AA)
    cv2.fillPoly(frame, [noktayi_dondur(kokpit, cx, cy, aci_rad, olcek)], renk_kokpit, cv2.LINE_AA)


def video_uret():
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter(CIKTI_DOSYASI, fourcc, FPS, (GENISLIK, YUKSEKLIK))

    gokyuzu = gokyuzu_olustur(GENISLIK, YUKSEKLIK)

    onceki_x, onceki_y = None, None

    for kare in range(TOPLAM_KARE):
        t = kare / FPS
        frame = gokyuzu.copy()

        # 1. Yatay geçiş (soldan sağa sabit hızda tarama)
        cx = ((t * 145.0) % (GENISLIK + 220)) - 110

        # 2. Dikey kaçış manevrası (çift frekanslı sinüs dalgası)
        cy = (YUKSEKLIK / 2.0) + 150.0 * math.sin(t * 1.3) + 40.0 * math.cos(t * 2.7)

        # 3. Perspektif uzaklık değişimi (yaklaşıp uzaklaşma simülasyonu)
        olcek = 0.85 + 0.25 * math.sin(t * 0.9)

        # Uçağın burnunu hareket vektörüne (dx, dy) hizala
        if onceki_x is not None and cx > onceki_x:
            aci_rad = math.atan2(cy - onceki_y, cx - onceki_x)
        else:
            aci_rad = 0.0

        onceki_x, onceki_y = cx, cy

        iha_ciz(frame, cx, cy, aci_rad=aci_rad, olcek=olcek)
        out.write(frame)

    out.release()
    print(f"'{CIKTI_DOSYASI}' basariyla olusturuldu ({GENISLIK}x{YUKSEKLIK}, {FPS} FPS, {SURE_SN} sn).")


if __name__ == "__main__":
    video_uret()