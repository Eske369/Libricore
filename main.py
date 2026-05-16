

# =============================================================================
#  LIBRARY MANAGEMENT SYSTEM - LibriCore (Trilingual English-Amharic-Tigrigna)
#  MACHINE-LOCKED VERSION - MODIFIED: ID Photo replaced with ID Number, Licensing Removed
# =============================================================================

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import sqlite3
from datetime import date, datetime
# from PIL import Image, ImageTk # REMOVED: No longer needed for photo ID
# import io # REMOVED: No longer needed for photo ID
import os
import sys
import csv
# import uuid # REMOVED: No longer needed for licensing

# --- STYLE CONFIGURATION ---
BG_COLOR = "#2E2E2E"
FG_COLOR = "#F0F0F0"
ACCENT_COLOR = "#007ACC"
ENTRY_BG = "#3E3E3E"
BUTTON_HOVER_COLOR = "#005f9e"
BUTTON_EXIT_COLOR="RED"
OVERDUE_COLOR = "#D32F2F"
LARGE_FONT = ("Algerian", 30, "bold")
NORMAL_FONT = ("Times New Roman", 16)
SMALL_FONT = ("Arial Black", 10)

# =============================================================================
#  TRILINGUAL TRANSLATIONS (ENGLISH, TIGRIGNA & AMHARIC)
# =============================================================================
translations = {
    'en': {
        "app_title": "LibriCore", "welcome": "Welcome to LibriCore Library  \n \t Management!",
        "register_loan": "Register Student / Loan Book",
        "view_active": "View Active Loans", "search_student": "Search Student / Return Book",
        "view_history": "View Returned Books History",
        "view_overdue": "View Overdue Books", "exit": "Exit", "language": "Language:",
        "new_loan_title": "Register a New Loan",
        "student_name": "Student Name:", "id_number_label": "Student ID Number:", "book_title": "Book Title:", "book_genre": "Book Genre:", # ADDED id_number_label
        "book_price": "Book Price (ETB):",
        # REMOVED "upload_photo": "Upload ID Photo", "no_photo": "No photo selected.",
        "save_loan": "Save Loan",
        "back_to_menu": "Back to Menu",
        "input_error": "Input Error", "input_error_msg": "Student Name, Book Title, and Student ID Number are required.", # MODIFIED message
        "db_error": "DB Error",
        "db_error_msg": "Student '{student_name}' already has an active loan.", "loan_exists_msg": "Student Name or ID Number is already registered for an active loan.", "success": "Success", # ADDED loan_exists_msg
        "loan_success_msg": "Loan registered successfully!",
        "enter_student_name": "Enter Student Name:", "search": "Search", "search_result": "Search Result",
        "student": "Student:", "book": "Book:",
        "view_details_return": "View Full Details / Return", "no_results": "No results found.",
        "all_active_loans": "All Active Loans", "date_took": "Date Took",
        "loan_details_title": "Student Loan Details", "checkout_date": "Checkout Date:",
        # REMOVED "could_not_display_photo": "Could not display ID photo.",
        "mark_returned": "Mark as Returned", "back": "Back", "confirm": "Confirm",
        "return_confirm_msg": "Return book for {student_name}?",
        "return_success_msg": "Book returned and moved to history.", "returned_history_title": "Returned Books History",
        "date_returned": "Date Returned",
        "overdue_title": "Overdue Books", "days_overdue": "Days Overdue", "overdue_warning_title": "Overdue Alert",
        "overdue_warning_msg": "{count} book(s) are overdue. Please check the 'View Overdue Books' section.",
        "about_us_button": "About Us", "about_us_title": "About Us",
        "about_us_content": """LibriCore is a trilingual desktop Library Management System designed to simplify and streamline the book lending process for schools and libraries. Built with a user-friendly graphical interface, the application allows librarians to register and manage loans, track returns, monitor overdue books, and store student ID numbers—all from a single platform.

Key features include:
• Loan registration & return tracking
• Overdue book alerts
• Student ID number entry
• Searchable records
• Dark-themed interface
• Full support for English, Amharic and Tigrigna

LibriCore is built with Python using Tkinter, SQLite, and PIL, ensuring a reliable and smooth experience even offline. It’s thoughtfully designed with the end-user in mind—combining functionality, simplicity, and accessibility.

Developer: Eskender Shane
Contact: eskeofficial369@gmail.com""", # Updated content
        "edit": "Edit", "save_changes": "Save Changes", "cancel": "Cancel",
        "update_success_msg": "Loan details updated successfully.",
        "export_csv": "Export to CSV", "export_success_title": "Export Successful",
        "export_success_msg": "Data has been successfully exported to {filename}."
    },
    'ti': {
        "app_title": "LibriCore (ላይብረሪ ምሕደራ)", "welcome": " እንኳዕ ናብ LibriCore ላይብረሪ ምሕደራ \n \t ብደሓን መጻእኹም!",
        "register_loan": "ሓዱሽ ተለቃሒ መዝግብ",
        "view_active": "active ዝኾኑ መጻሕፍቲ ርአ", "search_student": "ተማሃራይ ድለ / መጽሓፍ ምለስ", "view_history": " ዝተመለሱ ርአ",
        "view_overdue": "ግዜ ዝሓለፎም ርአ",
        "exit": "ውጻእ", "language": "ቋንቋ:", "new_loan_title": "ሓዱሽ ልቓሕ መዝግብ", "student_name": "ሽም ተማሃራይ:",
        "id_number_label": "ቑጽሪ መታወቂያ ተማሃራይ:", "book_title": "ሽም መጽሓፍ:", # ADDED id_number_label
        "book_genre": "ዓይነት መጽሓፍ:", "book_price": "ዋጋ መጽሓፍ (ብር):",
        # REMOVED "upload_photo": "መታወቂያ ስእሊ ስደድ", "no_photo": "ዝተመርጸ ስእሊ የለን",
        "save_loan": "ኣቐምጥ", "back_to_menu": "ናብ ቀንዲ ገጽ ተመለስ", "input_error": "ጌጋ ምእታው",
        "input_error_msg": "ሽም ተማሃራይ፣ ሽም መጽሓፍን ቁጽሪ መታወቂያ ተማሃራይን የድሊ።", # MODIFIED message
        "db_error": "ናይ ዳታቤዝ ጌጋ", "db_error_msg": "ተማሃራይ {student_name} ዘይተመለሰ ልቓሕ ኣለዎ።", "loan_exists_msg": "ሽም ተማሃራይ ወይ ቁጽሪ መታወቂያ ንንቁጽ ልቓሕ ቅድሚ ሕጂ ተመዝጊቡ ኣሎ።", "success": "ተከናወነ", # ADDED loan_exists_exists
        "loan_success_msg": "ልቓሕ ብትኽክል ተመዝጊቡ!",
        "enter_student_name": "ሽም ተማሃራይ የእቱ:", "search": "ድለ", "search_result": "ውጽኢት ፍተሻ", "student": "ተማሃራይ:",
        "book": "መጽሓፍ:",
        "view_details_return": "ዝርዝር ርአ / ምለስ", "no_results": "ዝተረኽበ ውጽኢት የለን", "all_active_loans": "ኩሎም ንቁጻት ልቓሓት",
        "date_took": "ዝተወሰደሉ ዕለት",
        "loan_details_title": "ናይ ተማሃራይ ልቓሕ ዝርዝር", "checkout_date": "ዝተወሰደሉ ዕለት:",
        # REMOVED "could_not_display_photo": "መታወቂያ ስእሊ ክርአ ኣይተኻእለን",
        "mark_returned": "ከም ዝተመለሰ ምልክት ግበር", "back": "ተመለስ", "confirm": "ኣረጋግጽ",
        "return_confirm_msg": "ን {student_name} መጽሓፍ ክትመልስ ትደሊ?",
        "return_success_msg": "መጽሓፍ ተመሊሱ ናብ ታሪኽ ተሰጋጊሩ።", "returned_history_title": "ታሪኽ ዝተመለሱ መጻሕፍቲ",
        "date_returned": "ዝተመለሰሉ ዕለት",
        "overdue_title": "ግዜ ዝሓለፎም መጻሕፍቲ", "days_overdue": "ዝሓለፉ መዓልታት", "overdue_warning_title": "ናይ ግዜ መጠንቀቕታ",
        "overdue_warning_msg": "{count} መጽሓፍ(ቲ) ግዜኦም ሓሊፉ። በጃኻ 'ግዜ ዝሓለፎም ርአ' ዝብል ክፋል መርምር።",
        "about_us_button": "ብዛዕባና", "about_us_title": "ብዛዕባና",
        "about_us_content": """LibriCore ንያታዊ ቤተ-መጻሕፍቲ ንምምሕዳር ዝተዳለወ፣ ንተጠቃሚ ምቹው ዝኾነ ናይ ዴስክቶፕ ሶፍትዌር እዩ። እዚ ሶፍትዌር ንትምህርቲ ቤታትን ቤተ-መጻሕፍትን መጻሕፍቲ ናይ ምልቃሕ መስርሕ ንምቅላልን ንምምዕዳልን ዝተሰርሐ እዩ።

 ቀንዲ ገበራቱ:
 • ምዝገባ ልቓሕን ምምላስን ምክትታል
 • ናይ ግዜ መጠንቀቕታ
 • ናይ ተማሃሮ መታወቂያ ቁጽሪ ምእታው
 • መዝገብ ምድላይ
 • ጸሊም ዳራ (Dark theme)
 • ምሉእ ደገፍ ንቛንቋታት እንግሊዝኛ፣ ኣምሓርኛን ትግርኛን

 LibriCore ብPython፣ Tkinter፣ SQLiteን PILን ዝተሰርሐ ኮይኑ፣ ካብ መስመር ወፃኢ (offline) እውን ብትኽክል ይሰርሕ። ንተጠቃሚ ኣብ ግምት ብምእታው፣ ስራሕ፣ ቀሊልነትን ተበጻሕነትን ኣዋሃሂዱ ዝተዳለወ እዩ።

 ኣዳላዊ: Eskender Shane
 መራኸቢ: eskeofficial369@gmail.com""", # Updated content
        "edit": "ኣመሓይሽ", "save_changes": "ለውጥታት ኣቐምጥ", "cancel": "ስረዝ",
        "update_success_msg": "ናይ ልቓሕ ዝርዝራት ብትኽክል ተመሓይሹ።",
        "export_csv": "ናብ CSV ስደድ", "export_success_title": "ብዓወት ተሰዲዱ",
        "export_success_msg": "ሓበሬታ ናብ {filename} ብዓወት ተሰዲዱ።"
    },
    'am': {
        "app_title": "LibriCore (የላይብረሪ አስተዳደር)", "welcome": "እንኳን ወደ LibriCore የላይብረሪ አስተዳደር \n \t     በደህና መጡ!",
        "register_loan": "ተማሪ መዝግብ / መጽሐፍ አበድር",
        "view_active": "በአገልግሎት ላይ ያሉ ብድሮች", "search_student": "ተማሪ ፈልግ / መጽሐፍ መልስ", "view_history": "የተመለሱ መጻሕፍት ታሪክ",
        "view_overdue": "ጊዜ ያለፈባቸው መጻሕፍት",
        "exit": "ውጣ", "language": "ቋንቋ:", "new_loan_title": "አዲስ ብድር መዝግብ", "student_name": "የተማሪ ስም:",
        "id_number_label": "የተማሪ መታወቂያ ቁጥር:", "book_title": "የመጽሐፍ ርዕስ:", # ADDED id_number_label
        "book_genre": "የመጽሐፍ አይነት:", "book_price": "የመጽሐፍ ዋጋ (ብር):",
        # REMOVED "upload_photo": "የመታወቂያ ፎቶ አስገባ", "no_photo": "ምንም ፎቶ አልተመረጠም።",
        "save_loan": "አስቀምጥ", "back_to_menu": "ወደ ዋና ማውጫ ተመለስ", "input_error": "የግቤት ስህተት",
        "input_error_msg": "የተማሪ ስም፣ የመጽሐፍ ርዕስ እና የተማሪ መታወቂያ ቁጥር ያስፈልጋሉ።", # MODIFIED message
        "db_error": "የዳታቤዝ ስህተት", "db_error_msg": "ተማሪ '{student_name}' ገና ያልተመለሰ ብድር አለው።", "loan_exists_msg": "የተማሪ ስም ወይም መታወቂያ ቁጥር ቀድሞውኑ ለንቁ ብድር ተመዝግቧል።", "success": "ተሳክቷል", # ADDED loan_exists_msg
        "loan_success_msg": "ብድሩ በተሳካ ሁኔታ ተመዝግቧል!",
        "enter_student_name": "የተማሪውን ስም ያስገቡ:", "search": "ፈልግ", "search_result": "የፍለጋ ውጤት", "student": "ተማሪ:",
        "book": "መጽሐፍ:",
        "view_details_return": "ዝርዝር እይ / መልስ", "no_results": "ምንም ውጤት አልተገኘም።",
        "all_active_loans": "በአገልግሎት ላይ ያሉ ሁሉም ብድሮች", "date_took": "የተወሰደበት ቀን",
        "loan_details_title": "የተማሪ የብድር ዝርዝሮች", "checkout_date": "የተወሰደበት ቀን:",
        # REMOVED "could_not_display_photo": "የመታወቂያ ፎቶውን ማሳየት አልተቻለም።",
        "mark_returned": "እንደተመለሰ ምልክት አድርግ", "back": "ተመለስ", "confirm": "አረጋግጥ",
        "return_confirm_msg": "ለ {student_name} መጽሐፉን መመለስ ይፈልጋሉ?",
        "return_success_msg": "መጽሐፉ ተመልሶ በታሪክ መዝገብ ላይ ሰፍሯል።", "returned_history_title": "የተመለሱ መጻሕፍቲ ታሪክ",
        "date_returned": "የተመለሰበት ቀን",
        "overdue_title": "ጊዜ ያለፈባቸው መጻሕፍት", "days_overdue": "ያለፉ ቀናት", "overdue_warning_title": "የጊዜ ማለፍ ማስጠንቀቂያ",
        "overdue_warning_msg": "{count} መጽሐፍ(ፎች) ጊዜያቸው አልፏል። እባክዎን 'ጊዜ ያለፈባቸውን መጻሕፍት እይ' የሚለውን ክፍል ይመልከቱ።",
        "about_us_button": "ስለ እኛ", "about_us_title": "ስለ እኛ",
        "about_us_content": """LibriCore ለትምህርት ቤቶች እና ለቤተ-መጻሕፍት የመጻሕፍት አበዳደር ሂደትን ለማቅለል እና ለማዘመን የተነደፈ ሶስት ቋንቋ ተናጋሪ የዴስክቶፕ የላይብረሪ አስተዳደር ስርዓት ነው። ለተጠቃሚ ምቹ በሆነ ግራፊክ በይነገጽ የተገነባው ይህ መተግበሪያ፣ ላይብረሪያኖች ብድሮችን እንዲመዘግቡ እና እንዲያስተዳድሩ፣ የተመለሱትን እንዲከታተሉ፣ ጊዜ ያለፈባቸውን መጻሕፍት እንዲቆጣጠሩ እና የተማሪ መታወቂያ ቁጥሮችን እንዲያስቀምጡ ያስችላቸዋል።

ቁልፍ ባህሪያት:
• የብድር ምዝገባ እና የመመለሻ ክትትል
• ጊዜ ያለፈባቸው መጻሕፍት ማስጠንቀቂያ
• የተማሪ መታወቂያ ቁጥር ማስገባት
• መዝገቦችን መፈለግ
• ጨለማ ገጽታ (Dark-theme)
• የእንግሊዝኛ፣ የአማርኛ እና የትግርኛ ሙሉ ድጋፍ

LibriCore በPython፣ Tkinter፣ SQLite እና PIL የተገነባ ሲሆን፣ ከመስመር ውጭም (offline) ቢሆን አስተማማኝ እና ያልተቆራረጠ ልምድን ያረጋግጣል። ተግባራዊነትን፣ ቀላልነትን እና ተደራሽነትን በማጣመር ለዋና ተጠቃሚው በጥንቃቄ የተሰራ ነው።

አበልጻጊ: Eskender Shane
መገኛ: eskeofficial369@gmail.com""", # Updated content
        "edit": "አስተካክል", "save_changes": "ለውጦችን አስቀምጥ", "cancel": "ሰርዝ",
        "update_success_msg": "የብድር ዝርዝሮች በተሳካ ሁኔታ ተዘምነዋል።",
        "export_csv": "ወደ CSV ላክ", "export_success_title": "በተሳካ ሁኔታ ተልኳል",
        "export_success_msg": "መረጃው ወደ {filename} በተሳካ ሁኔታ ተልኳል።"
    }
}


def get_persistent_path(filename):
    if getattr(sys, 'frozen', False):
        base_path = os.path.dirname(sys.executable)
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, filename)

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

DB_FILE = get_persistent_path('library.db')

def setup_database():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    # MODIFIED: Changed 'id_photo BLOB NOT NULL' to 'id_number TEXT NOT NULL UNIQUE'
    # 'student_name' remains PRIMARY KEY, 'id_number' now has a UNIQUE constraint
    cursor.execute('''CREATE TABLE IF NOT EXISTS active_loans (student_name TEXT PRIMARY KEY, id_number TEXT NOT NULL UNIQUE, book_title TEXT NOT NULL, book_genre TEXT, book_price REAL, checkout_date TEXT NOT NULL)''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS returned_loans (id INTEGER PRIMARY KEY AUTOINCREMENT, student_name TEXT NOT NULL, book_title TEXT NOT NULL, checkout_date TEXT NOT NULL, return_date TEXT NOT NULL)''')
    conn.commit()
    conn.close()

# ... (All the class definitions from LibraryApp to AboutPage are exactly the same as the previous complete version) ...
# ... (They are omitted here for brevity, but you should have them in your file) ...
class LibraryApp(tk.Tk):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.current_language = 'en'
        self.title(self.get_text("app_title"))
        try: self.iconbitmap(resource_path("icon.ico"))
        except tk.TclError: print("Icon 'icon.ico' not found. Skipping.")
        screen_width, screen_height = self.winfo_screenwidth(), self.winfo_screenheight()
        self.geometry(f"{screen_width // 2 + 120}x{screen_height - 70}+0+0")
        self.configure_styles()
        container = ttk.Frame(self, padding=10); container.pack(side="top", fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1); container.grid_columnconfigure(0, weight=1)
        self.frames = {}
        for F in (MainMenu, RegisterPage, SearchPage, ActiveLoansPage, LoanDetailsPage, ReturnedPage, OverduePage, AboutPage):
            page_name = F.__name__
            frame = F(parent=container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")
        self.show_frame("MainMenu")
        self.after(500, self.check_for_overdue_books_on_startup)

    def get_text(self, key): return translations.get(self.current_language, translations['en']).get(key, f"<{key}>")
    def update_language(self, lang_code):
        self.current_language = lang_code
        self.title(self.get_text("app_title"))
        for frame in self.frames.values():
            if hasattr(frame, 'update_ui_text'): frame.update_ui_text()
    def check_for_overdue_books_on_startup(self):
        conn = sqlite3.connect(DB_FILE); cursor = conn.cursor()
        cursor.execute("SELECT checkout_date FROM active_loans"); loans = cursor.fetchall(); conn.close()
        overdue_count = sum(1 for (checkout_date_str,) in loans if (date.today() - datetime.strptime(checkout_date_str, "%Y-%m-%d").date()).days > 30)
        if overdue_count > 0: messagebox.showwarning(self.get_text("overdue_warning_title"), self.get_text("overdue_warning_msg").format(count=overdue_count))
    def configure_styles(self):
        style = ttk.Style(self); style.theme_use("clam")
        style.configure(".", background=BG_COLOR, foreground=FG_COLOR, font=NORMAL_FONT)
        style.configure("TFrame", background=BG_COLOR)
        style.configure("TButton", background=ACCENT_COLOR, foreground="white", font=NORMAL_FONT, padding=10, borderwidth=0)
        style.map("TButton", background=[("active", BUTTON_HOVER_COLOR)])
        style.configure("TLabel", background=BG_COLOR, foreground=FG_COLOR)
        style.configure("Title.TLabel", font=LARGE_FONT, foreground=ACCENT_COLOR)
        style.configure("Overdue.TButton", background=OVERDUE_COLOR, foreground="white"); style.map("Overdue.TButton", background=[("active", "#a12525")])
        style.configure("TEntry", fieldbackground=ENTRY_BG, foreground=FG_COLOR, borderwidth=1)
        style.configure("Treeview", background=ENTRY_BG, foreground=FG_COLOR, fieldbackground=ENTRY_BG, rowheight=25)
        style.map("Treeview", background=[("selected", ACCENT_COLOR)])
        style.configure("Treeview.Heading", background=BG_COLOR, foreground=ACCENT_COLOR, font=("Helvetica", 12, "bold"))
        style.configure("Overdue.Treeview", foreground=OVERDUE_COLOR)
    def show_frame(self, page_name):
        frame = self.frames[page_name]
        if hasattr(frame, 'load_data'): frame.load_data()
        frame.tkraise()
    def show_loan_details(self, student_name):
        self.frames["LoanDetailsPage"].display_loan_details(student_name)
        self.show_frame("LoanDetailsPage")

class BaseFrame(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent); self.controller = controller
    def update_ui_text(self): pass

class MainMenu(BaseFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        lang_frame = ttk.Frame(self); lang_frame.pack(side="top", anchor="nw", padx=10, pady=10)
        self.lang_label = ttk.Label(lang_frame); self.lang_label.pack(side="left", padx=(0, 10))
        self.lang_combo = ttk.Combobox(lang_frame, values=["English", "ትግርኛ", "አማርኛ"], state="readonly"); self.lang_combo.set("English")
        self.lang_combo.pack(side="left"); self.lang_combo.bind("<<ComboboxSelected>>", self.on_lang_change)
        self.welcome_label = ttk.Label(self, style="Title.TLabel"); self.welcome_label.pack(pady=20)
        button_frame = ttk.Frame(self); button_frame.pack(expand=True)
        self.buttons = {
            "register_loan": ttk.Button(button_frame, width=30, command=lambda: controller.show_frame("RegisterPage")),
            "view_active": ttk.Button(button_frame, width=30, command=lambda: controller.show_frame("ActiveLoansPage")),
            "search_student": ttk.Button(button_frame, width=30, command=lambda: controller.show_frame("SearchPage")),
            "view_history": ttk.Button(button_frame, width=30, command=lambda: controller.show_frame("ReturnedPage")),
            "view_overdue": ttk.Button(button_frame, width=30, style="Overdue.TButton", command=lambda: controller.show_frame("OverduePage")),
            "about_us_button": ttk.Button(button_frame, width=30, command=lambda: controller.show_frame("AboutPage")),
            "exit": ttk.Button(button_frame, width=30, command=self.quit)
        }
        for btn in self.buttons.values(): btn.pack(pady=10)
        self.update_ui_text()
    
    def on_lang_change(self, event):
        lang_map = {"English": "en", "ትግርኛ": "ti", "አማርኛ": "am"}
        self.controller.update_language(lang_map.get(self.lang_combo.get(), 'en'))
        
    def update_ui_text(self):
        get = self.controller.get_text; self.welcome_label.config(text=get("welcome")); self.lang_label.config(text=get("language"))
        for key, btn in self.buttons.items(): btn.config(text=get(key))

class RegisterPage(BaseFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        # REMOVED: self.id_photo_path = None # No longer needed

        self.title_label = ttk.Label(self, style="Title.TLabel")
        self.title_label.pack(pady=20)

        form_frame = ttk.Frame(self)
        form_frame.pack()

        # MODIFIED: Added "id_number_label" field, removed "upload_photo" related elements
        fields = {
            "student_name": "Student Name:",
            "id_number_label": "Student ID Number:", # NEW FIELD
            "book_title": "Book Title:",
            "book_genre": "Book Genre:",
            "book_price": "Book Price (ETB):"
        }
        self.labels = {}
        self.entries = {}
        self.ordered_entries = []

        for i, (key, default_text) in enumerate(fields.items()):
            label = ttk.Label(form_frame, text=default_text)
            label.grid(row=i, column=0, sticky="w", pady=5, padx=10)
            entry = ttk.Entry(form_frame, width=30, font=NORMAL_FONT)
            entry.grid(row=i, column=1, pady=5, padx=10)
            self.labels[key] = label
            self.entries[key] = entry
            self.ordered_entries.append(entry)

        # Bind <Return> key to focus the next entry or the save button
        for i, entry in enumerate(self.ordered_entries):
            entry.bind("<Return>", lambda event, idx=i+1: self.focus_next(idx))

        # REMOVED: Upload photo button and photo label
        # self.upload_button = ttk.Button(form_frame, command=self.upload_id_photo)
        # self.upload_button.grid(row=4, column=0, pady=10, padx=10)
        # self.photo_label = ttk.Label(form_frame, font=SMALL_FONT)
        # self.photo_label.grid(row=4, column=1)

        action_frame = ttk.Frame(self)
        action_frame.pack(pady=30)

        self.save_button = ttk.Button(action_frame, command=self.save_loan)
        self.save_button.pack(side="left", padx=10)

        self.back_button = ttk.Button(action_frame, command=lambda: controller.show_frame("MainMenu"))
        self.back_button.pack(side="left", padx=10)

        self.update_ui_text()

    def update_ui_text(self):
        get = self.controller.get_text
        self.title_label.config(text=get("new_loan_title"))
        for key, label in self.labels.items():
            label.config(text=get(key))
        # REMOVED: Photo-related text updates
        # self.upload_button.config(text=get("upload_photo"))
        # self.photo_label.config(text=get("no_photo"))
        self.save_button.config(text=get("save_loan"))
        self.back_button.config(text=get("back_to_menu"))

    def save_loan(self):
        get = self.controller.get_text
        student_name = self.entries["student_name"].get().strip().title()
        id_number = self.entries["id_number_label"].get().strip() # NEW: Get ID number
        book_title = self.entries["book_title"].get().strip().title()

        # MODIFIED: Validation check now includes id_number instead of photo
        if not all([student_name, id_number, book_title]):
            return messagebox.showerror(get("input_error"), get("input_error_msg"))

        try:
            # REMOVED: Photo reading logic
            # with open(self.id_photo_path, 'rb') as f: photo_data = f.read()

            conn = sqlite3.connect(DB_FILE)
            cursor = conn.cursor()

            # The DB schema has student_name as PRIMARY KEY and id_number as UNIQUE.
            # PRIMARY KEY automatically handles student_name uniqueness.
            # UNIQUE constraint handles id_number uniqueness.
            # If either exists, an IntegrityError will be raised.

            # MODIFIED: Insert statement now includes id_number instead of id_photo
            # Column order for INSERT: student_name, id_number, book_title, book_genre, book_price, checkout_date
            cursor.execute('''INSERT INTO active_loans (student_name, id_number, book_title, book_genre, book_price, checkout_date) VALUES (?, ?, ?, ?, ?, ?)''',
                           (student_name,
                            id_number, # NEW: id_number
                            book_title,
                            self.entries["book_genre"].get().strip().title(),
                            float(self.entries["book_price"].get().strip() or 0.0),
                            date.today().isoformat()))

            conn.commit()
            messagebox.showinfo(get("success"), get("loan_success_msg"))
            self.reset_form()
            self.controller.show_frame("MainMenu")

        except sqlite3.IntegrityError as e:
            # Catching integrity errors for either student_name (PK) or id_number (UNIQUE)
            messagebox.showerror(get("db_error"), get("loan_exists_msg")) # Using a more general message

        except ValueError:
            messagebox.showerror(get("input_error"), get("book_price") + " must be a valid number.")

        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred: {e}")
        finally:
            if 'conn' in locals() and conn:
                conn.close()

    def reset_form(self):
        for entry in self.entries.values():
            entry.delete(0, 'end')
        # REMOVED: Photo-related reset
        # self.photo_label.config(text=self.controller.get_text("no_photo"))
        # self.id_photo_path = None

    # REMOVED: upload_id_photo method as it's no longer needed
    # def upload_id_photo(self):
    #     self.id_photo_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg *.png *.heic")])
    #     if self.id_photo_path:
    #         self.photo_label.config(text=os.path.basename(self.id_photo_path))
    #         self.save_button.focus_set()
    #         self.save_button.bind("<Return>", lambda e: self.save_loan())
    #     else:
    #         self.photo_label.config(text=self.controller.get_text("no_photo"))

    def focus_next(self, idx):
        if idx < len(self.ordered_entries):
            self.ordered_entries[idx].focus_set()
        # MODIFIED: Now focuses on save button directly, as there's no upload button
        else:
            self.save_button.focus_set()
            self.save_button.bind("<Return>", lambda e: self.save_loan()) # Bind return key to save

class SearchPage(BaseFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.search_results = []; self.current_result_index = 0
        search_bar_frame = ttk.Frame(self); search_bar_frame.pack(pady=20, padx=20, fill="x")
        self.search_label = ttk.Label(search_bar_frame); self.search_label.pack(side="left", padx=10)
        self.search_entry = ttk.Entry(search_bar_frame, width=30, font=NORMAL_FONT); self.search_entry.pack(side="left", expand=True, fill="x", padx=10)
        self.search_entry.bind("<Return>", lambda e: self.perform_search())
        self.search_button = ttk.Button(search_bar_frame, command=self.perform_search); self.search_button.pack(side="left")
        self.results_frame = ttk.Frame(self, padding=20); self.results_frame.pack(expand=True, fill="both")
        self.result_content_frame = ttk.Frame(self.results_frame); self.result_content_frame.pack(expand=True)
        nav_frame = ttk.Frame(self.results_frame); nav_frame.pack(side="bottom", pady=10)
        self.prev_button = ttk.Button(nav_frame, text="< Prev", command=self.prev_result, state="disabled"); self.prev_button.pack(side="left", padx=20)
        self.result_count_label = ttk.Label(nav_frame, text="0 / 0"); self.result_count_label.pack(side="left")
        self.next_button = ttk.Button(nav_frame, text="Next >", command=self.next_result, state="disabled"); self.next_button.pack(side="left", padx=20)
        self.back_button = ttk.Button(self, command=lambda: self.go_back()); self.back_button.pack(pady=20)
        self.update_ui_text()
    def update_ui_text(self):
        get = self.controller.get_text
        self.search_label.config(text=get("enter_student_name")); self.search_button.config(text=get("search")); self.back_button.config(text=get("back_to_menu"))
    def perform_search(self):
        search_term = self.search_entry.get().strip().lower()
        if not search_term: self.search_results = []; self.current_result_index = 0; self.show_result(); return
        conn = sqlite3.connect(DB_FILE); cursor = conn.cursor()
        cursor.execute("SELECT student_name, book_title FROM active_loans WHERE lower(student_name) LIKE ? ORDER BY student_name", ('%' + search_term + '%',))
        self.search_results = cursor.fetchall(); conn.close()
        self.current_result_index = 0; self.show_result()
    def show_result(self):
        for widget in self.result_content_frame.winfo_children(): widget.destroy()
        total_results = len(self.search_results)
        if total_results == 0: self.result_count_label.config(text=self.controller.get_text("no_results")); self.prev_button.config(state="disabled"); self.next_button.config(state="disabled"); return
        self.result_count_label.config(text=f"{self.current_result_index + 1} / {total_results}")
        self.prev_button.config(state="normal" if self.current_result_index > 0 else "disabled")
        self.next_button.config(state="normal" if self.current_result_index < total_results - 1 else "disabled")
        current_student, current_book = self.search_results[self.current_result_index]
        get = self.controller.get_text
        ttk.Label(self.result_content_frame, text=get("search_result"), style="Title.TLabel").pack(pady=10)
        ttk.Label(self.result_content_frame, text=f'{get("student")} {current_student}', font=LARGE_FONT).pack(pady=5)
        ttk.Label(self.result_content_frame, text=f'{get("book")} {current_book}', font=NORMAL_FONT).pack(pady=5)
        ttk.Button(self.result_content_frame, text=get("view_details_return"), command=lambda s=current_student: self.controller.show_loan_details(s)).pack(pady=20)
    def next_result(self):
        if self.current_result_index < len(self.search_results) - 1: self.current_result_index += 1; self.show_result()
    def prev_result(self):
        if self.current_result_index > 0: self.current_result_index -= 1; self.show_result()
    def go_back(self):
        self.search_entry.delete(0, 'end'); self.search_results = []; self.current_result_index = 0; self.show_result(); self.controller.show_frame("MainMenu")

class TreeviewPage(BaseFrame):
    def __init__(self, parent, controller, columns, title_key):
        super().__init__(parent, controller)
        self.title_label = ttk.Label(self, style="Title.TLabel"); self.title_label.pack(pady=20)
        self.title_key = title_key
        tree_frame = ttk.Frame(self); tree_frame.pack(expand=True, fill="both", padx=20, pady=10)
        self.tree = ttk.Treeview(tree_frame, columns=columns, show="headings")
        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview); self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", expand=True, fill="both"); scrollbar.pack(side="right", fill="y")
        
        button_frame = ttk.Frame(self)
        button_frame.pack(pady=20)
        self.back_button = ttk.Button(button_frame, command=lambda: controller.show_frame("MainMenu")); self.back_button.pack(side="left", padx=10)
        self.export_button = ttk.Button(button_frame, command=self.export_to_csv); self.export_button.pack(side="left", padx=10)

    def update_ui_text(self):
        get = self.controller.get_text
        self.title_label.config(text=get(self.title_key))
        self.back_button.config(text=get("back_to_menu"))
        self.export_button.config(text=get("export_csv"))
        self.load_data()
    
    def load_data(self):
        for i in self.tree.get_children(): self.tree.delete(i)
        
    def export_to_csv(self):
        get = self.controller.get_text
        if not self.tree.get_children():
            messagebox.showinfo(get("no_results"), "There is no data to export.")
            return

        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
            title="Save data as CSV"
        )
        if not filename:
            return

        try:
            with open(filename, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                headers = [self.tree.heading(col)["text"] for col in self.tree["columns"]]
                writer.writerow(headers)
                for child_id in self.tree.get_children():
                    row = self.tree.item(child_id)['values']
                    writer.writerow(row)
            messagebox.showinfo(get("export_success_title"), get("export_success_msg").format(filename=os.path.basename(filename)))
        except Exception as e:
            messagebox.showerror("Error", f"Could not export data: {e}")

class ActiveLoansPage(TreeviewPage):
    def __init__(self, parent, controller):
        # MODIFIED: Added "id_number" to columns for display
        super().__init__(parent, controller, ("student_name", "id_number", "book_title", "checkout_date"), "all_active_loans")
        self.tree.bind("<Double-1>", self.on_item_double_click)
        self.tree.tag_configure('overdue', foreground=OVERDUE_COLOR, font=("Times New Roman", 12, "bold"))
        self.update_ui_text()
        
    def update_ui_text(self):
        super().update_ui_text(); get = self.controller.get_text
        self.tree.heading("student_name", text=get("student_name"))
        self.tree.heading("id_number", text=get("id_number_label")) # NEW: ID Number heading
        self.tree.heading("book_title", text=get("book_title"))
        self.tree.heading("checkout_date", text=get("date_took"))
    
    def load_data(self):
        super().load_data()
        conn = sqlite3.connect(DB_FILE); cursor = conn.cursor()
        # MODIFIED: Select id_number from active_loans table
        cursor.execute("SELECT student_name, id_number, book_title, checkout_date FROM active_loans ORDER BY checkout_date ASC")
        today = date.today()
        for record in cursor.fetchall():
            # record is now (student_name, id_number, book_title, checkout_date)
            checkout_date_str = record[3] # Adjusted index for checkout_date
            days_diff = (today - datetime.strptime(checkout_date_str, "%Y-%m-%d").date()).days
            if days_diff > 30:
                self.tree.insert("", "end", values=record, tags=('overdue',))
            else:
                self.tree.insert("", "end", values=record)
        conn.close()
        
    def on_item_double_click(self, event):
        if self.tree.selection():
            # Pass student_name (first element in the tuple) to show_loan_details
            self.controller.show_loan_details(self.tree.item(self.tree.selection()[0], "values")[0])

class ReturnedPage(TreeviewPage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller, ("student_name", "book_title", "checkout_date", "return_date"), "returned_history_title")
        self.update_ui_text()
    def update_ui_text(self):
        super().update_ui_text(); get = self.controller.get_text
        self.tree.heading("student_name", text=get("student_name")); self.tree.heading("book_title", text=get("book_title")); self.tree.heading("checkout_date", text=get("date_took")); self.tree.heading("return_date", text=get("date_returned"))
    def load_data(self):
        super().load_data()
        conn = sqlite3.connect(DB_FILE); cursor = conn.cursor()
        cursor.execute("SELECT student_name, book_title, checkout_date, return_date FROM returned_loans ORDER BY return_date DESC")
        for record in cursor.fetchall(): self.tree.insert("", "end", values=record)
        conn.close()

class OverduePage(TreeviewPage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller, ("student_name", "book_title", "checkout_date", "days_overdue"), "overdue_title")
        self.update_ui_text()
    def update_ui_text(self):
        super().update_ui_text(); get = self.controller.get_text
        self.tree.heading("student_name", text=get("student_name")); self.tree.heading("book_title", text=get("book_title")); self.tree.heading("checkout_date", text=get("date_took")); self.tree.heading("days_overdue", text=get("days_overdue"))
    def load_data(self):
        super().load_data()
        conn = sqlite3.connect(DB_FILE); cursor = conn.cursor()
        # MODIFIED: Select id_number from active_loans (though not displayed in OverduePage, still good practice if fetching all)
        cursor.execute("SELECT student_name, book_title, checkout_date FROM active_loans ORDER BY checkout_date"); loans = cursor.fetchall(); conn.close(); today = date.today()
        for s_name, b_title, c_date_str in loans: # Data structure matches what's needed for this page
            days_diff = (today - datetime.strptime(c_date_str, "%Y-%m-%d").date()).days
            if days_diff > 30: self.tree.insert("", "end", values=(s_name, b_title, c_date_str, days_diff))

class LoanDetailsPage(BaseFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.current_loan_data = {}
        # REMOVED: self.tk_photo = None # No longer needed for photo display
        self.is_edit_mode = False

        self.title_label = ttk.Label(self, style="Title.TLabel")
        self.title_label.pack(pady=20)

        self.results_frame = ttk.Frame(self, padding=20)
        self.results_frame.pack(expand=True, fill="both")
        
        action_frame = ttk.Frame(self)
        action_frame.pack(pady=20)

        self.return_button = ttk.Button(action_frame, command=self.return_book)
        self.edit_button = ttk.Button(action_frame, command=self.toggle_edit_mode)
        self.save_button = ttk.Button(action_frame, command=self.save_changes)
        self.cancel_button = ttk.Button(action_frame, command=self.cancel_edit)
        self.back_button = ttk.Button(action_frame, command=lambda: controller.show_frame("ActiveLoansPage"))
        self.back_button.pack(side="left", padx=10)
        
        self.update_ui_text()

    def update_ui_text(self):
        get = self.controller.get_text
        self.title_label.config(text=get("loan_details_title"))
        self.back_button.config(text=get("back"))
        self.return_button.config(text=get("mark_returned"))
        self.edit_button.config(text=get("edit"))
        self.save_button.config(text=get("save_changes"))
        self.cancel_button.config(text=get("cancel"))
        
        # If edit mode is active, refresh the entries and labels for language changes
        if self.is_edit_mode and 'original_name' in self.current_loan_data:
            self.display_loan_details(self.current_loan_data['original_name'])


    def display_loan_details(self, student_name):
        if self.is_edit_mode: self.cancel_edit() # Exit edit mode if active
        for widget in self.results_frame.winfo_children(): widget.destroy()

        conn = sqlite3.connect(DB_FILE); cursor = conn.cursor();
        # MODIFIED: Select all columns, which now includes id_number
        cursor.execute("SELECT student_name, id_number, book_title, book_genre, book_price, checkout_date FROM active_loans WHERE student_name = ?", (student_name,)); data = cursor.fetchone(); conn.close()
        
        get = self.controller.get_text
        if not data: ttk.Label(self.results_frame, text="Error: Could not find loan details.").pack(); return
        
        # MODIFIED: Unpack data to include id_number instead of id_photo
        s_name, id_num, b_title, b_genre, b_price, c_date = data
        self.current_loan_data = {
            'original_name': s_name,
            'id_number': id_num, # NEW: Store ID number
            'name': s_name,
            'title': b_title,
            'genre': b_genre,
            'price': b_price,
            'checkout_date': c_date
        }

        info_frame = ttk.Frame(self.results_frame); info_frame.pack(pady=10, fill="x")
        # REMOVED: Photo frame

        self.detail_labels = {}; self.detail_entries = {}

        # Display Student Name (read-only)
        ttk.Label(info_frame, text=get("student_name"), font=("Helvetica", 14, "bold")).grid(row=0, column=0, sticky="e", padx=10)
        ttk.Label(info_frame, text=s_name, font=("Helvetica", 14)).grid(row=0, column=1, sticky="w")
        
        # Display ID Number (read-only) - NEW
        ttk.Label(info_frame, text=get("id_number_label"), font=("Helvetica", 14, "bold")).grid(row=1, column=0, sticky="e", padx=10)
        ttk.Label(info_frame, text=id_num, font=("Helvetica", 14)).grid(row=1, column=1, sticky="w")

        # Editable fields (Book Title, Genre, Price) - Adjusted row indices due to new ID Number field
        entry_fields_config = {
            "book_title": (get("book_title"), b_title, 2), # Row 2
            "book_genre": (get("book_genre"), b_genre, 3), # Row 3
            "book_price": (get("book_price"), f"{b_price:.2f}", 4) # Row 4
        }

        for key, (label_text, value, row_idx) in entry_fields_config.items():
            ttk.Label(info_frame, text=label_text, font=("Helvetica", 14, "bold")).grid(row=row_idx, column=0, sticky="e", padx=10)
            label = ttk.Label(info_frame, text=value, font=("Helvetica", 14)); label.grid(row=row_idx, column=1, sticky="w"); self.detail_labels[key] = label
            entry = ttk.Entry(info_frame, font=("Helvetica", 14), width=30); entry.insert(0, value); self.detail_entries[key] = entry

        # Checkout Date (read-only) - Adjusted row index
        ttk.Label(info_frame, text=get("checkout_date"), font=("Helvetica", 14, "bold")).grid(row=5, column=0, sticky="e", padx=10) # Row 5
        ttk.Label(info_frame, text=c_date, font=("Helvetica", 14)).grid(row=5, column=1, sticky="w")
        
        # REMOVED: Photo display logic
        # try:
        #     image = Image.open(io.BytesIO(id_photo)); image.thumbnail((200, 200)); self.tk_photo = ImageTk.PhotoImage(image)
        #     ttk.Label(photo_frame, image=self.tk_photo).pack()
        # except: ttk.Label(photo_frame, text=get("could_not_display_photo")).pack()
        
        self.edit_button.pack(side="left", padx=10); self.return_button.pack(side="left", padx=10)
        self.save_button.pack_forget(); self.cancel_button.pack_forget()

    def toggle_edit_mode(self):
        self.is_edit_mode = True
        # Adjusted row indices for editable fields
        entry_fields_config = {
            "book_title": (None, None, 2), # Row 2
            "book_genre": (None, None, 3), # Row 3
            "book_price": (None, None, 4)  # Row 4
        }
        for key, label in self.detail_labels.items():
            label.grid_forget(); self.detail_entries[key].grid(row=entry_fields_config[key][2], column=1, sticky="w")

        self.edit_button.pack_forget(); self.return_button.pack_forget()
        self.save_button.pack(side="left", padx=10); self.cancel_button.pack(side="left", padx=10)

    def save_changes(self):
        get = self.controller.get_text
        try:
            new_title = self.detail_entries['book_title'].get().strip().title()
            new_genre = self.detail_entries['book_genre'].get().strip().title()
            new_price = float(self.detail_entries['book_price'].get().strip())
            if not new_title: messagebox.showerror(get("input_error"), get("book_title") + " is required."); return

            conn = sqlite3.connect(DB_FILE); cursor = conn.cursor()
            cursor.execute("UPDATE active_loans SET book_title = ?, book_genre = ?, book_price = ? WHERE student_name = ?", (new_title, new_genre, new_price, self.current_loan_data['original_name'])); conn.commit(); conn.close()
            messagebox.showinfo(get("success"), get("update_success_msg"))
            self.display_loan_details(self.current_loan_data['original_name'])
        except ValueError: messagebox.showerror(get("input_error"), get("book_price") + " must be a valid number.")
        except Exception as e: messagebox.showerror("DB Error", f"An error occurred: {e}")

    def cancel_edit(self):
        self.is_edit_mode = False
        # Adjusted row indices for editable fields
        entry_fields_config = {
            "book_title": (None, None, 2),
            "book_genre": (None, None, 3),
            "book_price": (None, None, 4)
        }
        for key, entry in self.detail_entries.items():
            entry.grid_forget(); self.detail_labels[key].grid(row=entry_fields_config[key][2], column=1, sticky="w")

        self.save_button.pack_forget(); self.cancel_button.pack_forget()
        self.edit_button.pack(side="left", padx=10); self.return_button.pack(side="left", padx=10)
    
    def return_book(self):
        get = self.controller.get_text; loan = self.current_loan_data
        if not messagebox.askyesno(get("confirm"), get("return_confirm_msg").format(student_name=loan['name'])): return
        conn = sqlite3.connect(DB_FILE); cursor = conn.cursor()
        cursor.execute("INSERT INTO returned_loans VALUES (NULL, ?, ?, ?, ?)", (loan['name'], loan['title'], loan['checkout_date'], date.today().isoformat()))
        cursor.execute("DELETE FROM active_loans WHERE student_name = ?", (loan['name'],)); conn.commit(); conn.close()
        messagebox.showinfo(get("success"), get("return_success_msg")); self.controller.show_frame("ActiveLoansPage")

class AboutPage(BaseFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.title_label = ttk.Label(self, style="Title.TLabel")
        self.title_label.pack(pady=20)
        
        text_frame = ttk.Frame(self)
        text_frame.pack(pady=10, padx=30, expand=True, fill="both")

        self.about_text = tk.Text(text_frame, wrap="word", bg=BG_COLOR, fg=FG_COLOR, font=NORMAL_FONT, relief="flat", borderwidth=0)
        self.about_text.pack(expand=True, fill="both")
        
        self.back_button = ttk.Button(self, command=lambda: controller.show_frame("MainMenu"))
        self.back_button.pack(pady=20)
        
        self.update_ui_text()

    def update_ui_text(self):
        get = self.controller.get_text
        self.title_label.config(text=get("about_us_title"))
        self.back_button.config(text=get("back_to_menu"))
        
        self.about_text.config(state="normal")
        self.about_text.delete("1.0", "end")
        self.about_text.insert("1.0", get("about_us_content"))
        self.about_text.config(state="disabled")

    def load_data(self):
        self.update_ui_text()


if __name__ == "__main__":

    # LICENSING FEATURE REMOVED:
    # LICENSED_MAC_ADDRESS = "9c:7b:ef:9b:2c:1a"
    # current_mac = ':'.join(['{:02x}'.format((uuid.getnode() >> i) & 0xff) for i in range(0, 8*6, 8)][::-1])
    #
    # if current_mac.lower() != LICENSED_MAC_ADDRESS.lower():
    #     root = tk.Tk()
    #     root.withdraw()
    #     messagebox.showerror("License Error", "This software is not licensed for this computer.")
    #     sys.exit()

    setup_database()
    app = LibraryApp()
    app.mainloop()