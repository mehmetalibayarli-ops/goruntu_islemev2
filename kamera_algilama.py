from ultralytics import YOLO

model = YOLO("yolov8s.pt")
HEDEF_SINIFLAR = [4,14,67,33]
GUVEN_ESIGI = 0.25


def hedef_bul(frame):

    sonuclar = model(frame, classes=HEDEF_SINIFLAR,conf=GUVEN_ESIGI,verbose= False,imgsz=960,device="mps")

    en_buyuk_alan = 0
    secilen_hedef = None

    for sonuc in sonuclar:
        for kutu in sonuc.boxes:
            x1, y1, x2, y2 = map(int,kutu.xyxy[0])
            w = x2 - x1
            h = y2 - y1
            alan = w*h

            guven = float(kutu.conf[0])
            sinif_id = int(kutu.cls[0])
            sinif_adi = model.names[sinif_id].upper()

            if alan > en_buyuk_alan:
                en_buyuk_alan = alan
                hedef_x = (x1+x2)//2
                hedef_y = (y1 + y2)//2
                etiket = f"{sinif_adi} %{int(guven*100)}"
                secilen_hedef = (hedef_x, hedef_y, (x1,y1,w,h),etiket)

    if secilen_hedef is not None:
        return  secilen_hedef


    return  None,None,None,None
