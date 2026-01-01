import streamlit as st
import random
import streamlit.components.v1 as components

# --- KONFIGURACJA STRONY ---
st.set_page_config(page_title="Mafia Manager", page_icon="🕵️‍♀️", layout="wide")

# --- SIDEBAR (WSPARCIE) ---
with st.sidebar:
    st.title("☕ Wesprzyj Twórcę")
    st.write("Podoba Ci się gra? Możesz postawić mi wirtualną kawę, żeby serwery działały szybciej! 😉")
    # PONIŻEJ WKLEJ SWÓJ LINK Z BUYCOFFEE LUB BUYMEACOFFEE
    st.link_button("🎁 Postaw mi kawę", "https://buycoffee.to/hambi")
    st.divider()
    st.info("MAFIA_IRL🕵️‍♀️")

# --- EMOTKI ---
ICONS = {
    'r_mafia': '🔪', 'r_doc': '🚑', 'r_sheriff': '🔫', 'r_cop': '👮‍♂️',
    'r_bm': '🤫', 'r_poison': '🧪', 'r_judge': '⚖️', 'r_cleric': '✝️',
    'r_invest': '🔍', 'r_jester': '🃏', 'r_town': '🏘️'
}

# --- TŁUMACZENIA ---
T = {
    'r_mafia': {'PL': 'Mafia', 'EN': 'Mafia'},
    'r_doc': {'PL': 'Lekarz', 'EN': 'Doctor'},
    'r_sheriff': {'PL': 'Szeryf', 'EN': 'Sheriff'},
    'r_cop': {'PL': 'Policjant', 'EN': 'Cop'},
    'r_bm': {'PL': 'Szantażysta', 'EN': 'Blackmailer'},
    'r_poison': {'PL': 'Truciciel', 'EN': 'Poisoner'},
    'r_judge': {'PL': 'Sędzia', 'EN': 'Judge'},
    'r_cleric': {'PL': 'Kleryk', 'EN': 'Cleric'},
    'r_invest': {'PL': 'Śledczy', 'EN': 'Investigator'},
    'r_jester': {'PL': 'Błazen', 'EN': 'Jester'},
    'r_town': {'PL': 'Obywatel', 'EN': 'Townie'},
    'role_terror': {'PL': '(Terrorysta)', 'EN': '(Terrorist)'},
    
    'h_players': {'PL': '1. Lista Graczy', 'EN': '1. Player List'},
    'btn_add': {'PL': '➕ Dodaj', 'EN': '➕ Add'},
    'btn_remove': {'PL': '➖ Usuń', 'EN': '➖ Remove'},
    'h_roles': {'PL': '2. Role', 'EN': '2. Roles'},
    'h_spec': {'PL': 'Role Specjalne', 'EN': 'Special Roles'},
    'h_settings': {'PL': 'Ustawienia Gry', 'EN': 'Game Settings'},
    'l_timer': {'PL': 'Czas na dyskusję (min):', 'EN': 'Discussion time (min):'},
    'l_sheriff_mode': {'PL': 'Tryb Szeryfa:', 'EN': 'Sheriff Mode:'},
    'opt_safe': {'PL': 'Safe (Tylko Szeryf ginie)', 'EN': 'Safe (Only Sheriff dies)'},
    'opt_classic': {'PL': 'Classic (Obaj giną)', 'EN': 'Classic (Both die)'},
    'l_poison_mode': {'PL': 'Tryb Truciciela:', 'EN': 'Poisoner Mode:'},
    'opt_p_classic': {'PL': 'Classic (Zabija zawsze)', 'EN': 'Classic (Always kills)'},
    'opt_p_cure': {'PL': 'Uleczalny (Lekarz ratuje w noc śmierci)', 'EN': 'Cure Possible'},
    'l_lovers': {'PL': 'Kochankowie', 'EN': 'Lovers'},
    'l_lov_rule': {'PL': 'Śmierć kochanków:', 'EN': 'Lovers death rule:'},
    'opt_lov_always': {'PL': 'Zawsze (Noc i Dzień)', 'EN': 'Always (Night & Day)'},
    'opt_lov_night': {'PL': 'Tylko w Nocy', 'EN': 'Night Only'},
    'l_terrorist': {'PL': 'Terrorysta (Cecha)', 'EN': 'Terrorist (Trait)'},
    'l_terror_rule': {'PL': 'Kto może być Terrorystą?', 'EN': 'Who can be Terrorist?'},
    'opt_t_mix': {'PL': 'Mix (Mafia lub Mieszczanin)', 'EN': 'Mix (Mafia or Townie)'},
    'opt_t_town': {'PL': 'Tylko Mieszczanin (bez roli)', 'EN': 'Townie Only (No role)'},
    'btn_start': {'PL': '🎲 START', 'EN': '🎲 START GAME'},
    
    'expander': {'PL': '📋 POKAŻ ROZPISKĘ RÓL', 'EN': '📋 SHOW ROLES'},
    'reset_btn': {'PL': '🔴 Resetuj Grę', 'EN': '🔴 Reset Game'},
    'reset_conf': {'PL': 'Potwierdź reset:', 'EN': 'Confirm reset:'},
    'yes': {'PL': 'TAK', 'EN': 'YES'},
    'no': {'PL': 'NIE', 'EN': 'NO'},
    
    'h_night': {'PL': 'Noc', 'EN': 'Night'},
    'h_day': {'PL': 'Dzień', 'EN': 'Day'},
    'skills': {'PL': 'Dostępne Umiejętności', 'EN': 'Available Skills'},
    'p_cop': {'PL': '👮 Panel Policjanta', 'EN': '👮 Cop Panel'},
    'p_invest': {'PL': '🔍 Panel Śledczego', 'EN': '🔍 Investigator Panel'},
    'check_role': {'PL': 'Sprawdź rolę:', 'EN': 'Check role:'},
    'check_3': {'PL': 'Wybierz 3 osoby:', 'EN': 'Select 3 people:'},
    'btn_check': {'PL': '🔍 Sprawdź', 'EN': '🔍 Check'},
    'btn_scan': {'PL': '🕵️ Prześwietl', 'EN': '🕵️ Scan'},
    'res_evil': {'PL': 'ZŁO', 'EN': 'EVIL'},
    'res_clean': {'PL': 'CZYSTY', 'EN': 'CLEAN'},
    'res_gr_evil': {'PL': 'W grupie JEST zło! 👿', 'EN': 'Group has EVIL! 👿'},
    'res_gr_clean': {'PL': 'W grupie CZYSTO. ✅', 'EN': 'Group is CLEAN. ✅'},
    'night_dec': {'PL': 'Decyzje nocne:', 'EN': 'Night decisions:'},
    'act_mafia': {'PL': '🔪 Mafia zabija:', 'EN': '🔪 Mafia kills:'},
    'act_doc': {'PL': '🚑 Lekarz ratuje:', 'EN': '🚑 Doc saves:'},
    'act_sheriff': {'PL': '🔫 Szeryf strzela:', 'EN': '🔫 Sheriff shoots:'},
    'act_bm': {'PL': '🤫 Szantażysta:', 'EN': '🤫 Blackmailer:'},
    'act_poison': {'PL': '🧪 Truciciel:', 'EN': '🧪 Poisoner:'},
    'act_cleric': {'PL': '✝️ Kleryk:', 'EN': '✝️ Cleric:'},
    'opt_nobody': {'PL': 'Nikogo', 'EN': 'Nobody'},
    'btn_end_night': {'PL': '🌙 Zatwierdź Noc', 'EN': '🌙 End Night'},
    
    'dead_list': {'PL': '🌅 NOCNI ZMARLI:', 'EN': '🌅 DIED AT NIGHT:'},
    'revived_list': {'PL': '🙌 WRÓCILI DO ŻYWYCH:', 'EN': '🙌 RETURNED TO LIFE:'},
    'all_ok': {'PL': '🌅 Spokojna noc.', 'EN': '🌅 Peaceful night.'},
    'silenced': {'PL': 'jest uciszony!', 'EN': 'is silenced!'},
    'judge_btn': {'PL': '⚖️ Użyj Sędziego (3 Głosy)', 'EN': '⚖️ Use Judge (3 Votes)'},
    'judge_info': {'PL': 'Sędzia użył zdolności.', 'EN': 'Judge used ability.'},
    'judge_dead': {'PL': 'Sędzia nie żyje.', 'EN': 'Judge dead.'},
    
    'vote_lbl': {'PL': 'Kto odpada (Głosowanie)?', 'EN': 'Who is voted out?'},
    'terror_alert': {'PL': '⚠️ TERRORYSTA! Wybierz, kogo zabiera do grobu:', 'EN': '⚠️ TERRORIST! Choose who they take to the grave:'},
    'bomb_lbl': {'PL': '💣 Cel Terrorysty:', 'EN': '💣 Terrorist Target:'},
    'btn_end_day': {'PL': '🌑 Zakończ Dzień', 'EN': '🌑 End Day'},
    
    'l_start': {'PL': '🏁 Gra rozpoczęta!', 'EN': '🏁 Game Started!'},
    'l_revive': {'PL': 'wskrzesił (bomba rozbrojona)', 'EN': 'revived (bomb defused)'},
    'l_poison': {'PL': 'zatruł', 'EN': 'poisoned'},
    'l_silence': {'PL': 'uciszył', 'EN': 'silenced'},
    'l_doc': {'PL': 'Lekarz uratował', 'EN': 'Doc saved'},
    'l_sh_kill': {'PL': 'Szeryf zastrzelił', 'EN': 'Sheriff shot'},
    'l_sh_fail': {'PL': 'Szeryf trafił niewinnego', 'EN': 'Sheriff shot innocent'},
    'l_sh_guilt': {'PL': 'popełnia samobójstwo z winy', 'EN': 'commits suicide out of guilt'},
    'l_sh_safe': {'PL': 'Szeryf ocalał (Lekarz)', 'EN': 'Sheriff saved (Doc)'},
    'l_innocent_safe': {'PL': 'Niewinny przeżył (Safe Mode)', 'EN': 'Innocent survived (Safe Mode)'},
    'l_mafia_kill': {'PL': 'zginął od Mafii', 'EN': 'killed by Mafia'},
    'l_poison_die': {'PL': 'zmarł od trucizny', 'EN': 'died of poison'},
    'l_poison_cure': {'PL': 'Lekarz zneutralizował truciznę', 'EN': 'Doc neutralized poison'},
    'l_lynch': {'PL': 'wygłosowany', 'EN': 'voted out'},
    'l_no_lynch': {'PL': 'Nikogo nie wygłosowano', 'EN': 'No one voted out'},
    'l_love': {'PL': 'popełnia samobójstwo z miłości', 'EN': 'commits suicide (Love)'},
    'l_terror_boom': {'PL': '💣 TERRORYSTA DETONUJE! Zabiera:', 'EN': '💣 TERRORIST DETONATES! Takes:'},
    
    'win_jester': {'PL': '🃏 BŁAZEN WYGRYWA!', 'EN': '🃏 JESTER WINS!'},
    'win_town': {'PL': '🏆 MIASTO WYGRYWA!', 'EN': '🏆 TOWN WINS!'},
    'win_mafia': {'PL': '👿 MAFIA WYGRYWA!', 'EN': '👿 MAFIA WINS!'}
}

# --- CSS ---
st.markdown("""
    <style>
    .big-font { font-size:20px !important; }
    .stButton>button { width: 100%; border-radius: 8px; }
    .tiles-wrapper { display: flex; gap: 15px; flex-wrap: wrap; margin-bottom: 20px; justify-content: center; padding: 15px; background: rgba(255,255,255,0.05); border-radius: 12px; border: 1px solid rgba(255,255,255,0.1); }
    .role-tile-box { width: 100px; height: 85px; border-radius: 10px; display: flex; flex-direction: column; align-items: center; justify-content: center; color: white; font-weight: bold; text-align: center; box-shadow: 0 4px 6px rgba(0,0,0,0.3); border: 2px solid rgba(255,255,255,0.1); }
    .tile-label { font-size: 10px; margin-top: 5px; text-transform: uppercase; letter-spacing: 1px; }
    .tile-icon { font-size: 28px; }
    .rt-mafia { background: linear-gradient(135deg, #b71c1c, #d32f2f); }
    .rt-doc { background: linear-gradient(135deg, #1b5e20, #2e7d32); }
    .rt-sheriff { background: linear-gradient(135deg, #e65100, #f57c00); }
    .rt-cop { background: linear-gradient(135deg, #0d47a1, #1565c0); }
    .rt-blackmailer { background: linear-gradient(135deg, #263238, #37474f); }
    .rt-poisoner { background: linear-gradient(135deg, #558b2f, #33691e); }
    .rt-judge { background: linear-gradient(135deg, #fbc02d, #f57f17); }
    .rt-cleric { background: linear-gradient(135deg, #00bcd4, #0097a7); }
    .rt-investigator { background: linear-gradient(135deg, #5c6bc0, #3949ab); }
    .rt-disabled { background: #2c2c2c !important; color: #666 !important; border-color: #444 !important; opacity: 0.6; cursor: not-allowed; }
    .roster-card { background-color: #f0f2f6; padding: 8px; border-radius: 5px; margin-bottom: 8px; border-left: 5px solid #ccc; font-size: 0.9em; }
    .roster-alive { border-left-color: #4caf50; }
    .roster-dead { border-left-color: #f44336; opacity: 0.6; background-color: #e0e0e0; text-decoration: line-through; }
    .roster-role { font-size: 0.85em; font-weight: bold; color: #555; text-decoration: none !important; }
    .death-box { background-color: #ffebee; border: 2px solid #ffcdd2; border-radius: 10px; padding: 10px; text-align: center; margin-bottom: 5px; }
    .revived-box { background-color: #e8f5e9; border: 2px solid #a5d6a7; border-radius: 10px; padding: 10px; text-align: center; margin-bottom: 5px; }
    .silence-box { background-color: #37474f; border: 2px solid #263238; border-radius: 10px; padding: 15px; text-align: center; margin-bottom: 20px; color: #eceff1; font-weight: bold; }
    .win-banner { padding: 30px; border-radius: 15px; text-align: center; margin-bottom: 20px; color: white; box-shadow: 0 0 20px rgba(0,0,0,0.5); }
    .win-town { background: linear-gradient(135deg, #43a047, #2e7d32); border: 4px solid #a5d6a7; }
    .win-mafia { background: linear-gradient(135deg, #c62828, #b71c1c); border: 4px solid #ef9a9a; }
    .win-jester { background: linear-gradient(135deg, #ab47bc, #8e24aa); border: 4px solid #e1bee7; }
    </style>
    """, unsafe_allow_html=True)

# --- STAN ---
if 'game_started' not in st.session_state: st.session_state.game_started = False
if 'players' not in st.session_state: st.session_state.players = []
if 'logs' not in st.session_state: st.session_state.logs = []
if 'day_count' not in st.session_state: st.session_state.day_count = 1
if 'is_night' not in st.session_state: st.session_state.is_night = False
if 'night_victims' not in st.session_state: st.session_state.night_victims = []
if 'revived_players' not in st.session_state: st.session_state.revived_players = []
if 'silencer_used' not in st.session_state: st.session_state.silencer_used = False
if 'sheriff_shot_used' not in st.session_state: st.session_state.sheriff_shot_used = False
if 'poisoner_used' not in st.session_state: st.session_state.poisoner_used = False
if 'judge_used' not in st.session_state: st.session_state.judge_used = False
if 'cleric_used' not in st.session_state: st.session_state.cleric_used = False
if 'investigator_used' not in st.session_state: st.session_state.investigator_used = False
if 'silenced_player' not in st.session_state: st.session_state.silenced_player = None
if 'poison_schedule' not in st.session_state: st.session_state.poison_schedule = []
if 'day_timer_val' not in st.session_state: st.session_state.day_timer_val = 5
if 'sheriff_mode' not in st.session_state: st.session_state.sheriff_mode = "Safe"
if 'poison_mode' not in st.session_state: st.session_state.poison_mode = "Classic"
if 'jester_won' not in st.session_state: st.session_state.jester_won = False
if 'setup_names' not in st.session_state: st.session_state.setup_names = ["P1", "P2", "P3", "P4", "P5", "P6"]
if 'reset_confirm' not in st.session_state: st.session_state.reset_confirm = False
if 'lang' not in st.session_state: st.session_state.lang = 'PL'
if 'lovers_rule' not in st.session_state: st.session_state.lovers_rule = 'Always'

# --- FUNKCJE ---
def txt(key):
    return T[key][st.session_state.lang]

def full_role(key):
    return f"{ICONS[key]} {T[key][st.session_state.lang]}"

def simple_role(key):
    return T[key][st.session_state.lang]

def get_help_text(lang):
    if lang == 'PL':
        return """
        ### 📖 Zasady i Role
        
        **Cel Gry:**
        * 🏘️ **Miasto:** Wyeliminować całą Mafię.
        * 🔪 **Mafia:** Doprowadzić do sytuacji, gdy liczba Mafii jest równa lub większa od liczby Mieszczan.
        * 🃏 **Błazen:** Zostać wygłosowanym w trakcie dnia.

        ---
        
        ### 🎭 Opis Ról
        * **🔪 Mafia:** Budzi się w nocy i wybiera jedną ofiarę do zabicia.
        * **🚑 Lekarz:** Wybiera jedną osobę, którą chroni przed atakiem Mafii lub strzałem Szeryfa.
        * **🔫 Szeryf:** Może zastrzelić podejrzanego.
            * *Safe Mode:* Jeśli trafi niewinnego -> Szeryf ginie (samobójstwo), niewinny żyje.
            * *Classic Mode:* Jeśli trafi niewinnego -> Giną obaj.
        * **👮‍♂️ Policjant:** Sprawdza jedną osobę w nocy. Dostaje wynik: "ZŁO" (Mafia/Szantażysta/Truciciel) lub "CZYSTY" (Reszta).
        * **🤫 Szantażysta (Blackmailer):** Wybiera osobę, która nie może mówić w trakcie dnia.
        * **🧪 Truciciel (Poisoner):** Zatruwa ofiarę. Ofiara ginie na koniec NASTĘPNEJ nocy (opóźniony zapłon).
        * **⚖️ Sędzia:** Raz na grę może sprawić, że jego głos w dzień liczy się potrójnie.
        * **✝️ Kleryk:** Może raz na grę wskrzesić martwego gracza. Jeśli wskrzesi Terrorystę, ten traci bombę.
        * **🔍 Śledczy:** Sprawdza grupę 3 osób. Dowiaduje się, czy w tej grupie jest KTOKOLWIEK zły (bez wskazywania kto).
        * **💣 Terrorysta (Cecha):** Jeśli zostanie wygłosowany w dzień, zabiera ze sobą do grobu jedną wybraną osobę.
        * **❤ Kochankowie:** Jeśli jeden z nich zginie (w nocy lub w dzień), drugi popełnia samobójstwo z żalu.
        """
    else:
        return """
        ### 📖 Rules & Roles
        
        **Objective:**
        * 🏘️ **Town:** Eliminate all Mafia members.
        * 🔪 **Mafia:** Outnumber or equal the Town population.
        * 🃏 **Jester:** Get voted out during the day.

        ---
        
        ### 🎭 Role Descriptions
        * **🔪 Mafia:** Wakes up at night to kill one victim.
        * **🚑 Doctor:** Protects one person from Mafia attack or Sheriff shot.
        * **🔫 Sheriff:** Can shoot a suspect.
            * *Safe Mode:* If shoots innocent -> Sheriff dies (suicide), innocent lives.
            * *Classic Mode:* If shoots innocent -> Both die.
        * **👮‍♂️ Cop:** Checks one person. Result: "EVIL" (Mafia/Blackmailer/Poisoner) or "CLEAN" (Others).
        * **🤫 Blackmailer:** Silences one person (they cannot speak during the day).
        * **🧪 Poisoner:** Poisons a victim. They die at the end of the NEXT night.
        * **⚖️ Judge:** Once per game, their vote counts as 3.
        * **✝️ Cleric:** Can revive a dead player once. If Terrorist is revived, they lose the bomb.
        * **🔍 Investigator:** Checks a group of 3 people. Learns if there is ANY evil in the group.
        * **💣 Terrorist (Trait):** If voted out during the day, they take one person with them to the grave.
        * **❤ Lovers:** If one dies (night or day), the other commits suicide.
        """

def kill_player(name, reason, phase, lovers_rule):
    player = next((p for p in st.session_state.players if p['name'] == name), None)
    if not player or not player['is_alive']: return
    player['is_alive'] = False
    st.session_state.logs.append(f"💀 {phase}: {name} {reason}")
    if phase in ["Noc", "Night"]: st.session_state.night_victims.append(player)
    
    partner_name = player.get('lover_partner')
    if partner_name:
        partner = next((p for p in st.session_state.players if p['name'] == partner_name), None)
        l_rule = lovers_rule
        should_die = False
        if l_rule == "Always": should_die = True
        elif l_rule == "Night Only" and phase in ["Noc", "Night"]: should_die = True
        
        if should_die and partner and partner['is_alive']:
            reason_suicide = txt('l_love')
            st.session_state.logs.append(f"💔 **LOVE:** {partner_name} {reason_suicide} ({name})!")
            kill_player(partner_name, reason_suicide, phase, lovers_rule)

def start_game(counts, flags, timer, s_mode, p_mode, l_rule, t_rule):
    names = [n for n in st.session_state.setup_names if n.strip()]
    roles = []
    
    curr_mafia = counts['mafia']
    if flags['bm']:
        if curr_mafia > 0: roles.append('r_bm'); curr_mafia -= 1
        else: st.error("Error: Need 1 Mafia for Blackmailer"); return
    
    if flags['poison']:
        if curr_mafia > 0: roles.append('r_poison'); curr_mafia -= 1
        else: roles.append('r_poison')

    roles.extend(['r_mafia'] * curr_mafia)
    roles.extend(['r_doc'] * counts['doc'])
    roles.extend(['r_sheriff'] * counts['sheriff'])
    roles.extend(['r_cop'] * counts['cop'])
    if flags['jester']: roles.append('r_jester')
    if flags['judge']: roles.append('r_judge')
    if flags['cleric']: roles.append('r_cleric')
    if flags['invest']: roles.append('r_invest')
    
    needed = len(names) - len(roles)
    if needed < 0: st.error(f"Error: Not enough players! ({len(names)} players, {len(roles)} roles)"); return
    roles.extend(['r_town'] * needed)
    random.shuffle(roles)
    
    st.session_state.players = []
    for name, r_key in zip(names, roles):
        st.session_state.players.append({'name': name, 'role_key': r_key, 'is_alive': True, 'lover_partner': None, 'is_terrorist': False})
    
    if flags['terror']:
        candidates = []
        if t_rule == "Mix":
            candidates = [p for p in st.session_state.players if p['role_key'] in ['r_mafia', 'r_town']]
        else:
            candidates = [p for p in st.session_state.players if p['role_key'] == 'r_town']
        
        if candidates:
            t_player = random.choice(candidates)
            t_player['is_terrorist'] = True
        else:
            st.warning("Warning: No suitable candidate for Terrorist trait.")

    if flags['lovers'] and len(names) >= 2:
        idx = random.sample(range(len(names)), 2)
        p1, p2 = st.session_state.players[idx[0]], st.session_state.players[idx[1]]
        p1['lover_partner'] = p2['name']; p2['lover_partner'] = p1['name']
    
    st.session_state.lovers_rule = l_rule
    st.session_state.game_started = True
    st.session_state.day_count = 1
    st.session_state.is_night = True
    st.session_state.night_victims = []
    st.session_state.revived_players = []
    st.session_state.silencer_used = False
    st.session_state.sheriff_shot_used = False
    st.session_state.poisoner_used = False
    st.session_state.judge_used = False
    st.session_state.cleric_used = False
    st.session_state.investigator_used = False
    st.session_state.silenced_player = None
    st.session_state.poison_schedule = []
    st.session_state.jester_won = False
    st.session_state.reset_confirm = False
    st.session_state.day_timer_val = timer
    st.session_state.sheriff_mode = s_mode
    st.session_state.poison_mode = p_mode
    st.session_state.logs = [txt('l_start')]
    st.rerun()

def reset_game():
    st.session_state.game_started = False
    st.session_state.players = []
    st.session_state.logs = []
    st.session_state.reset_confirm = False
    st.rerun()

def render_timer(minutes):
    seconds = minutes * 60
    timer_html = f"""<div style="border:2px solid #e65100;border-radius:10px;padding:10px;text-align:center;background-color:#fff3e0;color:#e65100;font-family:monospace;font-weight:bold;font-size:24px;margin-bottom:20px;">⏳ <span id="time">{minutes}:00</span></div><script>var duration={seconds};var display=document.querySelector('#time');var timer=duration,minutes,seconds;var interval=setInterval(function(){{minutes=parseInt(timer/60,10);seconds=parseInt(timer%60,10);minutes=minutes<10?"0"+minutes:minutes;seconds=seconds<10?"0"+seconds:seconds;display.textContent=minutes+":"+seconds;if(--timer<0){{clearInterval(interval);display.textContent="STOP!";display.style.color="red";}}}},1000);</script>"""
    components.html(timer_html, height=80)

# --- START UI ---
# Układ 3 kolumn: Język | Tytuł | Info Button
col_lang, col_title, col_info = st.columns([1, 4, 1])

with col_lang:
    lang_sel = st.selectbox("Language", ["PL", "EN"], label_visibility="collapsed")
    if lang_sel != st.session_state.lang:
        st.session_state.lang = lang_sel
        st.rerun()

with col_title:
    st.title("🕵️‍♀️ Mafia Manager")

# PRZYCISK INFO (POPOVER)
with col_info:
    # Stylizowany przycisk info
    with st.popover("ℹ️ " + ("Info" if st.session_state.lang == 'EN' else "Zasady")):
        st.markdown(get_help_text(st.session_state.lang))

l = st.session_state.lang

if not st.session_state.game_started:
    st.header(txt('h_players'))
    for i, name in enumerate(st.session_state.setup_names):
        st.session_state.setup_names[i] = st.text_input(f"P{i+1}", value=name, key=f"p_{i}")
    c1, c2 = st.columns(2)
    if c1.button(txt('btn_add')): st.session_state.setup_names.append(f"P{len(st.session_state.setup_names)+1}"); st.rerun()
    if c2.button(txt('btn_remove')): 
        if len(st.session_state.setup_names)>0: st.session_state.setup_names.pop(); st.rerun()
    
    st.divider()
    st.header(txt('h_roles'))
    c1, c2, c3, c4 = st.columns(4)
    n_mafia = c1.number_input(full_role('r_mafia'), 1, 5, 2)
    n_doc = c2.number_input(full_role('r_doc'), 0, 2, 1)
    n_sheriff = c3.number_input(full_role('r_sheriff'), 0, 2, 1)
    n_cop = c4.number_input(full_role('r_cop'), 0, 2, 1)
    
    st.subheader(txt('h_spec'))
    cc1, cc2, cc3 = st.columns(3)
    has_bm = cc1.checkbox(full_role('r_bm'), value=False)
    has_poison = cc2.checkbox(full_role('r_poison'), value=False) 
    has_jes = cc3.checkbox(full_role('r_jester'), value=False)
    
    cc4, cc5, cc6 = st.columns(3)
    has_judge = cc4.checkbox(full_role('r_judge'), value=False)
    has_cleric = cc5.checkbox(full_role('r_cleric'), value=False)
    has_investigator = cc6.checkbox(full_role('r_invest'), value=False)
    
    st.divider()
    st.subheader(txt('h_settings'))
    timer_minutes = st.select_slider(txt('l_timer'), options=[1, 2, 3, 5, 10], value=5)
    
    s_mode_sel = txt('opt_safe')
    if n_sheriff > 0:
        st.write("---")
        s_mode_sel = st.radio(txt('l_sheriff_mode'), [txt('opt_safe'), txt('opt_classic')])
    
    p_mode_sel = "Classic"
    if has_poison:
        st.write("---")
        p_mode_sel = st.radio(txt('l_poison_mode'), [txt('opt_p_classic'), txt('opt_p_cure')])
    
    st.write("---")
    has_lov = st.checkbox(txt('l_lovers'), value=True)
    l_rule_sel = "Always"
    if has_lov:
        lr_choice = st.radio(txt('l_lov_rule'), [txt('opt_lov_always'), txt('opt_lov_night')])
        l_rule_sel = "Always" if lr_choice == txt('opt_lov_always') else "Night Only"
    
    st.write("---")
    has_terror = st.checkbox(txt('l_terrorist'), value=False)
    t_rule_sel = "Town"
    if has_terror:
        t_choice = st.radio(txt('l_terror_rule'), [txt('opt_t_mix'), txt('opt_t_town')])
        t_rule_sel = "Mix" if t_choice == txt('opt_t_mix') else "Town"

    st.write("---")
    if st.button(txt('btn_start'), type="primary"):
        counts = {'mafia': n_mafia, 'doc': n_doc, 'sheriff': n_sheriff, 'cop': n_cop}
        flags = {'bm': has_bm, 'poison': has_poison, 'jester': has_jes, 'judge': has_judge, 'cleric': has_cleric, 'invest': has_investigator, 'lovers': has_lov, 'terror': has_terror}
        s_logic = "Safe" if s_mode_sel == txt('opt_safe') else "Classic"
        p_logic = "Classic" if p_mode_sel == txt('opt_p_classic') else "Cure"
        start_game(counts, flags, timer_minutes, s_logic, p_logic, l_rule_sel, t_rule_sel)

# --- GAME UI ---
else:
    rule = st.session_state.lovers_rule
    alive = [p for p in st.session_state.players if p['is_alive']]
    alive_names = [p['name'] for p in alive]
    dead_names = [p['name'] for p in st.session_state.players if not p['is_alive']]
    
    day_str = txt('h_night') if st.session_state.is_night else txt('h_day')
    
    with st.expander(txt('expander'), expanded=False):
        cols = st.columns(4)
        for i, p in enumerate(st.session_state.players):
            with cols[i%4]:
                style = "roster-alive" if p['is_alive'] else "roster-dead"
                icon = "❤️" if p['is_alive'] else "💀"
                r_k = p['role_key']
                r_col = "#333"
                if r_k in ['r_mafia', 'r_bm', 'r_poison']: r_col = "#d32f2f"
                elif r_k in ['r_sheriff', 'r_cop', 'r_doc']: r_col = "#1976d2"
                elif r_k == 'r_jester': r_col = "#9c27b0"
                elif r_k == 'r_judge': r_col = "#fbc02d"
                elif r_k == 'r_cleric': r_col = "#00bcd4"
                elif r_k == 'r_invest': r_col = "#5c6bc0"
                lov = f"<br><span style='color:#e91e63; font-size:0.8em'>❤ {p['lover_partner']}</span>" if p['lover_partner'] else ""
                
                terror_str = ""
                if p.get('is_terrorist'):
                    terror_str = f" 💣{txt('role_terror')}"
                
                st.markdown(f"<div class='roster-card {style}'><div>{icon} <b>{p['name']}</b></div><div class='roster-role' style='color:{r_col}'>{full_role(r_k)}{terror_str}</div>{lov}</div>", unsafe_allow_html=True)

    cleric_alive = any(p['is_alive'] and p['role_key'] == 'r_cleric' for p in st.session_state.players)
    jester_alive = any(p['is_alive'] and p['role_key'] == 'r_jester' for p in st.session_state.players)
    mafia_count = len([p for p in alive if p['role_key'] in ['r_mafia', 'r_bm', 'r_poison']])
    town_count = len(alive) - mafia_count
    
    winner = None
    if st.session_state.jester_won: winner = "JESTER"
    elif mafia_count == 0 and len(st.session_state.players) > 0: winner = "TOWN"
    elif mafia_count >= town_count and len(st.session_state.players) > 0:
        if jester_alive: winner = None
        elif cleric_alive and mafia_count == town_count: winner = None
        else: winner = "MAFIA"
    
    if winner:
        st.markdown("<br>", unsafe_allow_html=True)
        if winner == "JESTER": st.markdown(f"<div class='win-banner win-jester'><h1>{txt('win_jester')}</h1></div>", unsafe_allow_html=True)
        elif winner == "TOWN": st.markdown(f"<div class='win-banner win-town'><h1>{txt('win_town')}</h1></div>", unsafe_allow_html=True)
        elif winner == "MAFIA": st.markdown(f"<div class='win-banner win-mafia'><h1>{txt('win_mafia')}</h1></div>", unsafe_allow_html=True)
        st.divider()
        if not st.session_state.reset_confirm:
            if st.button(txt('reset_btn')): st.session_state.reset_confirm = True; st.rerun()
        else:
            st.warning(txt('reset_conf'))
            c1, c2 = st.columns(2)
            if c1.button(txt('yes')): reset_game()
            if c2.button(txt('no')): st.session_state.reset_confirm = False; st.rerun()

    if not winner:
        # ROLE CHECKS
        doc_alive = any(p['is_alive'] and p['role_key'] == 'r_doc' for p in st.session_state.players)
        cop_alive = any(p['is_alive'] and p['role_key'] == 'r_cop' for p in st.session_state.players)
        sheriff_alive = any(p['is_alive'] and p['role_key'] == 'r_sheriff' for p in st.session_state.players)
        bm_alive = any(p['is_alive'] and p['role_key'] == 'r_bm' for p in st.session_state.players)
        poison_alive = any(p['is_alive'] and p['role_key'] == 'r_poison' for p in st.session_state.players)
        judge_alive = any(p['is_alive'] and p['role_key'] == 'r_judge' for p in st.session_state.players)
        cleric_alive_now = any(p['is_alive'] and p['role_key'] == 'r_cleric' for p in st.session_state.players)
        invest_alive = any(p['is_alive'] and p['role_key'] == 'r_invest' for p in st.session_state.players)
        mafia_alive = (mafia_count > 0)
        
        can_sheriff = sheriff_alive and not st.session_state.sheriff_shot_used
        can_bm = bm_alive and not st.session_state.silencer_used
        can_poison = poison_alive and not st.session_state.poisoner_used
        can_judge = judge_alive and not st.session_state.judge_used
        can_cleric = cleric_alive_now and not st.session_state.cleric_used
        can_invest = invest_alive and not st.session_state.investigator_used
        
        st.header(f"📅 {day_str} {st.session_state.day_count}")

        if st.session_state.is_night:
            st.subheader(txt('skills'))
            tiles = '<div class="tiles-wrapper">'
            def add_tile(cls, rk): 
                icon = ICONS[rk]
                name = simple_role(rk)
                return f'<div class="role-tile-box {cls}"><div class="tile-icon">{icon}</div><div class="tile-label">{name}</div></div>'
            
            c_m = "rt-mafia" if mafia_alive else "rt-disabled"
            tiles += add_tile(c_m, 'r_mafia')
            if any(p['role_key'] == 'r_doc' for p in st.session_state.players): tiles += add_tile("rt-doc" if doc_alive else "rt-disabled", 'r_doc')
            if any(p['role_key'] == 'r_sheriff' for p in st.session_state.players): tiles += add_tile("rt-sheriff" if can_sheriff else "rt-disabled", 'r_sheriff')
            if any(p['role_key'] == 'r_cop' for p in st.session_state.players): tiles += add_tile("rt-cop" if cop_alive else "rt-disabled", 'r_cop')
            if any(p['role_key'] == 'r_bm' for p in st.session_state.players): tiles += add_tile("rt-blackmailer" if can_bm else "rt-disabled", 'r_bm')
            if any(p['role_key'] == 'r_poison' for p in st.session_state.players): tiles += add_tile("rt-poisoner" if can_poison else "rt-disabled", 'r_poison')
            if any(p['role_key'] == 'r_cleric' for p in st.session_state.players): tiles += add_tile("rt-cleric" if can_cleric else "rt-disabled", 'r_cleric')
            if any(p['role_key'] == 'r_invest' for p in st.session_state.players): tiles += add_tile("rt-investigator" if can_invest else "rt-disabled", 'r_invest')
            tiles += '</div>'
            st.markdown(tiles, unsafe_allow_html=True)

            if any(p['role_key'] == 'r_cop' for p in st.session_state.players):
                st.markdown("---")
                st.subheader(txt('p_cop'))
                cc1, cc2 = st.columns([3, 1])
                sel_target = cc1.selectbox(txt('check_role'), [txt('opt_nobody')] + alive_names, disabled=not cop_alive, key="cop_k")
                if cc2.button(txt('btn_check'), disabled=(not cop_alive or sel_target==txt('opt_nobody')), key="cop_b"):
                    tgt = next((p for p in st.session_state.players if p['name'] == sel_target), None)
                    if tgt['role_key'] in ["r_mafia", "r_bm", "r_poison"]:
                        st.error(f"{sel_target}: {txt('res_evil')} 👿")
                        st.session_state.logs.append(f"👮 {full_role('r_cop')} -> {sel_target}: {txt('res_evil')}")
                    else:
                        st.success(f"{sel_target}: {txt('res_clean')} ✅")
                        st.session_state.logs.append(f"👮 {full_role('r_cop')} -> {sel_target}: {txt('res_clean')}")

            if any(p['role_key'] == 'r_invest' for p in st.session_state.players):
                st.markdown("---")
                st.subheader(txt('p_invest'))
                ci1, ci2 = st.columns([3, 1])
                inv_targets = ci1.multiselect(txt('check_3'), alive_names, disabled=not can_invest, key="inv_k")
                if ci2.button(txt('btn_scan'), disabled=(not can_invest or len(inv_targets) != 3), key="inv_b"):
                    st.session_state.investigator_used = True
                    found_evil = False
                    for t_name in inv_targets:
                        p_obj = next((p for p in st.session_state.players if p['name'] == t_name), None)
                        if p_obj['role_key'] in ["r_mafia", "r_bm", "r_poison"]: found_evil = True; break
                    if found_evil:
                        st.error(txt('res_gr_evil'))
                        st.session_state.logs.append(f"🔍 {full_role('r_invest')} -> {inv_targets}: {txt('res_evil')}")
                    else:
                        st.success(txt('res_gr_clean'))
                        st.session_state.logs.append(f"🔍 {full_role('r_invest')} -> {inv_targets}: {txt('res_clean')}")

            st.markdown("---")
            with st.form("night_form"):
                st.write(txt('night_dec'))
                c1, c2 = st.columns(2)
                mafia_tgt = c1.selectbox(txt('act_mafia'), [txt('opt_nobody')] + alive_names, disabled=not mafia_alive)
                doc_tgt = c2.selectbox(txt('act_doc'), [txt('opt_nobody')] + alive_names, disabled=not doc_alive)
                c3, c4 = st.columns(2)
                sheriff_tgt = c3.selectbox(txt('act_sheriff'), [txt('opt_nobody')] + alive_names, disabled=not can_sheriff)
                bm_tgt = c4.selectbox(txt('act_bm'), [txt('opt_nobody')] + alive_names, disabled=not can_bm)
                p_tgt = txt('opt_nobody')
                if any(p['role_key'] == 'r_poison' for p in st.session_state.players):
                    st.markdown("---")
                    p_tgt = st.selectbox(txt('act_poison'), [txt('opt_nobody')] + alive_names, disabled=not can_poison)
                k_tgt = txt('opt_nobody')
                if any(p['role_key'] == 'r_cleric' for p in st.session_state.players):
                    st.markdown("---")
                    k_tgt = st.selectbox(txt('act_cleric'), [txt('opt_nobody')] + dead_names, disabled=not can_cleric)

                if st.form_submit_button(txt('btn_end_night')):
                    st.session_state.logs.append(f"--- 🌙 {txt('h_night')} {st.session_state.day_count} ---")
                    st.session_state.night_victims = []
                    st.session_state.revived_players = []
                    st.session_state.silenced_player = None
                    
                    if k_tgt != txt('opt_nobody'):
                        st.session_state.cleric_used = True
                        p_obj = next((p for p in st.session_state.players if p['name'] == k_tgt), None)
                        if p_obj: 
                            p_obj['is_alive'] = True
                            if p_obj.get('is_terrorist'):
                                p_obj['is_terrorist'] = False
                            st.session_state.revived_players.append(p_obj)
                            st.session_state.logs.append(f"✝️ {full_role('r_cleric')} {txt('l_revive')}: {k_tgt}!")

                    if p_tgt != txt('opt_nobody'):
                        st.session_state.poisoner_used = True
                        death_turn = st.session_state.day_count + 1
                        st.session_state.poison_schedule.append({'name': p_tgt, 'kill_turn': death_turn})
                        st.session_state.logs.append(f"🧪 {full_role('r_poison')} {txt('l_poison')}: {p_tgt}")

                    if bm_tgt != txt('opt_nobody'):
                        st.session_state.silencer_used = True
                        st.session_state.silenced_player = bm_tgt
                        st.session_state.logs.append(f"🤫 {full_role('r_bm')} {txt('l_silence')}: {bm_tgt}")
                    
                    if sheriff_tgt != txt('opt_nobody'):
                        t = next((p for p in st.session_state.players if p['name'] == sheriff_tgt), None)
                        shot_burned = True
                        if t['role_key'] in ["r_mafia", "r_bm", "r_poison", "r_jester"]:
                            if sheriff_tgt == doc_tgt:
                                st.session_state.logs.append(f"🛡️ {txt('l_doc')} {sheriff_tgt}!")
                            else:
                                st.session_state.logs.append(f"🔫 {txt('l_sh_kill')} {sheriff_tgt} ({full_role(t['role_key'])})!")
                                kill_player(sheriff_tgt, txt('l_sh_kill'), day_str, rule)
                        else:
                            st.session_state.logs.append(f"🔫 {txt('l_sh_fail')} ({sheriff_tgt})!")
                            if st.session_state.sheriff_mode == "Classic":
                                if sheriff_tgt == doc_tgt: st.session_state.logs.append(f"🛡️ {txt('l_doc')} {sheriff_tgt}!")
                                else: kill_player(sheriff_tgt, txt('l_sh_fail'), day_str, rule)
                            else:
                                st.session_state.logs.append(f"🛡️ {txt('l_innocent_safe')}")
                            s_real = next((p for p in st.session_state.players if p['role_key'] == 'r_sheriff' and p['is_alive']), None)
                            if s_real:
                                if s_real['name'] == doc_tgt:
                                    st.session_state.logs.append(f"❤️‍🩹 {txt('l_sh_safe')}")
                                    shot_burned = False
                                else:
                                    st.session_state.logs.append(f"💀 {txt('l_sh_guilt')}")
                                    kill_player(s_real['name'], txt('l_sh_guilt'), day_str, rule)
                        if shot_burned:
                            st.session_state.sheriff_shot_used = True
                    
                    if mafia_tgt != txt('opt_nobody'):
                        v = next((p for p in st.session_state.players if p['name'] == mafia_tgt), None)
                        if v and v['is_alive']:
                            if mafia_tgt == doc_tgt:
                                if mafia_tgt != sheriff_tgt:
                                    st.session_state.logs.append(f"🛡️ {txt('l_doc')} {mafia_tgt}!")
                            else:
                                kill_player(mafia_tgt, txt('l_mafia_kill'), day_str, rule)

                    c_turn = st.session_state.day_count
                    for p_item in st.session_state.poison_schedule[:]:
                        if p_item['kill_turn'] == c_turn:
                            v_name = p_item['name']
                            is_cured = (st.session_state.poison_mode == "Cure" and v_name == doc_tgt)
                            if is_cured:
                                st.session_state.logs.append(f"💊 {txt('l_poison_cure')} ({v_name})!")
                                st.session_state.poison_schedule.remove(p_item)
                            else:
                                v = next((p for p in st.session_state.players if p['name'] == v_name), None)
                                if v and v['is_alive']:
                                    kill_player(v_name, txt('l_poison_die'), day_str, rule)
                                    st.session_state.logs.append(f"🧪 {txt('l_poison_die')}: {v_name}!")
                    
                    st.session_state.is_night = False
                    st.rerun()

        else: # DAY
            if st.session_state.revived_players:
                st.success(txt('revived_list'))
                cols = st.columns(len(st.session_state.revived_players))
                for i, p in enumerate(st.session_state.revived_players):
                    with cols[i]:
                        st.markdown(f"<div class='revived-box'><b>{p['name']}</b><br><i>{full_role(p['role_key'])}</i></div>", unsafe_allow_html=True)

            if st.session_state.night_victims:
                st.warning(txt('dead_list'))
                cols = st.columns(len(st.session_state.night_victims))
                for i, v in enumerate(st.session_state.night_victims):
                    with cols[i]: st.markdown(f"<div class='death-box'><b>{v['name']}</b><br><i>{full_role(v['role_key'])}</i></div>", unsafe_allow_html=True)
            
            if not st.session_state.night_victims and not st.session_state.revived_players:
                st.success(txt('all_ok'))
                
            if st.session_state.silenced_player:
                st.markdown(f"<div class='silence-box'>🤫 {st.session_state.silenced_player} {txt('silenced')}</div>", unsafe_allow_html=True)
            
            render_timer(st.session_state.day_timer_val)

            if any(p['role_key'] == 'r_judge' for p in st.session_state.players):
                st.markdown("---")
                if can_judge:
                    if st.button(txt('judge_btn'), type="primary"):
                        st.session_state.judge_used = True
                        st.session_state.logs.append(f"⚖️ {full_role('r_judge')} -> 3x Vote!")
                        st.rerun()
                elif judge_alive:
                    st.caption(txt('judge_info'))
                else:
                    st.caption(txt('judge_dead'))

            st.divider()
            
            # --- ZMIANA: USUNIĘTO st.form DLA DNIA ---
            vote = st.selectbox(txt('vote_lbl'), [txt('opt_nobody')] + alive_names)
            
            terrorist_target = txt('opt_nobody')
            vote_player = next((p for p in st.session_state.players if p['name'] == vote), None)
            
            if vote_player and vote_player.get('is_terrorist'):
                st.error(f"{txt('terror_alert')} 💣")
                terrorist_target = st.selectbox(txt('bomb_lbl'), [txt('opt_nobody')] + alive_names)

            if st.button(txt('btn_end_day')):
                st.session_state.logs.append(f"--- ☀️ {txt('h_day')} {st.session_state.day_count} ---")
                if vote != txt('opt_nobody'):
                    t = next((p for p in st.session_state.players if p['name'] == vote), None)
                    if t and t['role_key'] == 'r_jester': 
                        st.session_state.jester_won = True
                        st.rerun()
                    else:
                        kill_player(vote, f"{txt('l_lynch')}", day_str, rule)
                        if t and t.get('is_terrorist') and terrorist_target != txt('opt_nobody'):
                            st.session_state.logs.append(f"{txt('l_terror_boom')} {terrorist_target}!")
                            kill_player(terrorist_target, "💣 BOOM", day_str, rule)
                else:
                    st.session_state.logs.append(txt('l_no_lynch'))
                
                st.session_state.day_count += 1
                st.session_state.is_night = True
                st.rerun()

    st.divider()
    st.subheader("📜 LOGS")
    for log in reversed(st.session_state.logs):
        c = "#888"
        if "Noc" in log or "Night" in log: c = "#9c27b0; font-weight:bold"
        elif "Dzień" in log or "Day" in log: c = "#e65100; font-weight:bold"
        elif "💀" in log or "MIŁOŚĆ" in log or "LOVE" in log or "BOOM" in log: c = "#d32f2f"
        elif "Mafia" in log or "Blackmailer" in log or "Poisoner" in log or "Truciciel" in log or "TERRORYSTA" in log: c = "#b71c1c; font-weight:bold"
        elif "uratował" in log or "saved" in log or "clean" in log or "CZYSTY" in log or "wskrzesił" in log or "revived" in log: c = "#2e7d32"
        elif "ZŁO" in log or "EVIL" in log: c = "#d32f2f; font-weight:bold"
        elif "JESTER" in log or "Błazen" in log: c = "#ab47bc; font-weight:bold"
        elif "Sędzia" in log or "Judge" in log: c = "#fbc02d; font-weight:bold"
        elif "Kleryk" in log or "Cleric" in log: c = "#00bcd4; font-weight:bold"
        elif "Śledczy" in log or "Investigator" in log: c = "#5c6bc0; font-weight:bold"
        st.markdown(f"<span style='color:{c}'>{log}</span>", unsafe_allow_html=True)
    st.divider()
    if not winner:
        if not st.session_state.reset_confirm:
            if st.button(txt('reset_btn')): st.session_state.reset_confirm = True; st.rerun()
        else:
            st.warning(txt('reset_conf'))
            c1, c2 = st.columns(2)
            if c1.button(txt('yes')): reset_game()
            if c2.button(txt('no')): st.session_state.reset_confirm = False; st.rerun()