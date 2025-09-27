# File: 01_prologue.rpy
# Prologue with dynamic protagonist/deimos using string interpolation (no function calls)

label prologue:

    play music "audio/prolog.mp3" fadein 2.0
    # Scene 1 — Night (present day)
    scene bg_cliff_night
    with fade

    narr_center "Di bawah langit malam yang dingin, tebing Taygetos berdiri menjulang."
    narr_center "Bagi orang Sparta, tebing ini bukan sekadar batu karang..."
    narr_center "Tempat anak-anak diuji, tempat keluarga dipisahkan oleh kehormatan."
    narr_center "Mereka yang dianggap lemah… akan dilempar, demi menjaga kemurnian bangsa."

    narr_center "Bertahun-tahun lalu, di tempat yang sama..."
    narr_center "Sebuah keluarga Sparta berdiri di tepi jurang. Sebuah keputusan tragis akan mengubah segalanya."

    # Transition to flashback
    scene bg_cliff_day
    with fade

    narr_center "Suara teriakan, air mata, dan dinginnya keputusan seorang jenderal..."

    # Nikolaos muncul
    show expression "images/char/nikolaos/normal.png" at center as nikolaos
    n "Sparta tidak mengenal kelemahan. Siapa yang gagal, akan jatuh. Demi bangsa, demi masa depan kita semua."

    # Player chooses protagonist (no menu caption)
    narr_center "Sang anak yang dituduh lemah... siapa dirinya?"

    menu:
        "Kassandra":
            $ chosen_protagonist = "kassandra"
            $ deimos_character   = "alexios"
            p "Namaku Kassandra... dan aku tidak akan dilupakan."
        "Alexios":
            $ chosen_protagonist = "alexios"
            $ deimos_character   = "kassandra"
            p "Namaku Alexios... dan aku tidak akan dilupakan."

    # Deimos muncul (otomatis kebalikan)
    # show expression "images/char/%s/%s.png" % (deimos_character, "angry") at left as deimos
    d "Bapa! Tidak! Dia keluarga kita! Kau tidak boleh lakukan ini!"

    # Small reaction choice (no caption)
    narr_center "Kau berdiri di tepi jurang, mata menatap ayahmu..."

    menu:
        "Diam (pasrah)":
            p "..."
            narr_center "Meski hati berteriak, bibir tetap terkunci. Takdir terasa tak bisa dilawan."
        "Berteriak (menolak keras)":
            p "Tidak! Jangan lakukan ini!"
            narr_center "Suara kecil itu menggema, tapi terhempas oleh dinginnya keputusan seorang jenderal."
        "Melawan (emosional)":
            p "Aku tidak akan pergi! Lepaskan aku!"
            narr_center "Tubuh mungil itu berusaha memberontak… namun tangan orang dewasa terlalu kuat."

    # Nikolaos angry
    show expression "images/char/nikolaos/angry.png" at truecenter as nikolaos
    n "Sparta tidak memberi pilihan. Hanya jalan yang benar… atau kehancuran."

    # Fall scene
    scene bg_cliff_day
    with hpunch
    narr_center "Tubuh kecil itu terhempas ke dalam jurang..."
    narr_center "Udara mencambuk wajah, bebatuan berlari di sisi mata."
    narr_center "Namun di dasar jurang… takdir tidak menutup pintu. Anak itu hidup."

    # Back to night (present day)
    scene bg_cliff_night
    with fade

    narr_center "Bertahun-tahun telah berlalu sejak malam kelam itu."
    narr_center "Namun luka Taygetos tak pernah benar-benar sembuh."
    narr_center "Malam ini, di bawah bintang yang sama, langkah seorang mercenary kembali..."
    narr_center "Membawa pertanyaan yang belum terjawab, dan dendam yang belum padam."

    jump ch1_kephallonia
