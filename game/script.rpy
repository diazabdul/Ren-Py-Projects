# File: 00_base_init.rpy
# Purpose: Base/init only (definitions, variables, assets placeholders, start jump)

# -------- Config (light) --------
define config.rollback_enabled = True
define config.developer = True

# -------- Characters --------
define p = Character("Eagle Bearer", color="#f4d03f")
define m = Character("Myrrine",     color="#58d68d")
define n = Character("Nikolaos",    color="#85c1e9")
define d = Character("Deimos",      color="#ec7063")
define s = Character("Sokrates",    color="#bb8fce")
define c = Character("Cultist",     color="#e74c3c")
define v = Character("Npc",     color="#430700")

# -------- Session Variables (use default, NOT persistent) --------
default chosen_protagonist = "alexios"   # "Kassandra" or "Alexios"
default deimos_character   = "kassandra"  # the opposite of chosen_protagonist
default sided_with = None           # "Sparta" / "Athens" / "Neutral"
default spared_nikolaos = True
default helped_myrrine = True
default saved_deimos = True
default destroyed_cult = 0          # 0..3 (short VN)
default family_united = True
default bgm_on = True

# -------- Asset Placeholders (replace with your files under game/images/) --------
image bg_title  = "images/bg/title_parthenon.png"
image bg_keph   = "images/bg/kephallonia.png"
image bg_battle = "images/bg/peloponnesian_war.png"
image bg_cult   = "images/bg/cult_lair.png"
image bg_cliff  = "images/bg/taygetos_cliff.png"
image bg_cliff_day = "images/bg/taygetos_cliff_day.png"
image bg_cliff_night = "images/bg/taygetos_cliff_night.png"
image bg_home   = "images/bg/naxos_home.png"
image bg_parthenon = "images/bg/parthenon.png"
image bg_taygetos_dawn = "images/bg/taygetos_dawn.png"   # for true ending

image p_neutral = "images/ch/p_neutral.png"
image m_neutral = "images/ch/m_neutral.png"
image n_neutral = "images/ch/n_neutral.png"
image d_neutral = "images/ch/d_neutral.png"
image s_neutral = "images/ch/s_neutral.png"
image c_masked  = "images/ch/c_masked.png"

# Di file init
define narr_center = Character(None,
    what_size=28,
    what_color="#FFFFFF",
    window_yalign=0.5,
    window_xalign=0.5,
    window_background=None)

# Posisi siap pakai (sprite berdiri di bawah layar)
transform left_edge:
    xalign 0.15 yalign 1.0
transform mid_left:     
    xalign 0.38 yalign 1.0
transform mid_right:    
    xalign 0.62 yalign 1.0
transform right_edge:   
    xalign 0.85 yalign 1.0


scene bg_cliff_night
with fade

narr_center "Di bawah langit malam yang dingin, tebing Taygetos berdiri menjulang."
narr_center "Bagi orang Sparta, tebing ini bukan sekadar batu karang. Ia adalah altar tak kasatmata..."
narr_center "Tempat anak-anak diuji, tempat keluarga dipisahkan oleh kehormatan."

# -------- Entry Point (routes to story files you will create, e.g., 01_prologue.rpy) --------
label start:
    scene bg_title
    if bgm_on:
        # play music "audio/lyre_theme.ogg" fadein 1.0
        pass
    jump prologue   # implement this label in your story file (e.g., 01_prologue.rpy)
    # jump ch1_kephallonia  # implement this label in your story file (e.g., 02_ch1_kephallonia.rpy)
    # jump ch2_warfront  # implement this label in your story file (e.g., 03_ch2A_battlefield.rpy)
    # jump ch2_find_mother  # implement this label in your story file (e.g., 03_ch2B_naxos.rpy)
    # jump ch3_cult_lair  # implement this label in your story file (e.g., 04_ch3_cult_lair.rpy)
    # jump ch4_finale  # implement this label in your story file (e.g., 05_ch4_finale.rpy)
