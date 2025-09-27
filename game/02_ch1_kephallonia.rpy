# File: 02_ch1_kephallonia.rpy
# Chapter 1: Kephallonia (Extended version)

label ch1_kephallonia:
    play music "audio/naxos.mp3" fadein 2.0
    # Scene 1 — Arrival
    scene bg_keph
    with fade

    narr_center "Pulau Kephallonia… tanah kecil dengan laut biru dan pasar berdebu."
    narr_center "Bagi banyak orang, ini hanya titik di peta. Namun bagi seorang buangan, ini rumah—sementara."
    narr_center "Kau belajar bahwa hidup seorang mercenary tak hanya ditentukan oleh pedang..."
    narr_center "Tapi juga oleh kecerdikan, keberanian, dan kadang… sedikit keberuntungan."

    # Scene 2 — Marketplace Encounter
    narr_center "Pasar kecil Kephallonia dipenuhi pedagang, nelayan, dan anak-anak berlarian."
    narr_center "Seorang warga menghampirimu dengan wajah cemas."
    
    show expression "images/char/npc/normal.png" at left as villager  # sementara pakai Myrrine sprite sebagai NPC placeholder
    v "Tolong… bandit mengambil ikan hasil tangkapan kami! Kami tak punya apa-apa untuk makan."

    menu:
        "Bagaimana kau merespon?"
        "Bercanda (santai)":
            p "Heh… ikan bisa ditangkap lagi, tapi nyawa hanya satu. Kau masih hidup, bukan?"
            v "Kau bercanda bahkan di saat begini… tapi terima kasih, mungkin benar juga."
        "Serius (dingin)":
            p "Hidup keras. Jika kau tak bisa melawan bandit, maka kau akan selalu jadi korban."
            v "Kata-kata yang pahit… tapi mungkin benar adanya."

    hide villager

    narr_center "Kau meninggalkan warga itu dengan pikirannya masing-masing. Mercenary tak bisa menolong semua orang."

    # Scene 3 — Sokrates Philosophy
    $ sprite_path = "images/char/sokrates/normal.png"
    show expression sprite_path at left as sokrates

    s "Ah, temanku. Aku mendengar percakapanmu barusan."
    s "Katakanlah, jika seorang anak lapar mencuri sepotong roti… apakah ia pencuri, atau korban keadaan?"

    menu:
        "Pilihan Filosofis Pertama"
        "Dia pencuri.":
            p "Hukum tetap hukum. Jika dia mencuri, maka dia pencuri."
            s "Hmm… maka bagimu, keadilan adalah aturan, tak peduli alasan di baliknya."
        "Dia korban.":
            p "Anak itu lapar. Keadaan yang membuatnya mencuri. Dia korban."
            s "Ah… jadi keadilan bagimu adalah melihat hati, bukan hanya perbuatannya."

    s "Lalu aku bertanya lagi: apakah pilihan yang kita buat {i}menciptakan{/i} kita…"
    s "Atau hanya {i}menyingkap{/i} siapa kita sebenarnya?"

    menu:
        "Pilihan Filosofis Kedua"
        "Pilihan menciptakan kita.":
            p "Kita adalah jumlah dari keputusan yang kita buat."
            s "Hm… sebuah pandangan yang memberi bobot besar pada kehendak."
        "Pilihan hanya menyingkap siapa kita.":
            p "Kita hanya mengungkap apa yang sudah ada di dalam diri kita."
            s "Ah… jadi kebenaran sudah ada, hanya menunggu kesempatan untuk muncul."

    hide sokrates

    # Scene 4 — Conflict Spark
    narr_center "Sore itu, angin laut membawa kabar baru."
    narr_center "Seorang kapten menawarkan kontrak perang: Sparta dan Athena membayar mahal untuk tentara bayaran."
    narr_center "Namun di sisi lain, bisikan samar menyebut bahwa ibumu—Myrrine—mungkin masih hidup."
    narr_center "Dua jalan terbentang di hadapanmu."

    # Scene 5 — Major Choice
    menu:
        "Pilih Jalanmu"
        "Ambil kontrak perang (Sparta vs Athens)":
            narr_center "Pedangmu akan menoreh nama dalam sejarah—di tanah yang dipenuhi darah Sparta dan Athena."
            jump ch2_warfront   # setelah 2A akan diarahkan ke 2B
        "Ikuti kabar tentang ibumu (Myrrine di Naxos)":
            narr_center "Ikatan keluarga lebih berat dari emas. Kau memutuskan untuk mencari kebenaran."
            jump ch2_find_mother   # langsung ke 2B
