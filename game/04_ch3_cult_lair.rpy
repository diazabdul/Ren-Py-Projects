# File: 04_ch3_cult_lair.rpy
# Chapter 3: Cult Lair (ritual + Deimos confrontation)

label ch3_cult_lair:

    play music "audio/cult.mp3" fadein 2.0
    scene bg_cult
    with fade

    narr_center "Obor berderet di sepanjang dinding batu. Simbol segitiga emas memantul di atas altar."
    narr_center "Kau melangkah masuk. Suara bisikan memenuhi udara—sebuah ritual berlangsung."
    narr_center "Topeng-topeng emas menoleh ke arahmu, namun hanya satu suara yang terdengar."

    # Cultist muncul
    show expression "images/char/cultist/normal.png" at right as cultist
    c "Akhirnya sang elang kembali ke sarangnya. Tapi elang yang kembali… membawa cakar."

    narr_center "Di balik cahaya obor, satu wajah yang kau kenal berdiri. Saudaramu… Deimos."

    # Deimos muncul
    show expression "images/char/%s/angry.png" % deimos_character at left as deimos
    d "Kau datang jauh-jauh hanya untuk mati di sini?"

    # Pilihan menghadapi cult
    menu:
        "Bagaimana kau menghadapi cult?"
        "Expose (ungkap plot mereka)":
            p "Kebenaran akan terbuka. Yunani harus tahu siapa dalang perang ini."
            narr_center "Beberapa cultist saling berpandangan, ragu. Benih keraguan mulai tumbuh."
        "Stealth (serang diam-diam pemimpin cult)":
            narr_center "Dalam sekejap, pisaumu menyambar. Satu topeng emas jatuh ke lantai."
            narr_center "Bisikan berubah jadi jeritan. Ritual terhenti."
        "Force (tantang mereka secara terbuka)":
            p "Hari ini, aku akan merobek topeng kalian semua!"
            narr_center "Pedangmu terhunus. Obor bergetar oleh teriakan perang."

    # Konfrontasi dengan Deimos
    show expression "images/char/%s/angry.png" % deimos_character at left as deimos
    d "Kau masih terikat keluarga? Keluarga adalah kelemahan. Mereka meninggalkanmu!"
    show expression "images/char/%s/angry.png" % chosen_protagonist at center as protagonist
    p "Mereka mencuri keluargaku. Tapi aku bisa memilih untuk mengakhirinya."

    # Pilihan emosional
    menu:
        "Apa yang kau lakukan dengan Deimos?"
        "Coba selamatkan Deimos":
            show expression "images/char/%s/sad.png" % chosen_protagonist at center as protagonist
            p "Saudaraku… kau bukan alat mereka. Ingat siapa dirimu."
            show expression "images/char/%s/sad.png" % deimos_character at left as deimos
            d "Jangan… panggil aku itu…"
            narr_center "Untuk sesaat, api di matanya redup. Tapi masa depan tetap abu-abu."
            $ saved_deimos = True
        "Lawan Deimos sampai akhir":
            show expression "images/char/%s/angry.png" % chosen_protagonist at center as protagonist
            p "Jika kau memilih jadi musuhku… maka kau akan jatuh bersama mereka!"
            scene bg_cult
            with hpunch
            narr_center "Pedang dan tombak bertabrakan. Topeng-topeng emas menyaksikan duel keluarga."
            narr_center "Darah akhirnya menodai altar."
            $ saved_deimos = False

    # Ending hook
    scene bg_cult
    with fade
    narr_center "Ritual hancur. Para cultist berhamburan, topeng mereka jatuh di tanah."
    if saved_deimos:
        narr_center "Di tengah reruntuhan, kau menatap saudaramu—masih hidup, tapi penuh luka. Jalan panjang masih menanti."
    else:
        narr_center "Di tengah altar berlumuran darah, kau berdiri sendirian. Jalan panjang masih menanti, tapi tanpa keluargamu."

    jump ch4_finale
