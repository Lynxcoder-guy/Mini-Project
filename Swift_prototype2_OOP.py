import os
import random
import time


def menu():
    print('nm')


class easy_practice:
    def __init__(self, soalA_C):
        self.A_B = 0
        self.B_C = 0
        self.A_C = 0
        self.soalA_C = soalA_C
        self.jawabanA_B = 0
        self.jawabanB_C = 0
        self.jawabanA_C = 0
        self.penjumlahanAB_BC = 0
        self.cari_akarkuadratABBC = 0
        self.masalah_kuadrat = 0
        self.masalah_penjumlahan = 0
        self.masalah_akarkuadrat = 0
        
    def clear_screen(self):
        if os.name == 'nt':
            os.system('cls')
        else:
            os.system('clear')

    def hint_ABBC(self):
        print('Akar kuadrat bisa dicari dengan mencari angka yang jika dikalikan dengan angka yang ingin kamu cari')
        time.sleep(5)
        print(f'Jika kamu ingin cari akar dari {self.penjumlahanAB_BC} coba cari angka apa')

    def generate_easy_AC(self):
        Easy_triples = [(3, 4), (5, 12), (9, 12), (6, 8)]
        self.A_B, self.B_C = random.choice(Easy_triples)
        self.soalA_C = f'Panjang AB adalah {self.A_B} dan Pangjang BC adalah {self.B_C}'
        print(self.soalA_C)

    def easy_practice1(self):
        print('Kamu memilih mode easy practice')
        time.sleep(3)
        print('Soal teorema pythagorasnya adalah:')
        self.generate_easy_AC()
        time.sleep(5)
        self.easy_practice2()
        
    def easy_practice2(self):
        self.clear_screen()
        print(self.soalA_C)
        time.sleep(3)
        print(f'Pertama kalikan {self.A_B} dengan {self.A_B}')
        self.jawabanA_B = int(input('Tulis angkanya disini =>'))
        jawaban_benarA_B = self.A_B*self.A_B
        if self.jawabanA_B == jawaban_benarA_B:
            print('Kamu benar')
            time.sleep(3)
            self.easy_practice3()
        else:
            print('Kamu salah, ayo coba lagi')
            self.masalah_kuadrat += 1
            time.sleep(3)
            self.easy_practice2()

    def easy_practice3(self):
        self.clear_screen()
        self.clear_screen()
        print(self.soalA_C)
        time.sleep(3)
        print(f'Kalikan {self.B_C} dengan {self.B_C}')
        time.sleep(3)
        self.jawabanB_C = int(input('Masukan jawabanya disini =>'))
        jawaban_benarBC = self.B_C*self.B_C
        if self.jawabanB_C == jawaban_benarBC:
            print('Kamu benar')
            time.sleep(3)
            self.easy_practice4()
        else:
            print('Kamu salah, ayo coba lagi')
            self.masalah_kuadrat += 1
            time.sleep(3)
            self.easy_practice3()
            
    def easy_practice4(self):
        self.clear_screen()
        print('Sekarang waktunya untuk menjumlahkan kedua angka yang kita punya tadi,', self.jawabanA_B,'+', self.jawabanB_C)
        self.penjumlahanAB_BC = int(input('Masukan jawabnannya disini =>'))
        jawaban_penjumlahan = self.jawabanA_B+self.jawabanB_C
        if self.penjumlahanAB_BC == jawaban_penjumlahan:
            print('Kamu benar')
            time.sleep(3)
            self.easy_practice5()
        else:
            print('Kamu salah, ayo coba lagi')
            self.masalah_penjumlahan += 1
            time.sleep(3)
            print('Coba lagi ya')
            self.easy_practice4()

    def easy_practice5(self):
        self.clear_screen()
        print('Sekarang waktunya untuk mencari akar kuadrat dari', self.penjumlahanAB_BC)
        self.cari_akarkuadratABBC 
        Hint = input('Masukan lanjut atau dapatkan hint hint/lanjut =')
        if Hint == 'hint':
            self.hint_ABBC()
            time.sleep(10)
            self.easy_practice5()
        else:
            self.cari_akarkuadratABBC = int(input('Masukan jawabnnya disini =>'))
            jawaban_betul = int(self.penjumlahanAB_BC ** 0.5)
            if self.cari_akarkuadratABBC == jawaban_betul:
                print('Kamu benar')
                time.sleep(3)
                self.easy_practice_end()
            else:
                print('Kamu salah ayo coba lagi')
                self.masalah_akarkuadrat += 1
                time.sleep(3)
                self.easy_practice5()
    
    def easy_practice_end(self):
        self.clear_screen()
        print('Selamat kamu sudah berhasil menyelesaikan moda latihan easy')
        time.sleep(3)
        print('Sekarang ayo lihat reviewnya')
        time.sleep(3)
        if self.masalah_kuadrat > 0:
            print('Kamu masih bermasalah di mencari kuadrat')
            time.sleepa(3)
            self.easy_practice_end2()
        else:
            print('kamu sudah bagus dalam mencari kuadrat')
            time.sleep(3)
            self.easy_practice_end2()
    
    def easy_practice_end2(self):
        if self.masalah_penjumlahan > 0:
            print('Kamu masih bermasalah dalam menjumlahkan kedua angka kuadrat latihan lagi ya')
            time.slep(3)
            self.easy_practice_end3()
        else:
            print('Kamu sudah bagus dalam menjumlahkan kedua angka kuadrat')
            time.sleep(3)
            self.easy_practice_end3()

    def easy_practice_end3(self):
        if self.masalah_akarkuadrat > 0:
            print('Kamu masih bermasalah dalam mencari akar kuadrat ayo latihan lagi')
            menu()
        else:
            print('Kamu sudah bagus dalam mencari akar kuadrat ayo lanjutkan lagi')
            menu()
        
    


EP = easy_practice("soal mudah")
EP.easy_practice1()





        

    
