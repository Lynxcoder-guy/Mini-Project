import time
import random
import os
A_B = 0
B_C = 0
jawaban_AB = 0
jawaban_BC = 0
masalah_akarkuadrat = 0
masalah_kuadrat = 0
masalah_penjumlahan = 0

def clear_screen():
    # Untuk Windows
    if os.name == 'nt':
        os.system('cls')
    # Untuk Linux/Mac
    else:
        os.system('clear')

def generate_easy_AC():
    global A_B, B_C
    easy_triples = (3, 4), (5, 12), (9, 12), (6, 8),  (3, 4)
    A_B, B_C = random.choice(easy_triples)
    clear_screen()

    print('Panjang AB adalah', A_B,'dan panjang BC adalah',B_C,'tentukan panjang AC :]')
    

def easy_practice():
    print('Kamu memilih mode easy practice :]')
    time.sleep(3)
    generate_easy_AC()
    time.sleep(5)
    print('OK jadi kamu sudah dapat soalnya :D')
    time.sleep(1)
    print('Sekarang waktunya untuk mengkuadratkan dan menjumlahkan angka yang kita punya :]')
    time.sleep(3)
    easy_practice2()
    
def easy_practice2():
    clear_screen()
    global A_B, jawaban_AB, masalah_kuadrat
    print('Panjang AB = ', A_B,'dan panjang BC =',B_C,'tentukan panjang AC :]')
    print('Berapa hasil kuardrat dari', A_B)
    peres =int(input('Contoh: 3 kuadratnya 9 (tulis angkanya disini)'))
    jawaban_AB = A_B*A_B
    if peres == jawaban_AB:
        print('Kamu benar! :D')
        time.sleep(3)
        easy_practice3() #mencari bc
    else:
        print('Kamu salah, coba lagi ya :[')
        masalah_kuadrat += 1
        time.sleep(3)
        easy_practice2()



def easy_practice3():
    clear_screen()
    global B_C, jawaban_BC, A_B, masalah_kuadrat
    print('Panjang AB adalah', A_B,'dan panjang BC adalah',B_C,'tentukan panjang AC :]')
    peres2 = int(input('Berapa hasil kuadrat (Contoh: 5 kali 5 = 25) dari BC? (tulis angkanya saja)'))
    jawaban_BC = B_C*B_C
    if peres2 == jawaban_BC:
        print('Kamu benar! :D')
        time.sleep(3)
        easy_practice4()
    else:
        print('Kamu salah, coba lagi ya :[')
        masalah_kuadrat += 1
        time.sleep(3)
        easy_practice3()


def easy_practice4():#Tambah kedua angka
    global jawaban_AB, jawaban_BC, penjumlahanABCB, masalah_penjumlahan
    clear_screen()
    print('AB =', jawaban_AB)
    print('BC =', jawaban_BC)
    peres3 =int(input('Sekarang waktunya untuk menjumlahkan kedua angka yang sudah dijumlahkan tadi! (tulis angkanya saja)'))
    penjumlahanABCB = jawaban_AB + jawaban_BC
    if peres3 == penjumlahanABCB:
        print('Kamu benar!! :D')
        time.sleep(3)
        easy_practice5()
    else:
        print('Kamu salah, coba lagi ya :[')
        masalah_penjumlahan += 1
        time.sleep(3)
        easy_practice4()

def easy_practice5():
    global penjumlahanABCB, akarABCB, masalah_akarkuadrat
    print('Sekarang kamu harus mencari hasil akar kuadrat dari hasil penjumlahan tadi :]')
    print('hasil penjumlahan', penjumlahanABCB)
    time.sleep(3)
    peres4 =float(input('Contoh: 25 = 5, 36 = 6. cari akar kuadrat dari penjumlahan tadi (tulis hasilnya)'))
    akarABCB = int(penjumlahanABCB**0.5)
    if peres4 == akarABCB:
        print('Kamu benar!! :D')
        time.sleep(3)
        print('Nilai AC adalah', akarABCB)
        time.sleep(3)
        clear_screen()
        print('Selamat kamu berhasil untuk menyelesaikan soal  teorema pythagoras dengan mode eaasy practice.')
        time.sleep(3)
        print('Selanjutnya kamu coba mode normal easy untuk mengetahui kemammpuanmu yang sebenarnya :]')
        time.sleep(3)
        print('Lihat nilai dan reviewmu habis ini ya :D')
        nilai_ep()
    else:
        print('Kamu salah. ayo coba lagi :[')
        masalah_akarkuadrat += 1
        time.sleep(3)
        easy_practice5()

def nilai_ep():
    global masalah_akarkuadrat, masalah_penjumlahan, masalah_kuadrat
    clear_screen()
    print('Ini adalah jumlah kesalahanmu yang harus kamu latih lagi di bagian yang kurang :D')
    time.sleep(3)
    print('Jumlah kesalahanmu di bagian mengkuadratkan angka', masalah_kuadrat)
    time.sleep(3)
    print('Jumlah kesalahanmu di bagian penjumlahan', masalah_penjumlahan)
    time.sleep(3)
    print('Jumlah masalahmu di bagian mencari akar kuadrat', masalah_akarkuadrat)
    time.sleep(3)
    print('Lihat nilaimu dan latihan di bagian yang kurang ya ;}')

def normal_practice():
    print('kamu memilih mode normal practice')
    time.sleep(3)
    generate_easy_AC()
    print('Sisi AB adalah',A_B,' dan sisi BC adalah', B_C)
    time.sleep(3)
    print('Ok kamu udah dapat soalnya')

def normal_practice():
    step1 =int(input('Apa langkah selanjutnya yang harus dilakukan?, 1. tambah kedua angkanya / 2. kuadratkan kedua angka (1/2)'))
    if step1 == 2:
        print('Kamu benar :]')
        time.sleep(3)
        normal_practice2()
    else:
        print('Kamu salah coba lagi :[') 

def normal_practice2():
    global A_B, B_C, masalah_kuadratnp, Hasilkuadrat_np, kesalahan_np
    clear_screen()
    print('Sisi AB adalah',A_B,' dan sisi BC adalah', B_C)
    time.sleep(3)
    print('Berapa hasil kuadrat dari', A_B)
    masalah_kuadratnp = int(input('Tulis hasil angkanya =>'))
    Hasilkuadrat_np = A_B*A_B
    if masalah_kuadratnp == Hasilkuadrat_np:
        print('Kamu benar :D!!')
        time.sleep(3)
        normal_practice3()
    else:
        print('Kamu salah ayo coba lagi :[')
        kesalahan_np += 1
        normal_practice2()

def normal_practice3():
    global A_B, B_C, masalah_kuadratnp1, hasilkuadrat_np1
    clear_screen()
    print('Sisi AB adalah', A_B,'dan sisi BC adalah', B_C )
    time.sleep(3)
    print('Berapa hasil kuadrat dari', B_C)
    masalah_kuadratnp1 = int(input('Tulis hasil angkanya =>'))



    

easy_practice()


