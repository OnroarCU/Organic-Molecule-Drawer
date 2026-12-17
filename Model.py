import json
import os

DEFAULT_SETTINGS = {
    "language": "EN",
    "search_mode": 0,
    "dark_mode": False,
    "show_atom_numbers": False,
    "show_terminal_ch3": False,
    "show_explicit_h": False,
}

TRANSLATIONS = {
    "EN": {
        "app_title": "Molle-Draw",
        "menu_file": "File",
        "menu_save": "Save Image...",
        "menu_save_as": "Save As...",
        "menu_preferences": "Preferences",
        "menu_profiles": "Profiles",
        "menu_search_pref": "Search Preferences",
        "menu_search_settings": "Search Selection Settings",
        "menu_exit": "Exit",
        "menu_settings": "Settings",
        "menu_open_settings": "Open Settings",
        "menu_language": "Language",
        "mode_0": "Hybrid (Recommended)",
        "mode_1": "Offline Only",
        "mode_2": "PyOPSIN and PubChemPy",
        "mode_3": "Online Only",
        "mode_4": "Tier 1 Only (Offline)",
        "mode_5": "PyOPSIN Only (Offline)",
        "mode_6": "PubChemPy Only (Online)",
        "mode_7": "Custom",
        "btn_generate": "Generate",
        "btn_clear": "Clear",
        "btn_homework": "Homework PDF",
        "history_title": "History",
        "btn_clear_history": "Clear History",
        "props_title": "Molecule Info & Display",
        "lbl_formula": "Formula:",
        "lbl_mass": "Molar Mass:",
        "lbl_smiles": "SMILES:",
        "lbl_tier": "Resolved Tier:",
        "opt_atom_num": "Show Atom Numbers",
        "show_CH3": "Show Terminal CH3",
        "show_H": "Show Explicit H",
        "opt_dark_mode": "Dark Mode",
        "tab_staircase": "Search Staircase Trace",
        "tab_tokens": "Tier 1 Token Breakdown",
        "status_ready": "Ready — Enter an IUPAC molecule name above.",
        "hw_title": "Homework & Answer Key Generator",
        "hw_instructions": "Enter one IUPAC molecule name per line:",
        "hw_mix_label": "Question Format:",
        "hw_mix_names": "Names Only (Draw Structure)",
        "hw_mix_structs": "Structures Only (Write Name)",
        "hw_mix_random": "Random Mix (Both Directions)",
        "hw_shuffle": "Shuffle Question Order",
        "hw_btn_create": "Generate Worksheet & Answer Key PDFs",
        "settings_title": "Application Settings",
        "settings_save": "Save & Apply",
    },
    "CS": {
        "app_title": "Molle-Draw",
        "menu_file": "Soubor",
        "menu_save": "Uložit obrázek...",
        "menu_save_as": "Uložit jako...",
        "menu_preferences": "Předvolby",
        "menu_profiles": "Profily",
        "menu_search_pref": "Předvolby vyhledávání",
        "menu_search_settings": "Nastavení výběru vyhledávání",
        "menu_exit": "Ukončit",
        "menu_settings": "Nastavení",
        "menu_open_settings": "Otevřít nastavení",
        "menu_language": "Jazyk",
        "mode_0": "Hybridní (Doporučeno)",
        "mode_1": "Pouze offline",
        "mode_2": "PyOPSIN a PubChemPy",
        "mode_3": "Pouze online",
        "mode_4": "Pouze 1. vrstva (Offline)",
        "mode_5": "Pouze PyOPSIN (Offline)",
        "mode_6": "Pouze PubChemPy (Online)",
        "mode_7": "Vlastní",
        "btn_generate": "Vykreslit",
        "btn_clear": "Vymazat",
        "btn_homework": "Pracovní list PDF",
        "history_title": "Historie",
        "btn_clear_history": "Smazat historii",
        "props_title": "Informace a zobrazení",
        "lbl_formula": "Vzorec:",
        "lbl_mass": "Molární hmotnost:",
        "lbl_smiles": "SMILES:",
        "lbl_tier": "Vyřešeno v:",
        "opt_atom_num": "Číslování atomů",
        "show_CH3": "Koncové skupiny CH3",
        "show_H": "Všechny vodíky (H)",
        "opt_dark_mode": "Tmavý režim",
        "tab_staircase": "Průběh vyhledávání",
        "tab_tokens": "Rozbor tokenů (1. vrstva)",
        "status_ready": "Připraveno — Zadejte název IUPAC výše.",
        "hw_title": "Generátor pracovního listu a klíče",
        "hw_instructions": "Zadejte jeden název IUPAC na řádek:",
        "hw_mix_label": "Formát otázek:",
        "hw_mix_names": "Pouze názvy (Nakreslit strukturu)",
        "hw_mix_structs": "Pouze struktury (Napsat název)",
        "hw_mix_random": "Náhodný mix (Oba směry)",
        "hw_shuffle": "Zamíchat pořadí otázek",
        "hw_btn_create": "Vygenerovat pracovní list a klíč PDF",
        "settings_title": "Nastavení aplikace",
        "settings_save": "Uložit a použít",
    },
    "TR": {
        "app_title": "Molle-Draw",
        "menu_file": "Dosya",
        "menu_save": "Resmi Kaydet...",
        "menu_save_as": "Farklı Kaydet...",
        "menu_preferences": "Tercihler",
        "menu_profiles": "Profiller",
        "menu_search_pref": "Arama Tercihleri",
        "menu_search_settings": "Arama Seçimi Ayarları",
        "menu_exit": "Çıkış",
        "menu_settings": "Ayarlar",
        "menu_open_settings": "Ayarları Aç",
        "menu_language": "Dil",
        "mode_0": "Hibrit (Önerilen)",
        "mode_1": "Sadece Çevrimdışı",
        "mode_2": "PyOPSIN ve PubChemPy",
        "mode_3": "Sadece Çevrimiçi",
        "mode_4": "Sadece Katman 1 (Çevrimdışı)",
        "mode_5": "Sadece PyOPSIN (Çevrimdışı)",
        "mode_6": "Sadece PubChemPy (Çevrimiçi)",
        "mode_7": "Özel",
        "btn_generate": "Çiz",
        "btn_clear": "Temizle",
        "btn_homework": "Ödev PDF",
        "history_title": "Geçmiş",
        "btn_clear_history": "Geçmişi Temizle",
        "props_title": "Molekül Bilgisi ve Görünüm",
        "lbl_formula": "Formül:",
        "lbl_mass": "Mol Kütlesi:",
        "lbl_smiles": "SMILES:",
        "lbl_tier": "Çözen Katman:",
        "opt_atom_num": "Atom Numaralarını Göster",
        "show_CH3": "Uç CH3 Gruplarını Göster",
        "show_H": "Tüm Hidrojenleri (H) Göster",
        "opt_dark_mode": "Karanlık Mod",
        "tab_staircase": "Arama Basamakları",
        "tab_tokens": "Katman 1 Token Analizi",
        "status_ready": "Hazır — Yukarıya bir IUPAC molekül adı girin.",
        "hw_title": "Ödev ve Cevap Anahtarı Oluşturucu",
        "hw_instructions": "Her satıra bir IUPAC molekül adı yazın:",
        "hw_mix_label": "Soru Formatı:",
        "hw_mix_names": "Sadece İsimler (Yapıyı Çiz)",
        "hw_mix_structs": "Sadece Yapılar (İsmini Yaz)",
        "hw_mix_random": "Rastgele Karışık (İki Yönlü)",
        "hw_shuffle": "Soru Sırasını Karıştır",
        "hw_btn_create": "Ödev ve Cevap Anahtarı PDF Oluştur",
        "settings_title": "Uygulama Ayarları",
        "settings_save": "Kaydet ve Uygula",
    },
}

class MolEngine:
    """
    Model class for Molle-Draw.
    """

    def __init__(self, settings_path="settings.json"):
        self.settings_path = settings_path
        self.settings = self.load_settings()
        self.history = []

    def load_settings(self):
        """
        gets previously selected settings, 
        if none was selected or no .json file is present at the directory 
        creates a .json file and loads deafault settings
        """
        data = DEFAULT_SETTINGS.copy()
        if os.path.exists(self.settings_path):
            with open(self.settings_path, "r", encoding="utf-8") as f:
                data.update(json.load(f))
        else:
            self.save_settings(data)
        return data

    def save_settings(self, new_data=None):
        """
        saves the selected settings.
        """
        if new_data is not None:
            self.settings = new_data
        with open(self.settings_path, "w", encoding="utf-8") as f:
            json.dump(self.settings, f, indent=4, ensure_ascii=False)

    def translations(self, key):
        """
        lookup for TRANSLATIONS dictionary of dictioanries,
        takes general backend name of the setting/word gives out 
        a string of the word in the prefered language

        Args:
            key (str): setting name, word or phrase general backend name

        Returns:
            str: string of the setting name, word or phrase's translation in the prefered language.
        """
        lang = self.settings.get("language", "EN")
        lang_dict = TRANSLATIONS.get(lang, TRANSLATIONS["EN"])
        return lang_dict.get(key, key)
