import time

class HedefTahminci:
    def __init__(self,onleme_suresi=0.25,yumusatma=0.3):
        self.onceki_x=None
        self.onceki_y=None
        self.onceki_zaman=None
        self.vx=0.0
        self.vy=0.0
        self.onleme_suresi=onleme_suresi
        self.yumusatma=yumusatma

    def hesapla(self,hedef_x,hedef_y):
        su_an=time.time()

        if self.onceki_x is None or self.onceki_y is None:
            self.onceki_x=hedef_x
            self.onceki_y=hedef_y
            self.onceki_zaman = su_an

            return  hedef_x,hedef_y

        dt = su_an - self.onceki_zaman

        if dt < 0.0001:
            return  (hedef_x + self.vx * self.onleme_suresi,
                     hedef_y + self.vy * self.onleme_suresi)

        anlik_vx = (hedef_x - self.onceki_x) / dt
        anlik_vy = (hedef_y - self.onceki_y) / dt

        if(abs(hedef_x-self.onceki_x)) < 2:
            anlik_vx = 0
        if(abs(hedef_y-self.onceki_y)) < 2:
            anlik_vy = 0

        self.vx = (self.yumusatma*anlik_vx) + ((1.0-self.yumusatma)*self.vx)
        self.vy = (self.yumusatma*anlik_vy) + ((1.0-self.yumusatma)*self.vy)

        tahmin_x =hedef_x + (self.vx * self.onleme_suresi)
        tahmin_y = hedef_y + (self.vy * self.onleme_suresi)

        self.onceki_x = hedef_x
        self.onceki_y = hedef_y
        self.onceki_zaman = su_an

        return tahmin_x,tahmin_y


    def sifirla(self):
        self.onceki_x = None
        self.onceki_y = None
        self.onceki_zaman = None
        self.vx = 0.0
        self.vy = 0.0