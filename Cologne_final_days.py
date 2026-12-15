import time
import random
panzerfaust = 0
stg44 = 0
grenade = 0 
location = 'jalan utama'
kill_count = 0
tank_kill = 0
tank_final = 4
truk_final = 3
prajurit_final = 30


def kekalahan1():
    print('Kamu dan franz menyerah pada pasukamn amerika. kamu di bawa ke camp POW di perancis.')
    time.sleep(3)
    print('Kamu dibebeaskan di tahun 1948 dan kamu kembali ke keluargamu.')
    time.sleep(3)
    print('Kamu menghabiskan sisa hidupmu dengan bahagia setelah itu')

def kurangi_panzerfaust():
    global panzerfaust
    panzerfaust -= 1
    print('Kamu menggunakan 1 panzerfaust')

def tambah_granat():
    global grenade
    grenade += 1
    print('kamu mendapat', grenade, 'granat')

def tambah_tank_kill():
    global tank_kill
    tank_kill += 1
    print('Kamu menghancurkan', tank_kill, 'tank')

def tembakan_bangunan():
    chance = random.randint(1, 5)  # angka acak dari 1 sampai 5
    if chance == 1:  # 10% kemungkinan artileri terjadi
        if location == 'bangunan':
            kematian_2()
        else:
            print('Bangunan di sampingmu terkena artileri dan hancur menjadi batu-batu besar dan kamu berhasil selamat')
def tembakan_parjurit():
    chance1 = random.randint(1, 3)
    if chance1 == 2:
        if location == 'Jalanan':
            kematian_3()
        else:
            print('Musuh menembaki jalanan di sampingmu dan kamu melihat tentara yang lain tertembak') 


def tembakan_parjurit():
    chance1 = random.randint(1, 3)
    if chance1 == 2:
        if location == 'Jalanan':
            kematian_4()
        else:
            print('Musuh menembaki kalian berdua dan mengenai reruntuhan di dakat kalian')

def kematian_4():
    print('Musuh berhasil menembakmu dan kamu terpental kebelakang dan kamu mengalami pendarahan yang cukup parah dan kamu meninggal, franz akhirnya meninggal juga tidak lama kemudian')
    time.sleep(3)
    print('Kamu berhasil mendapat', kill_count,'kill')
    print('Dan', tank_kill,'tank yang dihancurkan')
    exit()
def matian_3():
    print('Musuh melihatmu dan menembaki mu dengan rifle mereka berkali-kali dan kamu tidak sempat bereaksi dan mati di tempat')
    print('Kamu berhasil mendapat', kill_count,'kill')
    print('Dan', tank_kill,'tank yang dihancurkan')
    exit()
def kematian_2():
    print('Kamu mati terkena tembakan tank amerika yang melihatmu, kamu terkena sharpnell dan pecahan bangunan yang rubuh dan kamu mati di tempat')
    print('kamu berhasil mendapat', kill_count,'kill')
    print('Dan', tank_kill,'tank yang dihancurkan')
    exit()
def tambah_panzerfaust():
    global panzerfaust
    panzerfaust += 1
    print('Kamu mendapat', panzerfaust, 'panzerfaust')
def tambah_kill():
    global kill_count
    kill_count += 2 
    print('kamu mendapat', kill_count,'kill')
def kematian_1():
    print('Kamu mati tertembak oleh prajurit amerika dengan machine gun tank, kamu tertembak beberapa kali dan membuatmu jatuh ke tanah dan meninggal tak lama kemudian.....')
    print('Kamu mendapat', kill_count,'kill')
    exit()
def catatan_sherman(): #ascii note sherman 
    note = """
===============================
=   CATATAN TEMPUR ANTI SHERMAN =
===============================

Target       : Tank M4 Sherman (Amerika)
Ancaman      : Sedang – cepat, banyak jumlahnya

Titik Lemah:
- Lapisan baja tipis di samping dan belakang
- Mudah dihancurkan dengan Panzerfaust atau ranjau
- Rantai dan roda rentan rusak

Taktik Disarankan:
- Serang dari posisi tersembunyi (reruntuhan, semak, gang sempit)
- Bidik bagian samping atau belakang
- Gunakan Panzerfaust dari jarak dekat
- Kosordinasi dengan senjata anti-tank atau jebakan

Hindari:
- Serangan frontal tanpa senjata berat
- Medan terbuka tanpa perlindungan
- Serangan individu tanpa dukungan

Prioritas:
- Tembak lambung tank karena isinya amunisi
- Lanjutkan dengan tembakan ke mesin atau ruang kru

===============================
"""
    print(note)

def rhine_map(): #ascii gambar map game chapter 1
    map_layout = """ 
╔════════════╗           ╔════════════╗
║            ║ kamu      ║            ║
║ Building A ║ disini!   ║ Building B ║
║            ║           ║            ║
╚════════════╝           ╚════════════╝
                                 +   <==[    +
                        =>        +      +  <==[
                                +    +   +
╔════════════════════════════════════════════╗
║      + = enemy     => = anti-tank gun      ║
║      <==[ = tank                           ║
║                                            ║
╚════════════════════════════════════════════╝
"""
    print(map_layout)


def bertemu_hans(): #Percakapan pertama
    print('Kamu melihat teman lamamu hans friedrich bauer seorang tanker tank panther yang sedang dibawa naik truk kecil menuju rumah sakit darurat dekatmu jadi kamu menghampirinya')
    bicara = input('Apa kamu mau bicara dengan hans ?(ya/tidak)')
    if bicara == 'ya':
        nama_player = input('Hey aku kenal kamu, Siapa namamu lagi kita teman waktu dulu kan?')
        print('ya',nama_player,'sudah lama kita tidak bertemu kamu baru di rekrut jadi volkssturm? (prajurit darurat)')
        lanjutan2 = input('oh ya kamu nanti akan melawan banyak tank musuh jadi ini catatanku semoga bisa membantumu jika kamu tidak tahu cara menghancurkannya (skip)')
        print('kamu mendapat note dari hans!!!, note masuk ke inventory')
        time.sleep(3)
        print (catatan_sherman())
        time.sleep(3)
        misi_1()
    else:
        misi_1() #langsung ke misi pertama tanpa dapat note dari hans
    
def misi_1():
    print('Kamu mendapat stg44 rifle di inventory untuk menembak prajurit!')
    global stg44
    stg44 += 1
    rhine_map()
    prajurit = input('Kamu bertemu dengan prajurit jerman yang lain yang sedang membawa temannya apa kamu akan menghampirinya? (ya/tidak)')
    if prajurit == 'ya':
        time.sleep(3)
        print('Wolf: Ada 2 tank dan prajurit amerika diasana, ini panzerfaustku kamu akan membutuhkan ini')
        time.sleep(3)
        print('Kamu mendapat Panzerfaust di inventory untuk menembak tank')
        tambah_panzerfaust()
        time.sleep(3)
        choice1 = input('Kamu melihat meriam anti tank di depan tapi tidak ada yangg mengoprasikannya dan ada parjurit jerman yang sedang baku tembak di depan!, atau kamu naik ke bangunan di samping untuk menyergap dari atas pilih dengan baik! (bangunan/jalanan)')
        if choice1 == 'bangunan':
            misi2_A()
        else:
            misi2_B()
    else:
        choice1 = input('Kamu melihat meriam anti tank di depan tapi tidak ada yang mengoprasikannya dan ada parjurit jerman yang sedang baku tembak di depan!, atau kamu naik ke bangunan di samping untuk menyergap dari atas atau menyerang dari bawah pilih dengan baik! (bangunan/jalanan)')
        if choice1 == 'bangunan':
            misi2_A()
        else:
            misi2_B()

def misi2_A():
    global location
    location = 'bangunan'
    tembakan_bangunan()
    print('Kamu Naik ke bangunan untuk menyergap musuh dari lantai 2')
    choice_Attacking = input('Kamu melihat 2 tank dan kira-kira 15 prajurit apa yang akan kamu lakukan? (tunggu/tembak)')
    if choice_Attacking == 'tunggu':
        print('mereka blm berubah posisi')
        choice_Attacking = input('Kamu harus melakukan sesuatu (tembak/tunggu)')
        if choice_Attacking == 'tembak':
            kematian_1()
        else:
            misi2_AA
    else:
        Attack = input('Kamu menembak 2 prajurit amerika lanjut tembak atau sembunyi? (lanjut/sembunyi)')
        tambah_kill()
        if Attack == 'lanjut':
            tembakan_bangunan()
            print('Kamu menembak 2 prajurit amerika di bawah')
            time.sleep(3)
            tambah_kill()
            misi2_AA()
        else:
            misi2_AA()

def misi2_AA():
    tembakan_bangunan()
    MG_musuh = input('Musuh menyerang balik dengan menembak ke arah bangunan tempat persembunyianmu ini mulai berbahaya (tembak/turun)')
    if MG_musuh == 'tembak':
        misi2_A()
    else:
        misi_3A()

def misi_3A():
    turun = input('Kamu turun dan beruntungnya kamu masih utuh dan tidak terluka tentara amerika masih menembaki lantai atas dengan machine gun, kamu punya waktu sedikit untuk istirahat dan menggunakan inventory mu (panzerfaust, note, none)')
    if turun == 'panzerfaust':
        if panzerfaust > 0:   
            misi3_AA()
        else:
            print('Kamu kehabisan amunisi panzerfaust pilih yang lain atau tidak ganti senjata')
            misi_3A()
    elif turun == 'note':
        catatan_sherman()
        misi_3A() 

def misi3_AA():
    tank_killing = input('Kamu melihat tank kelihatannya itu sherman kamu mulai membidiknya dengan panzerfaustmu kamu hanya punya satu pelur disini!!. Kamu akan menembak bagian mana (lambung/turret)')
    if tank_killing == 'lambung':
        print('Kamu berhasil menghancurkan sherman itu menjadi besi yang terbakar, suara teriakan crew tank sherman itu terdengar saat mereka terbakar di dalam dan kamu pun langsung lari dari kejaran musuh! ')
        tambah_tank_kill()
        time.sleep(3)
        misi3_AB()
    kematian_2()
    
def misi3_AB():
    tembakan_rifle = input('Kamu memilih untuk tidak menggunakan panzerfaustmu dan masih mneggunakan rifle mu, kamu melihat infantry hanya 3 meter dari kamu melewati depan kamu (tembak/lari)')
    if tembakan_rifle == 'tembak':
        tembakan_rifle2 = input('kamu menembak 4 prajurit amerika, sekarang waktu yang sangat berbahaya (lari/tunggu)')
        if tembakan_rifle2 == 'lari':
            misi4()
        else:
            kematian_3()
def misi4():
    lari_keluar = input ('Kamu lari keluar secepat cepatnnya membawa senjatamu, kamu di jalanan dimana kamu mulai jadi kamu akan kemana sekarang? (bangunan/amunisi/jalanan)')
    if lari_keluar == 'bangunan':
        misi2_A()
    elif lari_keluar == 'Jalanan':
        misi2_B()
    else:
        misi3_BA()



def misi2_B():
    global location
    location = 'jalanan'
    print ('Kamu berlari secepat-cepatnya ke arah meriam anti tank di depan')
    tembakan_parjurit()
    anti_tank = input('Kamu berhasil mencapai meriam anti-tanknya namun amunisinya tidak ada jadi tidak bisa digunkan dan infantry dan tank musuh makin mendekat apa yang akan kamu lakuka? (amunisi/infantry)')
    if anti_tank == 'amunisi':
        misi3_BA()
    else:
        misi3_BB() #blm dibuat

def misi3_BA():
    bertemu_orang = input('Franz : Amunisi anti-tank ada dibelakang apa kamu mau mengambilnya denganku? (ya/tidak)')
    if bertemu_orang == 'ya':
        print('Franz: baiklah ayo kita pergi!!')
        print('Kamu dan hans pergi berdua berlari ke arah jalan lurus sejauh 500 meter dan melihat tenda yang berisi amunisi jadi kamu mengeceknya')
        serangan_mendadak = input('Namun tiba-tiba prajurit amerika datang jadi kamu bersembunyi membawa sedikit kotak amunisi apa yang akan kamu lakukan sekarang (sembunyi/serang)')
        if serangan_mendadak == 'sembunyi':
            misi4_BB()
        else:
            kematian_3()
    else:
        misi3_BB() #buat ya 

def misi3_BB():
    print('Kamu memutuskan untuk menembaki prajurit')
    time.sleep(5)
    tembak2 = input('prajurit amerika terus berdatangan (tembak/sembunyi)')
    if tembak2 == 'tembak':
        print('Kamu menembak 2 prajurit amerika')
        tambah_kill()
        misi4_CB()
    else:
        misi3_BB()

def misi4_CB():
    baku_tembak = input('prajurit amerika terus berdatangan (tembak/sembunyi)')
    if baku_tembak == 'tembak':
        global location 
        location = 'jalanan'
        tembakan_parjurit()
        print('Kamu menembak 2 prajurit amerika')
        tambah_kill()
        baku_tembak2 = random.randint(1,2)
        if baku_tembak2 == 1:
            misi4_CB()
        else:
            tank_menyerang = input('Tank sherman di depan menmbaki orang di sampingmu cepat lakukan sesuatu (lari/panzerfaust)')
            if tank_menyerang == 'lari':
                misi4()
            else:
                if panzerfaust > 0:
                    print('Tank hancur ditembak dari depan dan amunisinya meledak')
                    kurangi_panzerfaust()
                    misi4_CB()
                else:
                    print('Amunisi panzerfasut mu habis')
                    time.sleep(3)
                    kematian_2()
    else:
        misi4_CB()
        
def misi4_BB():
    print('Kamu melihat kotak amunisi sambil prajurit amerika lewat di belakangmu, franz kelihatan ketakutan tapi kamu tetap tenang. di dalam ada granat dan amunis anti-tank 75mm seperti yang kamu lihat sebelumnya')
    print('Kamu mengambil 1 granat untukmu dan satu untuk franz')
    tambah_granat()
    radio = input('Franz: Mereka banyak sekali kita tidak bisa melawan mereka sebaiknya kita butuh bantuan!, jadi apa yang akan kamu lakukan mencari radio atau menyerah pada pasukan amerika (meyerah/radio)')
    if radio == 'menyerah':
        kekalahan1()
    else:
        misi_5BA()

def misi_5BA():
    print('Kamu diam - diam berdiri dari tempat mu dan mulai mencari radio di antara reruntuhan bangunan di belakang untuk menjaihi prajurit amerika.')
    print('Franz: Setahuku di pos militer terbengkalai disana ada radio, kamu pun mulai melihat harapan di situasi ini dan mengikutinya')
    baku_tembak = input('Kamu dan franz bersembunyi di balik puing saat mendengar suara prajurit amerika jadi apa yang akan kamu lakukan (tunggu/granat)')
    if baku_tembak == 'granat':
        tambah_granat()
        print('Kamu mendengar teriakan mereka dan diikuti ledakan besar, kamu melihat 2 orang sudah mati dan 5 orang lainnya dilempar granat oleh franz')
        tambah_kill()

        misi6_BA()
    else:
        print('Kamu melihat 7 orang prajurit amerika lewat dan tidak melihatmu lalu saat mereka sudah jauh kamu pun bangun dan berlari mengikuti franz')

def misi6_BA():
    print('Kamu melihat pos tebengkalai dan mulai melihat - lihat dibalik bangunan yang sudah hancur dan kamu melihat ada bungker kecil lalu kamu masuk kedalamnya dengan menyalakan api kecil untuk melihat kedalam.')
    time.sleep(10)
    print('Franz: Ini dia ada radio. saat dia sedang sibuk kamu melihat-lihat sekitar dan melihat banyak poster di dinding "Du bist nichts, dein Volk ist alles" (Kamu bukan apa-apa, bangsamu segalanya) namun kamu melihat seusatu yang aneh')
    time.sleep(10)
    print('Kamu melihat ada mayat dari prajurit SS, dan kamu melihat tulisan di tembok dekatnya yang ditulis di tembok "Warum?"(Kenapa).')
    time.sleep(10)
    print('Franz: akhirnya, kita ada radio')
    misi7_BA()

def misi7_BA():
    bungker = input('Franz sedang sibuk menyiapkan radio jadi apa kamu akan melihat-lihat barang dan dokumen di bungker atau membantu franz (Radio/menjelajah)')
    if bungker == 'radio':
        misi7_2BA()
    else:
        print('Kamu melihat banyak dokumen di lantai dan menemukan satu note "Frekuensi radio 97 MHZ!!" ')
        time.sleep(5)
        bungker2 = input('Apa yang akan kamu lakukan sekarang, lanjut menjelajah atau membantu franz? (radio/lanjut)')
        if bungker2 == 'radio':
            misi7_2BA()
        else:
            print('Kamu melihat satu note di lantai lagi kali ini tulisannya "jembatan sudah hancur support tidak akan datang!!", kamu kaget dan juga bingung namun kamu tidak percaya dan kembali ke radio')
            time.sleep(3)
            misi7_2BA()


def misi7_2BA():
    print('Radionya masih belum bisa karena frekuensinya belum tepat')
    frekuensi = int(input('Masukan frekuensi yang benar agar radio bisa berfungsi'))
    if frekuensi == 97:
        misi_8BA()
    else:
        print('-STATIS-')
        time.sleep(5)
        print('franz : Masih belum bisa mungkin coba lihat sekitar?, biasanya pengguna radio menulis catatannya')
        misi7_BA()

def misi_8BA():
    print('Radio mulai bekerja.')
    time.sleep(3)
    print('Franz: halo jalan besar di cologne terkena banyak serangan darat kami butuh panzer support!!!')
    time.sleep(3)
    print('Radio: Pnazer support tidak tersedia')
    time.sleep(1)
    print('Franz: Kenapa tidak bisa situasinya lagi sangat mendesak!!')
    time.sleep(5)
    print('Radio: Jembatan rhine menuju cologne sudah dihancurkan untuk mencegah mobilisasi pasukan amerika dari cologne, bertarung dengan apapun yang tersisa! ')
    time.sleep(1)
    print('Bagaimana kalian berharap kami melawan mereka semua tanpa pasokan amunisi tambahan dan tank?')
    time.sleep(10)
    print('-STATIC-')
    time.sleep(5)
    print('Franz: Sial!!, mereka telah mengkhiatai kita, mengkhianati warga kita, mereka pengkhianat jerman')
    time.sleep(3)
    print('Kalau mereka tidak akan melawan musuh-musuh jerman maka kita sendiri yang akan melakukannya. ayo ikut aku kita harus melawan untuk jerman!!!')
    time.sleep(3)
    keputusan = input('Kamu kaget mendengar radionya dan keputusan franz yang sangat gila, jadi apa keputusanmu (ikut/kabur)')
    if keputusan == 'lawan':
        misi_lawan1()
    else:
        misi_kabur1()
    
def misi_lawan1():
    print('Kamu merasa sudah dikhianati oleh para jeneral-jeneral jerman akhirnya kamu pun memutuskan untuk melawan sampai titik darah penghabisan')
    time.sleep(3)
    print('Kamu keluar dari bungker dengan panzerfaust dan senapan mu bersma franz, saat diluar kalian melihat pasukan amerika sedang mobilisasi.')
    time.sleep(5)
    print('Franz: 1..2..3..4 ada 4 tank disana dan 3 truk amunisi. kalian mengintip dari balik reruntuhan')
    time.sleep(3)
    keputusan1 = input('Jarak kamu kira-kira 30 meter dari pasukannya, sepertinya kita tidak bisa menghancurkan tank dari jarak ini atau kita tembaki sajja prajurit dari sini (tembak/mendekat)')
    if keputusan1 == 'mendekat':
        misi_lawan2()
    else:
        misi_lawan_final()

def misi_lawan_final():
    global prajurit_final
    if prajurit_final < 1:
        ending_final1()
    else:
        misi_lawan_bt()

def misi_lawan_bt():
    tembak1 = input('tembak/sembunyi')
    if tembak1 == 'tembak':
        tembakan_parjurit()
        time.sleep(2)
        print('Kamu menembak 2 prajurit amerika dan franz menembak 2 dengan machine gun')
        global prajurit_final
        prajurit_final -= 4
        tambah_kill()
        misi_lawan_final()
    else:
        print('Peluru musuh melesat di atas kepalamu')
        time.sleep(3)
        misi_lawan_final()

def ending_final1():
    print('Kamu dan franz berhasil mengalahkan banyak sekali prajurit')
    time.sleep(3)
    print('Namun tiba-tiba kalian sudah dikepung prajurit amerika dari belakan dan menembaki kalian dan kalian berdua mati')
    time.sleep(5)
    print('Kamu mendapat', kill_count,'kill')
    exit()

def misi_lawan2():
    kek = input('Kalian berdua mendekat dan melihat tank berjalan di dekat kalian jadi apa yang akan kamu lakukan (panzerfust/tunggu)')
    if kek == 'tunggu':
        print('Tank lewat begitu saja dan tidak melihat kalian')
        time.sleep(3)
        print('Sekarang ada prajurit lewat ada banyak')
        kek2 = input('Apa yang akan kamu lakukan sekaeang (tembak/tunggu)')
        if kek2 == 'tunggu':
            print('Ada prajurit amerika dibelakangmu yang menembak kalian berdua dan kalian berdua mati')
            time.sleep(3)
            kematian_2()
        else:
            kematian_3()
    else:
        if panzerfaust > 0:
            print('Kamu menembak 1 tank dan hancur namun prajurit di dekatmu langsung menembka kalian berdua')
            time.sleep(3)
            tambah_tank_kill()
            kematian_1()

def misi_kabur1():
    print('franz kita sudah terpojok tidak akan ada support yang datang!!')
    time.sleep(3)
    print('Franz: tidak siapa yang butuh bantuan kita akan bertarung demi jerman sampai titik darah penghabisan')
    time.sleep(3)
    keputusan = input('(ikut/lawan)')
    if keputusan == 'ikut':
        misi_lawan1()
    else:
        pertarungan1()


bertemu_hans()
