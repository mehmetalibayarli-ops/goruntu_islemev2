# Hava Savunma Hedef Kilitlenme Simülatörü (AI Air Defense Target Tracking)

YOLOv8, OpenCV, PID Kontrol ve Kinematik Önleme Noktası (Lead Angle Prediction) kullanan modüler gerçek zamanlı hedef takip simülatörü.

## Mimari
- `kamera_algilama.py`: YOLOv8 (`device="mps"`) ile gerçek zamanlı hedef tespiti.
- `pid_kontrol.py`: Anti-windup ve D-Kick korumalı çift eksenli (X, Y) PID kontrolcü.
- `hedef_tahmin.py`: EMA hız filtresi ve ölü bölge (deadband) destekli önleme noktası hesaplayıcı.
- `hud_arayuz.py`: Askeri HUD nişangah, hedef kutusu ve önleme vektörü çizim katmanı.
- `video_uretici.py`: Sabit kadrajlı sentetik İHA test videosu üreteci.
- `main.py`: Ana kontrol ve simülasyon döngüsü.

## Kurulum ve Çalıştırma
```bash
pip install -r requirements.txt
python video_uretici.py  # Test videosunu üretir
python main.py           # Simülatörü başlatır