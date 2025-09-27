# File: 03_ch2B_naxos.rpy
# Chapter 2B: Naxos Home (polished)

label ch2_find_mother:
    play music "audio/naxos.mp3" fadein 2.0
    scene bg_home
    with fade

    narr_center "Naxos. Pulau dengan rumah bercat putih, pantai berpasir emas, dan suara pasar yang ramai."
    narr_center "Setelah perjalanan panjang, langkahmu membawamu pada sebuah rumah… dan seorang wanita."

    # Myrrine muncul
    show expression "images/char/myrrine/normal.png" at right as myrrine
    m "Anakku… aku tahu kau masih hidup. Setiap malam aku berdoa, berharap pada bintang."
    show expression "images/char/%s/sad.png" % chosen_protagonist at left as protagonist
    p "Doa tak menghentikan pedang… tapi mungkin doa itu menyelamatkanku."

    m "Kau kembali kepadaku. Itu saja sudah cukup."

    # Pilihan kecil
    menu:
        "Bagaimana kau menyambut Myrrine?"
        "Peluk erat (emosional)":
            show expression "images/char/%s/laugh.png" % chosen_protagonist at left as protagonist
            p "Aku tak peduli perang, aku hanya ingin keluargaku kembali."
            show expression "images/char/myrrine/sad.png" at right as myrrine
            m "Hatiku hancur mendengar itu… tapi aku bangga pada keberanianmu."
        "Tegas (dingin)":
            show expression "images/char/%s/angry.png" % chosen_protagonist at left as protagonist
            p "Aku butuh kebenaran, bukan pelukan."
            show expression "images/char/myrrine/sad.png" at right as myrrine
            m "Kata-kata yang pahit… tapi aku tetap ibumu."

    # Myrrine tentang masa depan
    show expression "images/char/myrrine/normal.png" at right as myrrine
    m "Aku ingin membangun aliansi. Menyatukan mereka yang lelah pada perang."
    m "Tapi ada pilihan lain… memburu cult yang menyalakan semua ini."
    show expression "images/char/%s/normal.png" % chosen_protagonist at left as protagonist
    p "Dua jalan, dua harga yang berbeda."

    # Pilihan besar
    menu:
        "Pilih arah bersama Myrrine"
        "Bantu Myrrine membangun aliansi":
            $ helped_myrrine = True
            $ sided_with = "Neutral"
            show expression "images/char/%s/laugh.png" % chosen_protagonist at left as protagonist
            p "Aku akan tinggal dan membantumu. Kita satukan mereka yang ingin kedamaian."
            show expression "images/char/myrrine/laugh.png" at right as myrrine
            m "Kau membawa harapan. Mungkin kita juga bisa menyelamatkan saudaramu… Deimos."
        "Pergi buru Cult":
            $ helped_myrrine = False
            $ sided_with = "Athens"
            show expression "images/char/%s/angry.png" % chosen_protagonist at left as protagonist
            p "Aku tak bisa diam. Selama cult masih hidup, tak ada damai."
            show expression "images/char/myrrine/sad.png" at right as myrrine
            m "Aku mengerti… hatimu dipenuhi api. Semoga api itu tak membakar dirimu sendiri."

    narr_center "Naxos memberimu keluarga kembali, meski rapuh dan penuh luka."
    narr_center "Namun bayang-bayang cult tetap menunggu, mengintai di balik layar sejarah."

    jump ch3_cult_lair

