def ters_cevir(opcode, r, s, t, xy): #disassembler, makine kodunu okunabilir hale çevirme aşaması
    if opcode == 1:
        return f"LOAD R{r:X} <- [{xy:02X}]"
    if opcode == 2:
        return f"LOAD R{r:X} <- {xy:02X}"
    if opcode == 3:
        return f"STORE [{xy:02X}] <- R{r:X}"
    if opcode == 4:
        return f"MOVE R{t:X} <- R{s:X}"
    if opcode == 5:
        return f"ADD R{r:X} <- R{s:X} + R{t:X}"
    if opcode == 6:
        return f"ADD R{r:X} <- R{s:X} + R{t:X}"
    if opcode == 7:
        return f"OR R{r:X} <- R{s:X} | R{t:X}"
    if opcode == 8:
        return f"AND R{r:X} <- R{s:X} & R{t:X}"
    if opcode == 9:
        return f"XOR R{r:X} <- R{s:X} ^ R{t:X}"
    if opcode == 10:
        return f"ROTATE R{r:X} by {t:X}"
    if opcode == 11:
        if r == 0:
            return f"JUMP {xy:02X}"
        return f"JUMP {xy:02X} if R{r:X} = R0"
    if opcode == 12:
        return "HALT"
    if opcode == 13:
        return f"LOAD R{r:X} <- [R{t:X}]"
    if opcode == 14:
        return f"STORE [R{t:X}] <- R{r:X}"
    if opcode == 15:
        if t == 0:
            return f"OUT R{r:X} as hex"
        if t == 1:
            return f"OUT R{r:X} as signed"
        if t == 2:
            return f"OUT R{r:X} as ASCII"
        if t == 3:
            return f"OUT R{r:X} as float"
    return "?"

def calistir(kutular):

    yazmaclar = [0] * 16
    pc = 0
    adim = 0
    kutular = [0] * 256 ##sayıları 16lık yazdırır, bunlar adresler
    program = [0x10, 0x80,
            0x21, 0x05,
            0x31, 0x80,
            0x40, 0x02,
            0x53, 0x01,
            0x64, 0x01,
            0x75, 0x01,
            0x86, 0x01,
            0x97, 0x01,
            0xA0, 0X03,
            0x40, 0x08,
            0xB8, 0x1A,
            0x29, 0x63,
            0xDA, 0x01,
            0x2B, 0x85,  # RB yazmacina 85 adresini yukle
            0xE3, 0x0B,  # R3 degerini (2F) adresi RB'de olan kutuya (kutular[0x85]) yaz
            0xF3, 0x00,  # R3'u hex yazdir -> 2F
            0xF3, 0x01,  # R3'u isaretli onluk yazdir -> 47
            0xF3, 0x02,  # R3'u ASCII yazdir -> /
            0xF3, 0x03,  # R3'u kayan noktali yazdir -> 0.234375 
            
            #overflow testleri
            0x20, 0x7F,   # R0 = 7F
            0x21, 0x01,   # R1 = 01
            0x52, 0x01,   # R2 = R0 + R1
            0x20, 0x80,   # R0 = 80
            0x52, 0x00,   # R2 = R0 + R0
            0x20, 0xFF,   # R0 = FF
            0x21, 0x01,   # R1 = 01
            0x52, 0x01,   # R2 = R0 + R1
            0xC0, 0x00
            ]
    kutular[0:len(program)] = program 
    kutular[0x80] = 0x2A
    kutular[0x81] = 0x3A
    kutular[0x82] = 0x4A

    durum = "" #bu durma sebebini tutucak
    cikti = [] #bu trace ve final state aşamalarını ayırmayı sağlayacak, sonuçları direkt  yazdırmak yerine listede toplayıp en son listeyi yazdırıcaz
    iz = [] #izleme satırlarının listesi, program bitince sırası ile yazdırıcaz
    while adim < 1000:
        etki = "" #her trace satırında neyin değiştiğini en sağ kısımda göstericek (EFFECT)
        pc_eski = pc
        ir = kutular[pc] * 256 + kutular[(pc+1) & 0xFF] ##sayılar 16lık olduğundan ilk sayının yanına 2 basamak açmak için 256 ile çarpar (20 * 100 yapmak gibi, 0x7 * 16 = 70, 0x7 * 256 = 700 )
        pc = (pc + 2) & 0xFF #256 olursa index error verir oyüzden maskeledik
        adim = adim + 1

        opcode = ir >> 12
        r = (ir >> 8) & 0x0F #ir >> 8 ile baştaki iki basamak (21) alındı, 2 (0010) ile 0000 arasında & yapıldı, 1 (0001) ile F (1111) arasında & yapıldı, sonuç 0000 ve 0001 oldu yani 2 basamaktan birini atıp 2.yi aldık 
        xy = ir & 0xFF #16lık kodda XY adresini yani son 2 rakamı beraber alır
        s = (ir >> 4) & 0x0F #16lık kodda 3. rakamı alır
        t = ir & 0x0F #16lık kodda son rakamı alır

        metin = (ters_cevir(opcode, r, s, t, xy))

        if opcode == 0:
            durum = f"INVALID INSTRUCTION at PC={pc_eski:02X}"
            break

        elif opcode == 1:
            yazmaclar[r] = kutular[xy]
            etki = f"R{r:X}={kutular[xy]:02X}"
            
        elif opcode == 2:
            yazmaclar[r] = xy
            etki = f"R{r:X}={yazmaclar[r]:02X}"

        elif opcode == 3:
            kutular[xy] = yazmaclar[r] 
            etki = f"[{xy:02X}]={kutular[xy]:02X}"

        elif opcode == 4:
            yazmaclar[t] = yazmaclar[s]
            etki = f"R{t:X}={yazmaclar[s]:02X}"

        elif opcode == 5:
            a = yazmaclar[s]
            b = yazmaclar[t]
            sonuc = (a + b) & 0xFF #0xFF ile AND yapmanın sebebi taşma olmamasını sağlamak
            yazmaclar[r] = sonuc 
            etki = f"R{r:X}={sonuc:02X}"
            if a < 128 and b < 128 and sonuc >= 128:
                etki = etki + " OVERFLOW"
            if a >= 128 and b >= 128 and sonuc < 128:
                etki = etki + " OVERFLOW"

        elif opcode == 6:
            pass #eklenicek

        elif opcode == 7: 
            yazmaclar[r] = (yazmaclar[s] | yazmaclar[t])
            etki = f"R{r:X}={yazmaclar[r]:02X}"

        elif opcode == 8:
            yazmaclar[r] = (yazmaclar[s] & yazmaclar[t]) #42 & 5 yapıyor yani 0010 1010 & 0000 0101 = cevabı 0000 0000
            etki = f"R{r:X}={yazmaclar[r]:02X}"

        elif opcode == 9:
            yazmaclar[r] = (yazmaclar[s] ^ yazmaclar[t])
            etki = f"R{r:X}={yazmaclar[r]:02X}"

        elif opcode == 10:
            sayac = 0
            while sayac < t:
                dusen = yazmaclar[r] & 1 #en sağdaki 1 biti saklar. 1 = 0001 olduğu için böyle oluyor
                kayan = yazmaclar[r] >> 1 #bir bit sağa kaydırdık
                yazmaclar[r] = kayan | (dusen << 7) #OR yaptık çünkü OR = birinde 1 varsa 1 der yani aldığımız 1leri yerine koymayı sağlar
                sayac = sayac + 1
            etki = f"R{r:X}={yazmaclar[r]:02X}"

        elif opcode == 11:
            if yazmaclar[r] == yazmaclar[0]:
                pc = xy
                etki = f"PC={xy:02X}"
            
        elif opcode == 12:
            durum = f"HALT at PC={pc_eski:02X}" #burası sonradan FINAL STATE'e gidicek
            iz.append(f"  {adim:4} {pc_eski:02X} {ir:04X} {metin:<22}".rstrip())
            break

        elif opcode == 13: #D komutu: t yazmacındaki sayıyı adres kabul edip o kutudaki veriyi r yazmacına yükler
            yazmaclar[r] = kutular[yazmaclar[t]]
            etki = f"R{r:X}={yazmaclar[r]:02X}"

        elif opcode == 14: #E komutu: D'nin tersi, t yazmacındaki sayıyı adres kabul edip o kutuya r'yi yazar
            kutular[yazmaclar[t]] = yazmaclar[r]
            etki = f"[{yazmaclar[t]:02X}]={yazmaclar[r]:02X}"

        elif opcode == 15: #F komutu: son rakam olan t'ye göre r yazmacını 4 farklı şekilde ekrana basar
            deger = yazmaclar[r]
            if t == 0: #0sa 2 haneli 16'lık yazdırır
                cikti.append(f"{deger:02X}")
            elif t == 1: #1se işaretli onluk yazar. 128 ve büyükse en soldaki bit 1'dir yani eksidir, 256 çıkarınca eksili halini buluyoruz
                cikti.append(deger - 256 if deger >= 128 else deger)
            elif t == 2: #2 ise ASCII tablosundaki harf/sembol karşılığını basar (47 = / gibi)
                cikti.append(chr(deger))
            elif t == 3: #3se 8 bitlik kayan noktalı sayıya çevirir
                isaret = -1 if (deger >> 7) else 1 #7 bit sağa kaydırınca en soldaki işaret biti kalır; 1 ise -1, 0 ise +1
                us = ((deger >> 4) & 7) - 4 #4 bit kaydırıp 7 (0111) ile & yaparak ortadaki 3 bitlik üssü aldık, excess-4 olduğu için 4 çıkardık
                mantis = (deger & 15) / 16 #15 (0000 1111) ile & yaparak en sağdaki 4 bitlik mantisi aldık, taban noktası en solda olduğu için 16'ya böldük
                cikti.append(0.0 if mantis == 0 else isaret * mantis * (2 ** us)) #mantis 0 ise -0.0 çıkmasın diye direkt 0.0 basar, değilse formülle hesaplar
            if t in (0, 1, 2, 3):
                etki = f"output: {cikti[-1]}" #cikti[-1] = cikti listesindeki en son elemanı (yeni eklenen elemanı) getir

        iz.append(f"  {adim:4} {pc_eski:02X} {ir:04X} {metin:<22}{etki}".rstrip()) #bir trace satırı oluşturup iz listesine ekliyor
        # metin:<22 ile etkiyi yazdırmadan önce toplam karakter sayısını 22 yapıp etki kısmının hepsinin hizada olmasını sağlıyoruz, .rstrip ile de sağda arta kalan boşlukları temizliyoruz

    else:
        durum = "STEP LIMIT REACHED"

    for satir in cikti:
        print(satir)

    for satir in iz: print(satir)
    print(durum)
    print(yazmaclar)
    print(kutular[0x81])

calistir([])