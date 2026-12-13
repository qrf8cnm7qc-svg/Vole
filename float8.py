def parcala(bayt):
    isaret = bayt>>7
    us = ((bayt>>4)&0b0111) - 4
    mantis = bayt & 0b00001111
    return isaret, us, mantis

def coz(bayt):
    isaret, us, mantis = parcala(bayt)
    deger = (mantis / 16) * (2 ** us)
    return -deger if isaret == 1 and mantis != 0 else deger

def topla(bayt1, bayt2):
    isaret1, us1, mantis1 = parcala(bayt1)
    isaret2, us2, mantis2 = parcala(bayt2)
    
    if isaret1 == 1:
        mantis1 = -mantis1
        
    if isaret2 == 1:
        mantis2 = -mantis2
        
    if us1 > us2:
        mantis1 = mantis1 << (us1 - us2)
        
    elif us2 > us1:
        mantis2 = mantis2 << (us2 - us1)
        
    toplam_mantis = mantis1 + mantis2
    
    ortak_us = min(us1, us2)
    
    if toplam_mantis == 0:
        return 0
        
    sonuc_isaret = 0
    
    
    if toplam_mantis < 0:
        sonuc_isaret = 1    
    
    toplam_mantis = abs(toplam_mantis)
    
    while toplam_mantis > 15:
        toplam_mantis = toplam_mantis >> 1
        ortak_us = ortak_us + 1
    
    while toplam_mantis < 8:
        toplam_mantis = toplam_mantis << 1
        ortak_us -= 1
        
    if ortak_us < -4:
        return 0
      
    if ortak_us > 3:
        raise OverflowError("FLOAT OVERFLOW")
        
    return (sonuc_isaret << 7) | ((ortak_us + 4) << 4) | toplam_mantis





