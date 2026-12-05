import tkinter as tk
from tkinter.scrolledtext import ScrolledText
import random, json
from engine.file_manager import HPFiles
import os

class HistoryPalace:
    def __init__(self, window, preferences, theme):
        self.window = window
        self.preferences = preferences
        self.theme = theme
        self.save_name_ran = False
        self.current_window = "main_menu"
        self.selected_file_name = None
        
        self.gray_icon = tk.PhotoImage(file="memory/images/historypalace_logo_light.png")
        self.logoicon = tk.PhotoImage(file="memory/images/historypalace_icon.png")
        self.small_gray_icon = self.gray_icon.subsample(3,3)
        
        self.BG = self.theme["BG"]
        self.FG = self.theme["FG"]
        self.ACCENT1 = self.theme["ACCENT1"]
        self.ACCENT2 = self.theme["ACCENT2"]
        
        self.window.geometry("1200x600")
        self.window.state("zoomed")
        self.window.title("History Palace")
        self.window.config(bg=self.BG)
        self.window.iconphoto(True, self.logoicon)
        
        def fullscreen(event=None):
            current = self.window.attributes("-fullscreen")
            self.window.attributes("-fullscreen", not current)
        
        self.window.bind("<Control-m>", lambda e: self.open_main_menu(self))
        self.window.bind("<Control-d>", lambda e: self.to_dashboard(self))
        self.window.bind("<Control-w>", lambda e: self.close_window(self))
        self.window.bind("<Control-r>", lambda e: self.reload_dashboard(self))
        self.window.bind("<F11>", fullscreen)
        
        self.mainmenu_frame = tk.Frame(
            self.window,
            bg=self.BG,
            highlightbackground=self.ACCENT1,
            highlightthickness=5
        )
        self.mainmenu_frame.place(relx=0.5, rely=0.5, relheight=0.94, relwidth=0.97, anchor="center")
        
        self.wel_main_name = tk.Label(
            self.window,
            text = "Welcome To The" if self.preferences["first_time"] == "true" else f"Welcome Back, {self.preferences["username"] if len(self.preferences["username"]) <= 15 else self.preferences["username"].split()[0]}!",
            font = ("terminal", 18, "bold"),
            bg = self.BG,
            fg = self.FG
        )
        self.wel_main_name.place(relx=0.5, rely=0.11, anchor="center")
        
        self.main_name = tk.Label(
            self.window,
            text = " History Palace ",
            font = ("terminal", 84, "bold"),
            bg = self.BG,
            fg = self.FG
        )
        self.main_name.place(relx=0.5, rely="0.26", anchor="center")
        
        self.main_quote = tk.Label(
            self.window,
            text = random.choice([
                "-Build the sanctuary your memories deserve!",
                "-Every moment is history. Design the palace that holds yours!",
                "-Don't just remember your journey. Architect it!",
                "-Your life is an epic. Step inside and customize every chapter!",
                "-No templates. No boundaries. Just your history, preserved forever!",
                "-Curate your past, chronicle your present, and design your archive!",
                "-Time moves forward, but your palace stands eternal!",
                "-Time to begin the limitless adventure of your epic!"
            ]),
            bg=self.BG,
            fg=self.ACCENT2,
            font=("terminal", 22, "italic")
        )
        self.main_quote.place(relx=0.6, rely=0.41, anchor="center")
        

        self.get_started_btn = tk.Button(
            self.window,
            text="Get Started" if self.preferences["first_time"] == "true" else "Enter",
            font=("terminal", 28, "bold"),
            bg=self.BG,
            fg=self.FG,
            width=20,
            relief="ridge",
            activebackground=self.BG,
            activeforeground=self.FG,
            command = self.after_main_menu if self.preferences["first_time"] == "true" else self.to_dashboard
        )
        self.get_started_btn.place(relx=0.3, rely=0.7, anchor="center")
        
        self.exit_btn = tk.Button(
            self.window,
            text="Exit",
            font=("terminal", 28, "bold"),
            bg=self.BG,
            fg=self.FG,
            width=20,
            relief="ridge",
            activebackground=self.BG,
            activeforeground=self.FG,
            command=self.close_window
        )
        self.exit_btn.place(relx=0.7, rely=0.7, anchor="center")
    
    def reload_dashboard(self, event=None):
        if self.current_window == "dashboard":
            self.clear_window()
        
            self.to_dashboard()
    
    def clear_window(self):
        for w in self.window.winfo_children():
            w.place_forget()
    
    def close_window(self, event=None):
        self.window.destroy()
    
    def after_main_menu(self):
        self.current_window = "enter_name_menu"
        self.clear_window()
        
        self.main_name_border = tk.Frame(
            self.window,
            height=730,
            width=550,
            bg=self.BG,
            highlightthickness=5,
            highlightbackground=self.ACCENT1,
            highlightcolor=self.ACCENT2
        )
        self.main_name_border.place(relx=0.5, rely=0.5, anchor="center")
        
        self.go_back_to_main_menu = tk.Button(
            self.window,
            text="GO BACK",
            font=("terminal", 28, "bold"),
            bg=self.BG,
            fg=self.FG,
            width=22,
            height=19,
            relief="flat",
            activebackground=self.BG,
            activeforeground=self.FG,
            command=self.open_main_menu,
            bd=0
        )
        self.go_back_to_main_menu.place(relx=0.162, rely=0.5, anchor="center")

        self.skip_the_naming_btn = tk.Button(
            self.window,
            text="SKIP IT",
            font=("terminal", 28, "bold"),
            bg=self.BG,
            fg=self.FG,
            width=22,
            height=19,
            relief="flat",
            activebackground=self.BG,
            activeforeground=self.FG,
            command=self.to_dashboard,
            bd=0
        )
        self.skip_the_naming_btn.place(relx=0.838, rely=0.5, anchor="center")
        
        # Content inside main box
        
        self.top_head_name = tk.Label(
            self.main_name_border,
            text="What should\nwe call you?",
            font=("terminal", 38, "bold"),
            bg=self.BG,
            fg=self.FG
        )
        self.top_head_name.place(relx=0.5, rely=0.15, anchor="center")
        self.hr_line = tk.Frame(
            self.window,
            highlightbackground=self.FG,
            highlightthickness=0.8,
            width=4,
            bg=self.BG
        )
        self.hr_line.place(relx=0.5, rely=0.33, anchor="center", relheight=0.01, relwidth=0.27)
        
        self.before_enter_name_box_text = tk.Label(
            self.main_name_border,
            bg=self.BG,
            fg=self.FG,
            font=("terminal", 12, "bold"),
            text="Enter your name"
        )
        self.before_enter_name_box_text.place(relx=0.5, rely=0.55, anchor="center")
        
        def save_name(event=None):

            self.preferences["username"] = self.enter_name_box.get() if self.enter_name_box.get().strip() != "" else "user"                        
            with open("memory/config.json", "w") as f:
                json.dump(self.preferences, f, indent=4)
            
            greet = tk.Label(
                self.main_name_border,
                text=f"Hello, {self.preferences["username"].split()[0]}!",
                bg=self.BG,
                fg=self.FG,
                highlightthickness=2,
                highlightbackground=self.ACCENT1,
                font=("terminal", 22, "bold")
            )    
            greet.place(relx=0.5, rely=0.85, anchor="center")
            
            self.preferences["first_time"] = "false"
            
            with open("memory/config.json", "w") as f:
                json.dump(self.preferences, f, indent=4)
                
            self.window.after(1500, self.to_dashboard)

        self.enter_name_box = tk.Entry(
            self.main_name_border,
            bg=self.BG,
            fg=self.ACCENT2,
            insertbackground=self.FG,
            font=("fixedsys", 18, "bold"),
            relief="ridge",
            highlightthickness=2,
            highlightbackground=self.ACCENT1,
            width=23,
            justify="center"
        )
        self.enter_name_box.place(relx=0.5, rely=0.6, anchor="center", relwidth=0.8, relheight=0.06)
        self.enter_name_box.bind("<Return>", save_name)

        self.submit_name_begin_btn = tk.Button(
            self.main_name_border,
            text="Done!",
            font=("terminal", 17, "bold"),
            bg=self.FG,
            fg=self.ACCENT1,
            activebackground=self.FG,
            activeforeground=self.ACCENT1,
            relief="flat",
            command=save_name
        )
        self.submit_name_begin_btn.place(relx=0.5, rely=0.7, anchor="center", relheight=0.05, relwidth=0.3)
        self.submit_name_begin_btn.bind("<Return>", save_name)
        
        
    def open_main_menu(self, event=None):
        self.current_window = "main_menu"
        self.clear_window()
        
        self.mainmenu_frame.place(relx=0.5, rely=0.5, relheight=0.94, relwidth=0.97, anchor="center")
        self.wel_main_name.place(relx=0.5, rely=0.11, anchor="center")
        self.main_name.place(relx=0.5, rely="0.26", anchor="center")
        self.main_quote.place(relx=0.6, rely=0.41, anchor="center")
        self.get_started_btn.place(relx=0.3, rely=0.7, anchor="center")
        self.exit_btn.place(relx=0.7, rely=0.7, anchor="center")
    
    def to_dashboard(self, event=None):
        self.current_window = "dashboard"
        self.window.bind("<Control-r>", )
        self.clear_window()
        
        # HEADER
        
        self.dashboard_header_frame = tk.Frame(
            self.window,
            highlightbackground=self.ACCENT1,
            highlightthickness=5,
            bg=self.BG
        )
        self.dashboard_header_frame.place(relx=0.605, rely=0.12, anchor="center", relheight=0.2, relwidth=0.77)
        
        self.dashboard_greeting = tk.Label(
            self.dashboard_header_frame,
            text="History Palace",
            bg=self.BG,
            fg=self.FG,
            font=("Terminal", 48, "bold")
        )
        self.dashboard_greeting.place(relx=0.4, rely=0.4, anchor="center")
        
        self.dashboard_greeting_bottom = tk.Label(
            self.dashboard_header_frame,
            text="-Where Every Memory Finds Its Place!",
            bg=self.BG,
            fg=self.ACCENT2,
            font=("Fixedsys", 18, "bold")
        )
        self.dashboard_greeting_bottom.place(relx=0.4, rely=0.8, anchor="center")
        
        self.dashboard_name_btn = tk.Button(
            self.dashboard_header_frame,
            text=self.preferences["username"] if len(self.preferences["username"]) <= 15 else self.preferences["username"].split()[0],
            fg=self.FG,
            bg=self.BG,
            font=("Fixedsys", 28, "bold"),
            relief="ridge",
            activebackground=self.BG,
            activeforeground=self.FG
        )
        self.dashboard_name_btn.place(relx=0.86, rely=0.4, anchor="center")
        
        # SIDEBAR
        
        self.dashboard_sidebar_frame = tk.Frame(
            self.window,
            highlightbackground=self.ACCENT1,
            highlightthickness=5,
            bg=self.BG
        )
        self.dashboard_sidebar_frame.place(relx=0.11, rely=0.498, anchor="center", relheight=0.96, relwidth=0.2)
        
        self.dashboard_sidebar_main_panel = tk.Frame(
            self.dashboard_sidebar_frame,
            bg=self.ACCENT1,
            highlightbackground=self.ACCENT1,
            highlightthickness=2
        )
        self.dashboard_sidebar_main_panel.place(relx=0.5, rely=0.535, anchor="center", relwidth=0.95, relheight=0.77)
        
        self.dashboard_settings_btn = tk.Button(
            self.dashboard_sidebar_frame,
            text="⚙ Settings",
            font=("Terminal", 22),
            bg=self.BG,
            fg=self.FG,
            activebackground=self.BG,
            activeforeground=self.FG,
            relief="ridge",
            width=17,
            height=1,
            state="disabled"
        )
        self.dashboard_settings_btn.place(relx=0.5, rely=0.96, anchor="center")

        self.dashboard_user_history_btn = tk.Button(
            self.dashboard_sidebar_frame,
            text="▣ My History",
            font=("Terminal", 22),
            bg=self.BG,
            fg=self.FG,
            activebackground=self.BG,
            activeforeground=self.FG,
            relief="ridge",
            width=17,
            height=1,
            command=None,
            state="disabled"
        )
        self.dashboard_user_history_btn.place(relx=0.5, rely=0.04, anchor="center")        
        
        def create_chapter():
            
            hpf = HPFiles()
            
            dialog = tk.Toplevel(self.window)
            dialog.title("Create New Chapter")
            dialog.config(bg=self.BG)
            dialog.geometry("300x200")
            dialog.resizable(False, False)
            dialog.protocol("WM_DELETE_WINDOW", lambda: None)
            
            label = tk.Label(
                dialog,
                text="Chapter Name:",
                font=("Terminal", 18, "bold"),
                bg=self.BG,
                fg=self.FG
            )
            label.place(relx=0.5, rely=0.2, anchor="center")
            self.filename_entry = tk.Entry(
                dialog,
                bg=self.BG,
                fg=self.ACCENT2,
                insertbackground=self.FG,
                font=("fixedsys", 15),
                relief="ridge",
                highlightthickness=2,
                highlightbackground=self.ACCENT1,
                width=23,
                justify="center"
            )
            self.filename_entry.place(relx=0.5, rely=0.55, anchor="center")
            self.filename_entry.focus()
            
            self.dashboard_create_new_btn.config(state="disabled")
            
            def submit_btn(event=None):
                
                filename = self.filename_entry.get()
                
                if not hpf.create_ch(filename):
                    warning_label = tk.Label(
                        dialog,
                        text="File Already Exists!!",
                        bg=self.BG,
                        fg="#D42B2B",
                        font=("Terminal", 17, "bold")
                    )
                    warning_label.place(relx=0.5, rely=0.35, anchor="center")
                    self.window.after(7500, warning_label.destroy)
                    
                elif hpf.create_ch(filename) == "invalid":
                    warning_label = tk.Label(
                        dialog,
                        text="Invalid Name!!",
                        bg=self.BG,
                        fg="#D42B2B",
                        font=("Terminal", 17, "bold")
                    )
                    warning_label.place(relx=0.5, rely=0.35, anchor="center")
                    self.window.after(7500, warning_label.destroy)
                else:
                                      
                    hpf.create_ch(filename)
                    
                    dialog.destroy()
                
                    self.dashboard_create_new_btn.config(state="normal") 
                    
                self.reload_dashboard()
                
            done_btn = tk.Button(
                dialog,
                text="Done!",
                bg=self.BG,
                fg=self.FG,
                font=("Terminal", 14),
                command=submit_btn,
                padx=20,
                pady=5,
                relief="ridge",
                activebackground=self.BG,
                activeforeground=self.FG
            )
            done_btn.place(relx=0.5, rely=0.8, anchor="center")
            dialog.bind("<Return>", submit_btn)
            
        self.dashboard_create_new_btn = tk.Button(
            self.dashboard_sidebar_frame,
            text="＋ New Chapter",
            font=("Terminal", 22),
            bg=self.BG,
            fg=self.FG,
            activebackground=self.BG,
            activeforeground=self.FG,
            relief="ridge",
            width=17,
            height=1,
            command=create_chapter
        )
        self.dashboard_create_new_btn.place(relx=0.5, rely=0.11, anchor="center")
        
        self.user_files = os.listdir("memory/user")
        
        self.user_file_names = tk.Frame(
            self.dashboard_sidebar_main_panel,
            bg=self.BG,
        )
        self.user_file_names.place(relx=0.5, rely=0.02, anchor="n", relwidth=0.95, relheight=0.96)
        
        self.sidebar_file_names_btns = []
        
        for i, j in enumerate(self.user_files):
            w = tk.Button(
                self.user_file_names,
                bg=self.BG,
                fg=self.FG,
                text=self.user_files[i].removesuffix(".txt") if self.user_files[i] != ".txt" else self.user_files[i],
                font=("fixedsys", 16),
                activebackground=self.ACCENT1,
                activeforeground=self.BG,
                relief="flat",
                command=lambda i=i: self.open_file(self.user_files[i])
            )
            self.sidebar_file_names_btns.append(w)
            ry = 0.02 if len(self.sidebar_file_names_btns) == 0 else len(self.sidebar_file_names_btns) / 100 * 7
            w.place(relx=0.5, rely=ry, anchor="center", relwidth=0.95, relheight=0.05)
        
        # MAIN
        
        self.dashboard_main_frame = tk.Frame(
            self.window,
            highlightbackground=self.ACCENT1,
            highlightthickness=5,
            bg=self.BG
        )
        self.dashboard_main_frame.place(relx=0.605, rely=0.61, anchor="center", relheight=0.73, relwidth=0.77)
        
        self.logo_temp_widget = tk.Label(
            self.dashboard_main_frame,
            image=self.small_gray_icon,
            bg=self.BG,
            borderwidth=0
        )
        self.logo_temp_widget.place(relx=0.5, rely=0.5, anchor="center")
        
        
    def open_file(self, file):
        
        with open(f"memory/user/{file}", "r") as f:
            content = f.read()
        
        if self.selected_file_name == None:
            self.selected_file_name = file
            
            self.logo_temp_widget.place_forget()
            
            self.workspace = ScrolledText(
                self.dashboard_main_frame,
                font=("Fixedsys", 16),
                bg=self.BG,
                fg=self.ACCENT2,
                wrap="word",
                undo=True,
                padx=20, pady=20,
                width=113, height=24,
                bd=0,
                insertbackground=self.FG
            )
            self.workspace.place(relx=0.5, rely=0.528, anchor="center")
            self.workspace.vbar.pack_forget()
            
            self.workspace.insert("1.0", content)

            self.name_heading = tk.Label(
                self.dashboard_main_frame,
                text=file,
                bg=self.BG,
                fg=self.FG,
                font=("Terminal", 16, "bold")
            )
            self.name_heading.place(relx=0.5, rely=0.03, anchor="center")
    
        else:
            for w in self.user_file_names.winfo_children():
                if isinstance(w, tk.Button):
                    w.config(state="normal", bg=self.BG)
            
            self.workspace.place_forget()
            self.name_heading.place_forget()
            
            self.name_heading = tk.Label(
                self.dashboard_main_frame,
                text=file,
                bg=self.BG,
                fg=self.FG,
                font=("Terminal", 16, "bold")
            )
            self.name_heading.place(relx=0.5, rely=0.03, anchor="center")
                        
            self.workspace = ScrolledText(
                self.dashboard_main_frame,
                font=("Fixedsys", 16),
                bg=self.BG,
                fg=self.ACCENT2,
                wrap="word",
                undo=True,
                padx=20, pady=20,
                width=113, height=24,
                bd=0,
                insertbackground=self.FG
            )
            self.workspace.place(relx=0.5, rely=0.528, anchor="center")
            self.workspace.vbar.pack_forget()
        
            self.workspace.insert("1.0", content)
            
            self.logo_temp_widget.place(relx=0.5, rely=0.5, anchor="center")
        
        def save_chapter(event=None):
            output_data = self.workspace.get("1.0", "end-1c")

            with open(f"memory/user/{file}", "w") as f:
                f.write(output_data)
        self.window.bind("<Control-s>", save_chapter)
            
        def delete_chapter():
            os.remove(f"memory/user/{file}")
            
            self.reload_dashboard()
        
        for w in self.sidebar_file_names_btns:
            if f"{w["text"]}.txt" == file or w["text"] == file:
                w.config(bg=self.ACCENT1, state="disabled")
        
        def close_chapter():
            self.workspace.place_forget()
            self.name_heading.place_forget()
            self.close_chapter_btn.place_forget()
            self.save_chapter_btn.place_forget()
            
            self.logo_temp_widget.place(relx=0.5, rely=0.5, anchor="center")
            
            for w in self.user_file_names.winfo_children():
                if isinstance(w, tk.Button):
                    w.config(state="normal", bg=self.BG)
        
        self.close_chapter_btn = tk.Button(
            self.dashboard_main_frame,
            bg=self.BG,
            fg=self.ACCENT2,
            text="❌",
            font=("Terminal", 16),
            activebackground=self.BG,
            activeforeground=self.ACCENT2,
            relief="flat",
            bd=0,
            command=close_chapter
        )
        self.close_chapter_btn.place(relx=0.93, rely=0.04, anchor="center")
        
        self.save_chapter_btn = tk.Button(
            self.dashboard_main_frame,
            bg=self.BG,
            fg=self.ACCENT2,
            text="💾",
            font=("Fixedsys", 16),
            activebackground=self.BG,
            activeforeground=self.ACCENT2,
            relief="flat",
            bd=0,
            command=save_chapter
        )
        self.save_chapter_btn.place(relx=0.9, rely=0.04, anchor="center")
        self.delete_btn = tk.Button(
            self.dashboard_main_frame,
            bg=self.BG,
            fg=self.ACCENT2,
            text="🗑️",
            font=("Fixedsys", 16),
            activebackground=self.BG,
            activeforeground=self.ACCENT2,
            relief="flat",
            bd=0,
            command=delete_chapter
        )
        self.delete_btn.place(relx=0.97, rely=0.04, anchor="center")