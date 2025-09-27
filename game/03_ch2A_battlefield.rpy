# File: 03_ch2A_battlefield.rpy
# Chapter 2A: Spartan Battlefield (mid-battle, choice: spare vs kill Nikolaos)

# (Safety) ensure state vars exist if belum didefinisikan di base
init python:
    if "spared_nikolaos" not in globals():
        spared_nikolaos = False
    if "sided_with" not in globals():
        sided_with = None

label ch2_warfront:
    play music "audio/war.mp3" fadein 2.0
    scene bg_battle
    with fade

    # Atmosfer perang
    narr_center "Tanah bergetar oleh derap kaki para prajurit. Debu, teriakan, dan bau besi memenuhi udara."
    narr_center "Di kejauhan, panji merah Sparta dan biru Athena saling menantang."
    narr_center "Di tengah kekacauan itu, namamu diseru. Seorang jenderal ingin berbicara."

    # Nikolaos muncul
    show expression "images/char/nikolaos/normal.png" at right as nikolaos
    n "Kau berjuang dengan baik. Sparta menghargai kekuatan. Namun kekuatan tanpa kendali adalah bencana."
    n "Kau mengingatku, bukan?"

    # Protagonis muncul (dynamic)
    show expression "images/char/%s/%s.png" % (chosen_protagonist, "normal") at left as protagonist
    p "Sulit melupakan serigala yang mengajari anaknya arti dinginnya tebing."

    # Ketegangan meningkat
    show expression "images/char/nikolaos/angry.png" at right as nikolaos
    n "Perang tidak memberi ruang bagi masa lalu. Hanya keputusan hari ini yang dihitung."
    narr_center "Dentang perisai dan tombak makin dekat. Prajurit berlari melewatimu, berteriak memanggul panji."

    # Pilihan kecil (warna dialog saja)
    menu:
        "Tetap di jalurmu.":
            p "Aku tak datang untuk memihak bendera. Aku datang untuk menyelesaikan urusan."
        "Sindiri Sparta.":
            p "Sparta kuat… tapi kadang terlalu bangga untuk menatap kebenaran."
        "Sindiri Athena.":
            p "Orang Athena suka bicara… namun kata-kata tak menahan tajamnya tombak."

    # Konfrontasi penentuan
    narr_center "Nikolaos menatapmu lama. Tatapan seorang prajurit, dan seorang ayah yang menolak menoleh ke belakang."
    show expression "images/char/nikolaos/normal.png" at right as nikolaos
    n "Pilihannya di sini, sekarang. Apa yang akan kau lakukan?"

    # PILIHAN BESAR — Spare vs Kill
    menu:
        "Spare Nikolaos":
            $ spared_nikolaos = True
            $ sided_with = "Sparta" if sided_with is None else sided_with
            show expression "images/char/nikolaos/sad.png" at right as nikolaos
            n "Kau memilih belas kasihan… lebih berat daripada baja."
            show expression "images/char/%s/%s.png" % (chosen_protagonist, "sad") at left as protagonist
            p "Aku memutus lingkaran itu di sini. Perang sudah cukup menumpahkan darah."
            narr_center "Di tengah bisingnya perang, kau menyarungkan senjatamu. Pilihanmu tak menghapus masa lalu, tapi mencegahnya memakan hari esok."
        "Kill Nikolaos":
            $ spared_nikolaos = False
            $ sided_with = "Sparta" if sided_with is None else sided_with
            show expression "images/char/nikolaos/angry.png" at right as nikolaos
            n "Jika begitu, biarlah sejarah yang menghakimi."
            show expression "images/char/%s/%s.png" % (chosen_protagonist, "angry") at left as protagonist
            p "Aku menagih hutang dari tebing Taygetos."
            scene bg_battle
            with hpunch
            narr_center "Baja bertemu daging. Suara perang tenggelam sesaat, menyisakan senyap yang berat."
            narr_center "Keputusanmu membelah masa lalu—dan menodai kedua tanganmu."

    # Aftermath singkat
    scene bg_battle
    with fade
    if spared_nikolaos:
        narr_center "Kau meninggalkan medan perang tanpa menoleh, sementara serigala tua berdiri diam di antara panji yang berkibar."
    else:
        narr_center "Tanah menyerap darah tanpa pilih kasih. Di kejauhan, panji-panji masih saling menerkam."

    narr_center "Di balik bendera dan kebanggaan, bisikan beredar: ada tangan-tangan berselubung yang meniup bara perang."
    narr_center "Namun sebelum semua terungkap, ada kabar lain… tentang seseorang yang lama hilang."
    narr_center "Ibumu, Myrrine."

    jump ch2_find_mother
