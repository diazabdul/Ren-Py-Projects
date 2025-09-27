# File: 05_ch4_finale.rpy
# Finale with a DIFFERENT SCENE for the True Family Ending


label ch4_finale:

    play music "audio/finale.mp3" fadein 2.0
    # === TRUE FAMILY ENDING: both Nikolaos spared AND Deimos saved ===
    if spared_nikolaos and saved_deimos:
        scene bg_taygetos_dawn  # <- special background/CG for the true ending
        with fade

        narr_center "Fajar merayap di puncak Taygetos—tempat segalanya dimulai."
        narr_center "Kini, di bawah cahaya pertama pagi, luka kemarin tampak jauh… namun pelajaran tetap tinggal."

        # Sebelumnya keduanya di center -> overlap.
        # Ganti jadi empat slot: kiri, mid-left, mid-right, kanan.  

        show expression "images/char/myrrine/normal.png" at left_edge as myrrine
        show expression "images/char/nikolaos/normal.png" at right_edge as nikolaos
        show expression "images/char/%s/normal.png" % deimos_character at mid_left as deimos
        show expression "images/char/%s/laugh.png" % chosen_protagonist at mid_right as protagonist

        # (Opsional) biar rapi, kasih transisi:
        with dissolve
        narr_center "Empat sosok berdiri di tepi dunia lama, menatap hari yang belum ditulis."

        m "Kita bersama lagi… bukan karena takdir, tapi karena pilihan."
        n "Aku pernah kehilangan kalian. Hari ini, aku memilih untuk tidak melepaskan lagi."
        d "Aku akan belajar kembali menjadi diriku… bukan bayangan di balik topeng."
        p "Taygetos merenggut masa lalu kita, tapi fajar ini memberi awal yang baru."

        narr_center "Empat sosok berdiri di tepi dunia lama, menatap hari yang belum ditulis."
        narr_center "Keluarga bukan tanpa luka—namun kini, mereka memilih untuk menyembuhkannya… bersama."

        jump ch4_epilogue_true

    # === OTHER ENDINGS (fallback) ===
    scene bg_parthenon
    with fade

    narr_center "Athena. Parthenon berdiri megah, menyaksikan lahir dan runtuhnya sejarah."
    narr_center "Di sinilah perjalananmu mencapai ujung—atau awal yang baru."

    if helped_myrrine:
        show expression "images/char/myrrine/normal.png" at right as myrrine
        m "Anakku… kau membawa harapan ke dunia yang hampir tenggelam oleh perang."
        if saved_deimos:
            m "Dan kau membuktikan bahwa keluarga bisa diselamatkan, meski dunia berusaha memisahkannya."
        else:
            m "Meski satu jiwa tak kembali, kau tetap membawa cahaya bagi banyak orang."
        hide myrrine

    if spared_nikolaos:
        show expression "images/char/nikolaos/normal.png" at right as nikolaos
        n "Kau lebih besar daripada aku… lebih besar daripada Sparta."
        n "Aku tak lagi serigala. Aku hanyalah seorang ayah yang berhutang pada anaknya."
        hide nikolaos

    if saved_deimos:
        show expression "images/char/%s/sad.png" % deimos_character at left as deimos
        d "Aku… bebas. Tapi kosong. Apa yang harus kulakukan sekarang?"
        show expression "images/char/%s/normal.png" % chosen_protagonist at center as protagonist
        p "Kita temukan jalan bersama. Keluarga kita tidak hilang… hanya terluka."
        hide deimos
    else:
        narr_center "Nama Deimos hanya tinggal gema. Sejarah mencatatnya sebagai musuh, tapi darahnya tetap mengalir dalam dirimu."

    # Sokrates epilogue + variants
    show expression "images/char/sokrates/normal.png" at right as sokrates
    s "Ah, akhirnya roda takdir berputar penuh."
    s "Katakanlah, temanku… apakah pilihanmu menciptakanmu, atau hanya menyingkap siapa dirimu?"
    hide sokrates

    if helped_myrrine and saved_deimos and spared_nikolaos:
        narr_center "Keluarga yang tercerai-berai akhirnya bersatu kembali. Luka masa lalu tak hilang, tapi harapan tumbuh."
        narr_center "Inilah akhir dari tragedi, dan awal sebuah legenda."
    elif saved_deimos and not spared_nikolaos:
        narr_center "Ayahmu tewas di tanganmu, namun saudaramu kembali. Keluarga terbentuk ulang, dengan bayangan luka yang abadi."
    elif spared_nikolaos and not saved_deimos:
        narr_center "Saudaramu hilang, tapi ayahmu masih hidup. Sebuah keseimbangan pahit—Sparta, keluarga, dan pengorbanan."
    else:
        narr_center "Keluarga hancur, meski dunia selamat. Kau berdiri sendirian, mercenary tanpa akar, tapi juga tanpa belenggu."

    jump ch4_epilogue_common


# --- Epilogues ---
label ch4_epilogue_true:
    scene bg_taygetos_dawn
    with dissolve
    narr_center "Fajar memandikan Taygetos dengan emas lembut."
    narr_center "Di sinilah tragedi berakhir—dan keluarga kembali bernapas."
    return

label ch4_epilogue_common:
    scene bg_parthenon
    with dissolve
    narr_center "Parthenon tetap berdiri, sama seperti Yunani yang terus berputar dengan perang, cinta, dan pengkhianatan."
    narr_center "Namun satu hal pasti: sang Eagle Bearer telah meninggalkan jejak yang takkan terhapus."
    return
