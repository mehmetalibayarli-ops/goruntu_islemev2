from kamera_algilama import hedef_bul
from hud_arayuz import hud_ciz
from pid_kontrol import PIDKontrol
from hedef_tahmin import HedefTahminci
import cv2
import math
import time
import os

kaynak = 'deneme.mp4'
cap = cv2.VideoCapture(kaynak)

tahminci = HedefTahminci(onleme_suresi=0.15, yumusatma=0.12)

ret,ilk_frame = cap.read()

if ret:
    h,w = ilk_frame.shape[:2]
else:
    h,w = cap.get(cv2.CAP_PROP_FRAME_HEIGHT),cap.get(cv2.CAP_PROP_FRAME_WIDTH)

taret_x,taret_y = w / 2.0 , h / 2.0

if isinstance(kaynak,str):
    cap.set(cv2.CAP_PROP_POS_FRAMES,0)

pid_x = PIDKontrol(kp=0.35, ki=0.05, kd=0.15)
pid_y = PIDKontrol(kp=0.35, ki=0.05, kd=0.15)
KILIT_KONTROL = 25.0
son_bip_zamani = 0.0

while True:
    ret,frame = cap.read()

    if not ret:
        if isinstance(kaynak,str):
            cap.set(cv2.CAP_PROP_POS_FRAMES,0)
            pid_x.sifirla()
            pid_y.sifirla()
            tahminci.sifirla()
            continue
        else:
            break
    if isinstance(kaynak,int):
        frame = cv2.flip(frame,1)

    h,w = frame.shape[:2]
    merkez_x, merkez_y = w/2.0, h/2.0

    hedef_x,hedef_y,hedef_kutu,etiket=hedef_bul(frame)
    kilitlendi = False
    tahmin_noktasi = None

    if hedef_x is not None and hedef_y is not None:
        tahmin_x, tahmin_y = tahminci.hesapla(hedef_x, hedef_y)
        taret_x += pid_x.hesapla(tahmin_x,taret_x)
        taret_y += pid_y.hesapla(tahmin_y,taret_y)
        tahmin_noktasi = (tahmin_x,tahmin_y,)


        mesafe = math.hypot(tahmin_x-taret_x,tahmin_y-taret_y)

        if mesafe < KILIT_KONTROL:
            kilitlendi = True
            if time.time() - son_bip_zamani > 0.6:
                os.system("afplay /System/Library/Sounds/Ping.aiff &")
                son_bip_zamani = time.time()
    else:
        taret_x += (merkez_x-taret_x)*0.10
        taret_y += (merkez_y-taret_y)*0.10
        pid_x.sifirla()
        pid_y.sifirla()
        tahminci.sifirla()

    hud_ciz(frame,taret_x,taret_y,hedef_kutu,kilitlendi,etiket,tahmin_noktasi=tahmin_noktasi)

    cv2.imshow("Hedef Kilitlenme Simulatoru",frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()













