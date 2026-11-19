class PIDKontrol:
    def __init__(self,kp,ki,kd):
        self.kp = kp
        self.ki = ki
        self.kd = kd

        self.onceki_hata=0
        self.toplam_hata=0

        self.ilk_adim = True

    def hesapla(self,hedef_konum,mevcut_konum):
        hata = hedef_konum - mevcut_konum

        if self.ilk_adim:
            self.onceki_hata = hata
            self.ilk_adim = False

        if abs(hata)<50:
            self.toplam_hata += hata
            self.toplam_hata = max(-200,min(200,self.toplam_hata))
        else:
            self.toplam_hata = 0.0

        hata_degisimi = hata - self.onceki_hata

        adim = (self.kp*hata) + (self.ki*self.toplam_hata) + (self.kd*hata_degisimi)

        self.onceki_hata = hata

        return  adim

    def sifirla(self):
        self.onceki_hata = 0.0
        self.toplam_hata = 0.0
        self.ilk_adim = True