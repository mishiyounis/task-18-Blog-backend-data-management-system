import customtkinter as ctk
from tkinter import messagebox, ttk
from datetime import datetime
import sqlite3

from database import *
from auth import authenticate_user

# ==================== CONFIGURATION ====================
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# ==================== MAIN GUI APPLICATION ====================
class BlogBackendSystem:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title(" Blog Backend Management System")
        self.root.geometry("1400x800")
        
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (1400 // 2)
        y = (self.root.winfo_screenheight() // 2) - (800 // 2)
        self.root.geometry(f"1400x800+{x}+{y}")
        
        init_database()
        
        self.current_user = None
        self.user_likes = {}
        
        self.main_container = ctk.CTkFrame(self.root, fg_color="#f0f2f5")
        self.main_container.pack(fill="both", expand=True)
        
        self.show_login_screen()
        self.root.mainloop()
    
    def clear_window(self):
        for widget in self.main_container.winfo_children():
            widget.destroy()
    
    def has_user_liked(self, user_id, post_id):
        if user_id not in self.user_likes:
            return False
        return post_id in self.user_likes[user_id]
    
    def add_user_like(self, user_id, post_id):
        if user_id not in self.user_likes:
            self.user_likes[user_id] = []
        if post_id not in self.user_likes[user_id]:
            self.user_likes[user_id].append(post_id)
    
    # ==================== LOGIN SCREENS ====================
    def show_login_screen(self):
        self.clear_window()
        
        left_frame = ctk.CTkFrame(self.main_container, width=500, corner_radius=0, fg_color="white")
        left_frame.pack(side="left", fill="both", expand=True)
        
        ctk.CTkLabel(left_frame, text=" BLOG", font=ctk.CTkFont(size=48, weight="bold"),
                    text_color="#4A90E2").pack(pady=(100, 20))
        ctk.CTkLabel(left_frame, text="Backend Management System", font=ctk.CTkFont(size=24, weight="bold"),
                    text_color="#2C3E50").pack()
        ctk.CTkLabel(left_frame, text="Manage posts, users, and comments", 
                    font=ctk.CTkFont(size=14), text_color="#7F8C8D").pack(pady=10)
        
        features = [" Create & Edit Posts", " Comment System", " User Management", " Admin Dashboard"]
        for feature in features:
            ctk.CTkLabel(left_frame, text=feature, font=ctk.CTkFont(size=13),
                        text_color="#4A90E2").pack(pady=5)
        
        right_frame = ctk.CTkFrame(self.main_container, width=800, corner_radius=0, fg_color="#f0f2f5")
        right_frame.pack(side="right", fill="both", expand=True)
        
        login_card = ctk.CTkFrame(right_frame, width=450, height=450, corner_radius=25,
                                  fg_color="white", border_width=1, border_color="#E0E0E0")
        login_card.pack(expand=True, pady=100)
        
        ctk.CTkLabel(login_card, text="Welcome Back!", font=ctk.CTkFont(size=32, weight="bold"),
                    text_color="#2C3E50").pack(pady=(40, 10))
        ctk.CTkLabel(login_card, text="Login to your account", font=ctk.CTkFont(size=14),
                    text_color="#7F8C8D").pack(pady=(0, 30))
        
        self.login_username = ctk.CTkEntry(login_card, width=300, height=45,
                                           placeholder_text="Username",
                                           font=ctk.CTkFont(size=14),
                                           fg_color="#F8F9FA", border_color="#E0E0E0")
        self.login_username.pack(pady=10)
        
        self.login_password = ctk.CTkEntry(login_card, width=300, height=45,
                                           placeholder_text="Password", show="*",
                                           font=ctk.CTkFont(size=14),
                                           fg_color="#F8F9FA", border_color="#E0E0E0")
        self.login_password.pack(pady=10)
        
        ctk.CTkButton(login_card, text="Login", width=300, height=45,
                     fg_color="#4A90E2", hover_color="#357ABD",
                     font=ctk.CTkFont(size=14, weight="bold"),
                     command=self.login).pack(pady=20)
        
        button_frame = ctk.CTkFrame(login_card, fg_color="transparent")
        button_frame.pack(pady=10)
        
        ctk.CTkButton(button_frame, text="Create Account", width=160, height=40,
                     fg_color="transparent", border_width=2, border_color="#27AE60",
                     text_color="#27AE60", hover_color="#E8F8F0",
                     command=self.show_register_screen).pack(side="left", padx=5)
        
        ctk.CTkButton(button_frame, text="Continue as Guest", width=160, height=40,
                     fg_color="transparent", border_width=2, border_color="#F39C12",
                     text_color="#F39C12", hover_color="#FEF5E8",
                     command=self.show_guest_dashboard).pack(side="left", padx=5)
        
        self.login_username.bind('<Return>', lambda e: self.login())
        self.login_password.bind('<Return>', lambda e: self.login())
    
    def show_register_screen(self):
        self.clear_window()
        
        bg_frame = ctk.CTkFrame(self.main_container, fg_color="#f0f2f5")
        bg_frame.pack(fill="both", expand=True)
        
        reg_card = ctk.CTkFrame(bg_frame, width=550, height=650, corner_radius=25,
                                fg_color="white", border_width=1, border_color="#E0E0E0")
        reg_card.pack(expand=True, pady=40)
        
        ctk.CTkLabel(reg_card, text="Create Account", font=ctk.CTkFont(size=32, weight="bold"),
                    text_color="#2C3E50").pack(pady=(40, 10))
        ctk.CTkLabel(reg_card, text="Join our blogging community", font=ctk.CTkFont(size=14),
                    text_color="#7F8C8D").pack(pady=(0, 30))
        
        self.reg_username = ctk.CTkEntry(reg_card, width=350, height=42,
                                         placeholder_text="Username *",
                                         font=ctk.CTkFont(size=13),
                                         fg_color="#F8F9FA", border_color="#E0E0E0")
        self.reg_username.pack(pady=8)
        
        self.reg_email = ctk.CTkEntry(reg_card, width=350, height=42,
                                      placeholder_text="Email *",
                                      font=ctk.CTkFont(size=13),
                                      fg_color="#F8F9FA", border_color="#E0E0E0")
        self.reg_email.pack(pady=8)
        
        self.reg_fullname = ctk.CTkEntry(reg_card, width=350, height=42,
                                         placeholder_text="Full Name (optional)",
                                         font=ctk.CTkFont(size=13),
                                         fg_color="#F8F9FA", border_color="#E0E0E0")
        self.reg_fullname.pack(pady=8)
        
        self.reg_password = ctk.CTkEntry(reg_card, width=350, height=42,
                                         placeholder_text="Password *", show="*",
                                         font=ctk.CTkFont(size=13),
                                         fg_color="#F8F9FA", border_color="#E0E0E0")
        self.reg_password.pack(pady=8)
        
        self.reg_confirm = ctk.CTkEntry(reg_card, width=350, height=42,
                                        placeholder_text="Confirm Password *", show="*",
                                        font=ctk.CTkFont(size=13),
                                        fg_color="#F8F9FA", border_color="#E0E0E0")
        self.reg_confirm.pack(pady=8)
        
        ctk.CTkButton(reg_card, text="Register", width=350, height=45,
                     fg_color="#27AE60", hover_color="#1E8449",
                     font=ctk.CTkFont(size=14, weight="bold"),
                     command=self.register).pack(pady=20)
        
        ctk.CTkButton(reg_card, text="← Back to Login", width=350, height=40,
                     fg_color="transparent", border_width=2, border_color="#4A90E2",
                     text_color="#4A90E2", hover_color="#E8F0FE",
                     command=self.show_login_screen).pack()
    
    def register(self):
        username = self.reg_username.get().strip()
        email = self.reg_email.get().strip()
        password = self.reg_password.get()
        confirm = self.reg_confirm.get()
        fullname = self.reg_fullname.get().strip()
        
        if not all([username, email, password]):
            messagebox.showerror("Error", "Username, Email and Password are required!")
            return
        
        if password != confirm:
            messagebox.showerror("Error", "Passwords do not match!")
            return
        
        if len(password) < 4:
            messagebox.showerror("Error", "Password must be at least 4 characters!")
            return
        
        try:
            register_user(username, email, password, fullname)
            messagebox.showinfo("Success", "Account created! Please login.")
            self.show_login_screen()
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "Username or Email already exists!")
    
    def login(self):
        username = self.login_username.get().strip()
        password = self.login_password.get()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter username and password!")
            return
        
        user = authenticate_user(username, password)
        
        if user:
            self.current_user = user
            messagebox.showinfo("Welcome", f"Welcome back, {user['username']}!")
            self.show_dashboard()
        else:
            messagebox.showerror("Error", "Invalid username or password!")
    
    def show_guest_dashboard(self):
        self.current_user = {'username': 'Guest', 'role': 'guest', 'id': -1}
        self.show_dashboard()
    
    # ==================== MAIN DASHBOARD ====================
    def show_dashboard(self):
        self.clear_window()
        
        # Sidebar
        sidebar = ctk.CTkFrame(self.main_container, width=280, corner_radius=0, fg_color="white")
        sidebar.pack(side="left", fill="y")
        sidebar.configure(border_width=1, border_color="#E0E0E0")
        
        ctk.CTkLabel(sidebar, text=" BLOG CMS", font=ctk.CTkFont(size=22, weight="bold"),
                    text_color="#4A90E2").pack(pady=(30, 10))
        
        # User Info
        profile_frame = ctk.CTkFrame(sidebar, fg_color="#F8F9FA", corner_radius=15)
        profile_frame.pack(pady=20, padx=15, fill="x")
        
        ctk.CTkLabel(profile_frame, text="👤", font=ctk.CTkFont(size=40)).pack(pady=(15, 5))
        ctk.CTkLabel(profile_frame, text=self.current_user['username'], 
                    font=ctk.CTkFont(size=16, weight="bold"),
                    text_color="#2C3E50").pack()
        
        role = self.current_user.get('role', 'guest')
        role_color = "#4A90E2" if role == "admin" else ("#27AE60" if role == "user" else "#F39C12")
        role_bg_color = "#E8F0FE" if role == "admin" else ("#E8F8F0" if role == "user" else "#FEF5E8")
        
        ctk.CTkLabel(profile_frame, text=role.upper(), font=ctk.CTkFont(size=11, weight="bold"),
                    text_color=role_color, fg_color=role_bg_color, corner_radius=10).pack(pady=(5, 15))
        
        # Navigation - Based on User Role
        nav_buttons = [
            (" Dashboard", self.show_dashboard),
            (" View Posts", self.show_posts_list),
            (" Search Posts", self.show_search_posts),
        ]
        
        if self.current_user.get('role') in ['admin', 'user']:
            nav_buttons.append((" Create Post", self.show_create_post))
            nav_buttons.append((" My Comments", self.show_my_comments))
            nav_buttons.append((" My Profile", self.show_my_profile))
        
        if self.current_user.get('role') == 'admin':
            nav_buttons.extend([
                (" Manage Users", self.show_manage_users),
                (" Manage All Posts", self.show_manage_posts),
                (" Manage Comments", self.show_manage_comments),
                (" Blog Stats", self.show_blog_stats),
            ])
        
        nav_buttons.append((" Logout", self.logout))
        
        for text, command in nav_buttons:
            btn = ctk.CTkButton(sidebar, text=text, command=command,
                               fg_color="transparent", text_color="#2C3E50",
                               hover_color="#E8F0FE", anchor="w", height=40,
                               font=ctk.CTkFont(size=13),
                               corner_radius=10)
            btn.pack(pady=3, padx=15, fill="x")
        
        self.main_content = ctk.CTkFrame(self.main_container, fg_color="#f0f2f5", corner_radius=0)
        self.main_content.pack(side="right", fill="both", expand=True)
        
        self.show_welcome_dashboard()
    
    def show_welcome_dashboard(self):
        self.clear_content()
        
        header = ctk.CTkFrame(self.main_content, height=120, fg_color="#4A90E2", corner_radius=0)
        header.pack(fill="x")
        
        ctk.CTkLabel(header, text=f"Welcome, {self.current_user['username']}! ", 
                    font=ctk.CTkFont(size=28, weight="bold"),
                    text_color="white").pack(pady=40)
        
        # Statistics Cards - ONLY for ADMIN
        if self.current_user.get('role') == 'admin':
            stats = get_blog_stats()
            
            stats_frame = ctk.CTkFrame(self.main_content, fg_color="transparent")
            stats_frame.pack(pady=30, padx=30, fill="x")
            
            cards = [
                (" Total Posts", str(stats['total_posts']), "#4A90E2"),
                (" Total Users", str(stats['total_users']), "#27AE60"),
                (" Total Comments", str(stats['total_comments']), "#F39C12"),
                (" Total Likes", str(stats['total_likes']), "#E74C3C"),
            ]
            
            for i, (title, value, color) in enumerate(cards):
                card = ctk.CTkFrame(stats_frame, fg_color="white", corner_radius=15, border_width=1, border_color="#E0E0E0")
                card.grid(row=0, column=i, padx=10, pady=10, sticky="nsew")
                stats_frame.grid_columnconfigure(i, weight=1)
                
                ctk.CTkLabel(card, text=title, font=ctk.CTkFont(size=14, weight="bold"),
                            text_color="#7F8C8D").pack(pady=(20, 5))
                ctk.CTkLabel(card, text=value, font=ctk.CTkFont(size=32, weight="bold"),
                            text_color=color).pack(pady=(5, 20))
        
        # For normal user - show welcome message only
        elif self.current_user.get('role') == 'user':
            info_frame = ctk.CTkFrame(self.main_content, fg_color="transparent")
            info_frame.pack(pady=30, padx=30, fill="x")
            
            info_card = ctk.CTkFrame(info_frame, fg_color="white", corner_radius=15, border_width=1, border_color="#E0E0E0")
            info_card.pack(fill="x", padx=10, pady=10)
            
            ctk.CTkLabel(info_card, text=" Welcome to Blog Platform", 
                        font=ctk.CTkFont(size=20, weight="bold"),
                        text_color="#27AE60").pack(pady=(20, 5))
            ctk.CTkLabel(info_card, text="Create posts, share your thoughts, and engage with the community!", 
                        font=ctk.CTkFont(size=13),
                        text_color="#7F8C8D").pack(pady=(0, 20))
        
        # For guest user - show login prompt
        else:
            info_frame = ctk.CTkFrame(self.main_content, fg_color="transparent")
            info_frame.pack(pady=30, padx=30, fill="x")
            
            info_card = ctk.CTkFrame(info_frame, fg_color="white", corner_radius=15, border_width=1, border_color="#E0E0E0")
            info_card.pack(fill="x", padx=10, pady=10)
            
            ctk.CTkLabel(info_card, text=" You are browsing as Guest", 
                        font=ctk.CTkFont(size=18, weight="bold"),
                        text_color="#F39C12").pack(pady=(20, 5))
            ctk.CTkLabel(info_card, text="Login or Register to create posts, like content, and add comments!", 
                        font=ctk.CTkFont(size=13),
                        text_color="#7F8C8D").pack(pady=(0, 20))
            
            btn_frame = ctk.CTkFrame(info_card, fg_color="transparent")
            btn_frame.pack(pady=(0, 20))
            
            ctk.CTkButton(btn_frame, text="Login", width=120, height=35,
                         fg_color="#4A90E2", hover_color="#357ABD",
                         command=self.show_login_screen).pack(side="left", padx=10)
            
            ctk.CTkButton(btn_frame, text="Register", width=120, height=35,
                         fg_color="#27AE60", hover_color="#1E8449",
                         command=self.show_register_screen).pack(side="left", padx=10)
        
        # Recent Posts - Show for all users
        recent_frame = ctk.CTkFrame(self.main_content, fg_color="white", corner_radius=15, border_width=1, border_color="#E0E0E0")
        recent_frame.pack(pady=20, padx=30, fill="both", expand=True)
        
        ctk.CTkLabel(recent_frame, text=" Recent Posts", font=ctk.CTkFont(size=18, weight="bold"),
                    text_color="#2C3E50").pack(anchor="w", padx=20, pady=(15, 10))
        
        recent_scroll = ctk.CTkScrollableFrame(recent_frame, fg_color="transparent", height=250)
        recent_scroll.pack(fill="both", expand=True, padx=10, pady=5)
        
        recent_posts = get_all_posts(limit=10)
        
        if recent_posts:
            for post in recent_posts:
                post_frame = ctk.CTkFrame(recent_scroll, fg_color="#F8F9FA", corner_radius=10)
                post_frame.pack(fill="x", pady=5)
                
                ctk.CTkLabel(post_frame, text=f" {post['title']}", font=ctk.CTkFont(size=14, weight="bold"),
                            text_color="#2C3E50").pack(side="left", padx=15, pady=10)
                
                ctk.CTkLabel(post_frame, text=f"by {post['author_name']} | {post['category']} | ❤️ {post['likes']}",
                            font=ctk.CTkFont(size=11), text_color="#7F8C8D").pack(side="left", padx=15)
                
                ctk.CTkButton(post_frame, text="View", width=60, height=28,
                             fg_color="#4A90E2", hover_color="#357ABD",
                             font=ctk.CTkFont(size=11),
                             command=lambda p=post: self.view_post_detail(p['post_id'])).pack(side="right", padx=10)
        else:
            ctk.CTkLabel(recent_scroll, text="No posts yet. Be the first to create a post!",
                        font=ctk.CTkFont(size=14), text_color="#7F8C8D").pack(pady=30)
    
    # ==================== CREATE POST ====================
    def show_create_post(self):
        if self.current_user.get('role') == 'guest':
            messagebox.showerror("Error", "Guest users cannot create posts! Please register or login.")
            return
        
        self.clear_content()
        
        header = ctk.CTkFrame(self.main_content, height=80, fg_color="#27AE60", corner_radius=0)
        header.pack(fill="x")
        ctk.CTkLabel(header, text="Create New Post", font=ctk.CTkFont(size=24, weight="bold"),
                    text_color="white").pack(pady=25)
        
        form_scroll = ctk.CTkScrollableFrame(self.main_content, fg_color="transparent")
        form_scroll.pack(expand=True, fill="both", padx=40, pady=20)
        
        card = ctk.CTkFrame(form_scroll, fg_color="white", corner_radius=20, border_width=1, border_color="#E0E0E0")
        card.pack(fill="both", expand=True, padx=10, pady=10)
        
        ctk.CTkLabel(card, text="Post ID:", font=ctk.CTkFont(size=14, weight="bold"),
                    text_color="#2C3E50").pack(anchor="w", padx=30, pady=(20, 5))
        post_id_entry = ctk.CTkEntry(card, width=400, height=40, placeholder_text="e.g., POST001",
                                    fg_color="#F8F9FA", border_color="#E0E0E0")
        post_id_entry.pack(anchor="w", padx=30, pady=5)
        
        ctk.CTkLabel(card, text="Title:", font=ctk.CTkFont(size=14, weight="bold"),
                    text_color="#2C3E50").pack(anchor="w", padx=30, pady=(15, 5))
        title_entry = ctk.CTkEntry(card, width=600, height=40, placeholder_text="Post title",
                                  fg_color="#F8F9FA", border_color="#E0E0E0")
        title_entry.pack(anchor="w", padx=30, pady=5)
        
        ctk.CTkLabel(card, text="Category:", font=ctk.CTkFont(size=14, weight="bold"),
                    text_color="#2C3E50").pack(anchor="w", padx=30, pady=(15, 5))
        category_entry = ctk.CTkEntry(card, width=300, height=40, placeholder_text="e.g., Technology, Lifestyle",
                                     fg_color="#F8F9FA", border_color="#E0E0E0")
        category_entry.pack(anchor="w", padx=30, pady=5)
        
        ctk.CTkLabel(card, text="Tags (comma separated):", font=ctk.CTkFont(size=14, weight="bold"),
                    text_color="#2C3E50").pack(anchor="w", padx=30, pady=(15, 5))
        tags_entry = ctk.CTkEntry(card, width=400, height=40, placeholder_text="python, coding, tutorial",
                                 fg_color="#F8F9FA", border_color="#E0E0E0")
        tags_entry.pack(anchor="w", padx=30, pady=5)
        
        ctk.CTkLabel(card, text="Content:", font=ctk.CTkFont(size=14, weight="bold"),
                    text_color="#2C3E50").pack(anchor="w", padx=30, pady=(15, 5))
        content_text = ctk.CTkTextbox(card, width=800, height=250, fg_color="#F8F9FA", border_color="#E0E0E0")
        content_text.pack(anchor="w", padx=30, pady=5)
        
        def save_post():
            post_id = post_id_entry.get().strip().upper()
            title = title_entry.get().strip()
            category = category_entry.get().strip()
            tags = tags_entry.get().strip()
            content = content_text.get("1.0", "end-1c").strip()
            
            if not all([post_id, title, category, content]):
                messagebox.showerror("Error", "Post ID, Title, Category and Content are required!")
                return
            
            try:
                create_post(post_id, title, content, self.current_user['id'],
                           self.current_user['username'], category, tags)
                messagebox.showinfo("Success", "Post created successfully!")
                self.show_posts_list()
            except sqlite3.IntegrityError:
                messagebox.showerror("Error", "Post ID already exists!")
        
        ctk.CTkButton(card, text=" Publish Post", width=350, height=50,
                     fg_color="#27AE60", hover_color="#1E8449",
                     font=ctk.CTkFont(size=15, weight="bold"),
                     command=save_post).pack(pady=30)
    
    # ==================== VIEW POSTS ====================
    def show_posts_list(self):
        self.clear_content()
        
        header = ctk.CTkFrame(self.main_content, height=80, fg_color="#4A90E2", corner_radius=0)
        header.pack(fill="x")
        ctk.CTkLabel(header, text="All Posts", font=ctk.CTkFont(size=24, weight="bold"),
                    text_color="white").pack(pady=25)
        
        filter_frame = ctk.CTkFrame(self.main_content, fg_color="white", corner_radius=15, border_width=1, border_color="#E0E0E0")
        filter_frame.pack(pady=15, padx=30, fill="x")
        
        ctk.CTkLabel(filter_frame, text="Filter by Category:", font=ctk.CTkFont(size=13)).pack(side="left", padx=15, pady=10)
        category_var = ctk.StringVar(value="All")
        category_combo = ctk.CTkComboBox(filter_frame, values=["All", "Technology", "Lifestyle", "Travel", "Food", "Other"],
                                        width=150, variable=category_var)
        category_combo.pack(side="left", padx=10)
        
        posts_scroll = ctk.CTkScrollableFrame(self.main_content, fg_color="transparent")
        posts_scroll.pack(expand=True, fill="both", padx=30, pady=(10, 20))
        
        def load_posts():
            for widget in posts_scroll.winfo_children():
                widget.destroy()
            
            category = category_var.get()
            if category != "All":
                posts = get_posts_by_category(category)
            else:
                posts = get_all_posts(limit=100)
            
            if not posts:
                ctk.CTkLabel(posts_scroll, text="No posts found!", font=ctk.CTkFont(size=16),
                            text_color="#7F8C8D").pack(pady=50)
                return
            
            for post in posts:
                post_card = ctk.CTkFrame(posts_scroll, fg_color="#F8F9FA", corner_radius=12, border_width=1, border_color="#E0E0E0")
                post_card.pack(fill="x", pady=8)
                
                ctk.CTkLabel(post_card, text=post['title'], font=ctk.CTkFont(size=16, weight="bold"),
                            text_color="#2C3E50").pack(anchor="w", padx=15, pady=(10, 5))
                
                meta_text = f" {post['post_id']} |  {post['author_name']} |  {post['category']} | ❤️ {post['likes']}"
                ctk.CTkLabel(post_card, text=meta_text, font=ctk.CTkFont(size=11),
                            text_color="#7F8C8D").pack(anchor="w", padx=15)
                
                preview = post['content'][:150] + "..." if len(post['content']) > 150 else post['content']
                ctk.CTkLabel(post_card, text=preview, font=ctk.CTkFont(size=12),
                            text_color="#555", wraplength=800, justify="left").pack(anchor="w", padx=15, pady=(5, 10))
                
                btn_frame = ctk.CTkFrame(post_card, fg_color="transparent")
                btn_frame.pack(fill="x", padx=15, pady=(0, 10))
                
                ctk.CTkButton(btn_frame, text="Read More", width=100, height=30,
                             fg_color="#4A90E2", hover_color="#357ABD",
                             command=lambda p=post: self.view_post_detail(p['post_id'])).pack(side="left", padx=5)
                
                if self.current_user.get('username') == post['author_name'] or self.current_user.get('role') == 'admin':
                    ctk.CTkButton(btn_frame, text="Edit", width=80, height=30,
                                 fg_color="#F39C12", hover_color="#D68910",
                                 command=lambda p=post: self.show_edit_post(p['post_id'])).pack(side="left", padx=5)
                    ctk.CTkButton(btn_frame, text="Delete", width=80, height=30,
                                 fg_color="#E74C3C", hover_color="#C0392B",
                                 command=lambda p=post: self.delete_post_confirm(p['post_id'], load_posts)).pack(side="left", padx=5)
        
        ctk.CTkButton(filter_frame, text="Apply Filter", width=100, command=load_posts,
                     fg_color="#4A90E2", hover_color="#357ABD").pack(side="left", padx=10)
        
        load_posts()
    
    def view_post_detail(self, post_id):
        self.clear_content()
        
        post = get_post_by_id(post_id)
        if not post:
            messagebox.showerror("Error", "Post not found!")
            self.show_posts_list()
            return
        
        comments = get_comments_by_post(post_id)
        is_author = (self.current_user.get('username') == post['author_name'])
        is_registered = self.current_user.get('role') in ['admin', 'user']
        has_liked = self.has_user_liked(self.current_user.get('id'), post_id) if self.current_user.get('id') and self.current_user.get('id') != -1 else False
        
        header = ctk.CTkFrame(self.main_content, height=80, fg_color="#4A90E2", corner_radius=0)
        header.pack(fill="x")
        ctk.CTkLabel(header, text="Post Details", font=ctk.CTkFont(size=24, weight="bold"),
                    text_color="white").pack(pady=25)
        
        main_scroll = ctk.CTkScrollableFrame(self.main_content, fg_color="white", corner_radius=15)
        main_scroll.pack(expand=True, fill="both", padx=30, pady=20)
        
        ctk.CTkLabel(main_scroll, text=post['title'], font=ctk.CTkFont(size=24, weight="bold"),
                    text_color="#2C3E50").pack(anchor="w", pady=(10, 5))
        
        meta = f" {post['post_id']} |  {post['author_name']} |  {post['category']} |  {post['tags']} |  {post['created_at'][:10]}"
        ctk.CTkLabel(main_scroll, text=meta, font=ctk.CTkFont(size=12), text_color="#7F8C8D").pack(anchor="w")
        
        # Like button
        like_frame = ctk.CTkFrame(main_scroll, fg_color="transparent")
        like_frame.pack(anchor="w", pady=10)
        
        if is_registered and not is_author:
            if has_liked:
                ctk.CTkButton(like_frame, text=f"❤️ {post['likes']} (Already Liked)", width=140, height=30,
                             fg_color="#95A5A6", state="disabled").pack(side="left", padx=5)
            else:
                def like_post():
                    if not self.has_user_liked(self.current_user['id'], post_id):
                        update_post_likes(post_id, 1)
                        self.add_user_like(self.current_user['id'], post_id)
                        self.view_post_detail(post_id)
                ctk.CTkButton(like_frame, text=f"❤️ Like ({post['likes']})", width=120, height=30,
                             fg_color="#E74C3C", hover_color="#C0392B", command=like_post).pack(side="left", padx=5)
        else:
            ctk.CTkLabel(like_frame, text=f"❤️ {post['likes']} likes", font=ctk.CTkFont(size=13),
                        text_color="#E74C3C").pack(side="left", padx=5)
        
        ctk.CTkLabel(main_scroll, text="Content:", font=ctk.CTkFont(size=16, weight="bold"),
                    text_color="#2C3E50").pack(anchor="w", pady=(15, 5))
        ctk.CTkLabel(main_scroll, text=post['content'], font=ctk.CTkFont(size=13),
                    text_color="#555", wraplength=900, justify="left").pack(anchor="w")
        
        # Comments
        ctk.CTkLabel(main_scroll, text=f" Comments ({len(comments)})", font=ctk.CTkFont(size=18, weight="bold"),
                    text_color="#2C3E50").pack(anchor="w", pady=(20, 10))
        
        if is_registered:
            comment_frame = ctk.CTkFrame(main_scroll, fg_color="#F8F9FA", corner_radius=10)
            comment_frame.pack(fill="x", pady=10)
            comment_entry = ctk.CTkTextbox(comment_frame, height=80, fg_color="white", border_color="#E0E0E0")
            comment_entry.pack(fill="x", padx=10, pady=10)
            
            def add_new_comment():
                content = comment_entry.get("1.0", "end-1c").strip()
                if not content:
                    messagebox.showerror("Error", "Comment cannot be empty!")
                    return
                add_comment(post_id, self.current_user['username'], 
                           self.current_user.get('email', ''), content)
                messagebox.showinfo("Success", "Comment added!")
                self.view_post_detail(post_id)
            
            ctk.CTkButton(comment_frame, text="Post Comment", width=150, height=35,
                         fg_color="#27AE60", hover_color="#1E8449",
                         command=add_new_comment).pack(pady=(0, 10))
        else:
            ctk.CTkLabel(main_scroll, text=" Please login to comment", font=ctk.CTkFont(size=12),
                        text_color="#7F8C8D").pack(anchor="w", pady=5)
        
        comments_scroll = ctk.CTkScrollableFrame(main_scroll, fg_color="transparent", height=300)
        comments_scroll.pack(fill="both", expand=True, pady=10)
        
        for comment in comments:
            comment_card = ctk.CTkFrame(comments_scroll, fg_color="#F8F9FA", corner_radius=10, border_width=1, border_color="#E0E0E0")
            comment_card.pack(fill="x", pady=5)
            ctk.CTkLabel(comment_card, text=f"👤 {comment['commenter_name']} • {comment['created_at'][:16]}",
                        font=ctk.CTkFont(size=11, weight="bold"), text_color="#4A90E2").pack(anchor="w", padx=15, pady=(10, 5))
            ctk.CTkLabel(comment_card, text=comment['content'], font=ctk.CTkFont(size=12),
                        text_color="#555", wraplength=850).pack(anchor="w", padx=15, pady=(0, 10))
            
            if (self.current_user.get('role') == 'admin') or (self.current_user.get('username') == comment['commenter_name']):
                ctk.CTkButton(comment_card, text="Delete", width=60, height=25,
                             fg_color="#E74C3C", hover_color="#C0392B", font=ctk.CTkFont(size=11),
                             command=lambda cid=comment['id']: [delete_comment(cid), self.view_post_detail(post_id)]
                             ).pack(anchor="e", padx=15, pady=(0, 10))
        
        ctk.CTkButton(main_scroll, text="← Back to Posts", width=150, height=35,
                     fg_color="#95A5A6", hover_color="#7F8C8D",
                     command=self.show_posts_list).pack(pady=20)
    
    def show_edit_post(self, post_id):
        post = get_post_by_id(post_id)
        if not post:
            messagebox.showerror("Error", "Post not found!")
            return
        
        if self.current_user.get('username') != post['author_name'] and self.current_user.get('role') != 'admin':
            messagebox.showerror("Error", "You cannot edit this post!")
            return
        
        self.clear_content()
        
        header = ctk.CTkFrame(self.main_content, height=80, fg_color="#F39C12", corner_radius=0)
        header.pack(fill="x")
        ctk.CTkLabel(header, text="Edit Post", font=ctk.CTkFont(size=24, weight="bold"),
                    text_color="white").pack(pady=25)
        
        form_scroll = ctk.CTkScrollableFrame(self.main_content, fg_color="transparent")
        form_scroll.pack(expand=True, fill="both", padx=40, pady=20)
        
        card = ctk.CTkFrame(form_scroll, fg_color="white", corner_radius=20, border_width=1, border_color="#E0E0E0")
        card.pack(fill="both", expand=True, padx=10, pady=10)
        
        ctk.CTkLabel(card, text="Title:", font=ctk.CTkFont(size=14, weight="bold"),
                    text_color="#2C3E50").pack(anchor="w", padx=30, pady=(20, 5))
        title_entry = ctk.CTkEntry(card, width=600, height=40, fg_color="#F8F9FA", border_color="#E0E0E0")
        title_entry.insert(0, post['title'])
        title_entry.pack(anchor="w", padx=30, pady=5)
        
        ctk.CTkLabel(card, text="Category:", font=ctk.CTkFont(size=14, weight="bold"),
                    text_color="#2C3E50").pack(anchor="w", padx=30, pady=(15, 5))
        category_entry = ctk.CTkEntry(card, width=300, height=40, fg_color="#F8F9FA", border_color="#E0E0E0")
        category_entry.insert(0, post['category'])
        category_entry.pack(anchor="w", padx=30, pady=5)
        
        ctk.CTkLabel(card, text="Tags:", font=ctk.CTkFont(size=14, weight="bold"),
                    text_color="#2C3E50").pack(anchor="w", padx=30, pady=(15, 5))
        tags_entry = ctk.CTkEntry(card, width=400, height=40, fg_color="#F8F9FA", border_color="#E0E0E0")
        tags_entry.insert(0, post['tags'])
        tags_entry.pack(anchor="w", padx=30, pady=5)
        
        ctk.CTkLabel(card, text="Content:", font=ctk.CTkFont(size=14, weight="bold"),
                    text_color="#2C3E50").pack(anchor="w", padx=30, pady=(15, 5))
        content_text = ctk.CTkTextbox(card, width=800, height=250, fg_color="#F8F9FA", border_color="#E0E0E0")
        content_text.insert("1.0", post['content'])
        content_text.pack(anchor="w", padx=30, pady=5)
        
        def update():
            update_post(post_id, title_entry.get().strip(),
                       content_text.get("1.0", "end-1c").strip(),
                       category_entry.get().strip(), tags_entry.get().strip())
            messagebox.showinfo("Success", "Post updated!")
            self.view_post_detail(post_id)
        
        ctk.CTkButton(card, text=" Save Changes", width=300, height=45,
                     fg_color="#F39C12", hover_color="#D68910",
                     font=ctk.CTkFont(size=14, weight="bold"),
                     command=update).pack(pady=30)
    
    def delete_post_confirm(self, post_id, refresh_callback):
        if messagebox.askyesno("Confirm Delete", "Delete this post? This cannot be undone!"):
            delete_post(post_id)
            messagebox.showinfo("Success", "Post deleted successfully!")
            refresh_callback()
    
    def show_search_posts(self):
        self.clear_content()
        
        header = ctk.CTkFrame(self.main_content, height=80, fg_color="#9B59B6", corner_radius=0)
        header.pack(fill="x")
        ctk.CTkLabel(header, text="Search Posts", font=ctk.CTkFont(size=24, weight="bold"),
                    text_color="white").pack(pady=25)
        
        card = ctk.CTkFrame(self.main_content, fg_color="white", corner_radius=20, border_width=1, border_color="#E0E0E0")
        card.pack(pady=20, padx=30, fill="x")
        
        search_frame = ctk.CTkFrame(card, fg_color="transparent")
        search_frame.pack(pady=15, padx=20, fill="x")
        
        ctk.CTkLabel(search_frame, text="", font=ctk.CTkFont(size=20)).pack(side="left", padx=5)
        search_entry = ctk.CTkEntry(search_frame, width=500, height=40, placeholder_text="Search by title, content, category or tags...",
                                   fg_color="#F8F9FA", border_color="#E0E0E0")
        search_entry.pack(side="left", padx=10)
        
        results_scroll = ctk.CTkScrollableFrame(self.main_content, fg_color="white", corner_radius=15, border_width=1, border_color="#E0E0E0")
        results_scroll.pack(expand=True, fill="both", padx=30, pady=(0, 20))
        
        def do_search():
            for widget in results_scroll.winfo_children():
                widget.destroy()
            
            keyword = search_entry.get().strip()
            if not keyword:
                messagebox.showwarning("Warning", "Please enter search keyword!")
                return
            
            posts = search_posts(keyword)
            
            if not posts:
                ctk.CTkLabel(results_scroll, text="No posts found matching your search!",
                            font=ctk.CTkFont(size=14), text_color="#7F8C8D").pack(pady=50)
                return
            
            for post in posts:
                result_card = ctk.CTkFrame(results_scroll, fg_color="#F8F9FA", corner_radius=10, border_width=1, border_color="#E0E0E0")
                result_card.pack(fill="x", pady=5)
                ctk.CTkLabel(result_card, text=post['title'], font=ctk.CTkFont(size=14, weight="bold"),
                            text_color="#2C3E50").pack(anchor="w", padx=15, pady=(10, 5))
                ctk.CTkLabel(result_card, text=f" {post['category']} |  {post['author_name']} | ❤️ {post['likes']}",
                            font=ctk.CTkFont(size=11), text_color="#7F8C8D").pack(anchor="w", padx=15)
                ctk.CTkButton(result_card, text="View Post", width=100, height=30,
                             fg_color="#4A90E2", hover_color="#357ABD",
                             command=lambda p=post: self.view_post_detail(p['post_id'])
                             ).pack(anchor="e", padx=15, pady=(0, 10))
        
        ctk.CTkButton(search_frame, text="Search", width=100, command=do_search,
                     fg_color="#9B59B6", hover_color="#8E44AD").pack(side="left", padx=5)
    
    def show_my_comments(self):
        if self.current_user.get('role') == 'guest':
            messagebox.showerror("Error", "Please login to view your comments!")
            return
        
        self.clear_content()
        
        header = ctk.CTkFrame(self.main_content, height=80, fg_color="#27AE60", corner_radius=0)
        header.pack(fill="x")
        ctk.CTkLabel(header, text="My Comments", font=ctk.CTkFont(size=24, weight="bold"),
                    text_color="white").pack(pady=25)
        
        card = ctk.CTkFrame(self.main_content, fg_color="white", corner_radius=20, border_width=1, border_color="#E0E0E0")
        card.pack(expand=True, fill="both", padx=40, pady=40)
        
        all_comments = get_all_comments(100)
        my_comments = [c for c in all_comments if c['commenter_name'] == self.current_user['username']]
        
        if not my_comments:
            ctk.CTkLabel(card, text="You haven't posted any comments yet!",
                        font=ctk.CTkFont(size=14), text_color="#7F8C8D").pack(pady=50)
            return
        
        comments_scroll = ctk.CTkScrollableFrame(card, fg_color="transparent", height=500)
        comments_scroll.pack(expand=True, fill="both", padx=10, pady=10)
        
        for comment in my_comments:
            comment_card = ctk.CTkFrame(comments_scroll, fg_color="#F8F9FA", corner_radius=10, border_width=1, border_color="#E0E0E0")
            comment_card.pack(fill="x", pady=5)
            ctk.CTkLabel(comment_card, text=f" On Post ID: {comment['post_id']} • {comment['created_at'][:16]}",
                        font=ctk.CTkFont(size=11, weight="bold"), text_color="#4A90E2").pack(anchor="w", padx=15, pady=(10, 5))
            ctk.CTkLabel(comment_card, text=comment['content'], font=ctk.CTkFont(size=12),
                        text_color="#555", wraplength=850).pack(anchor="w", padx=15, pady=(0, 10))
            ctk.CTkButton(comment_card, text="Delete", width=60, height=25,
                         fg_color="#E74C3C", hover_color="#C0392B", font=ctk.CTkFont(size=11),
                         command=lambda cid=comment['id']: [delete_comment(cid), self.show_my_comments()]
                         ).pack(anchor="e", padx=15, pady=(0, 10))
    
    # ==================== ADMIN FUNCTIONS ====================
    def show_manage_users(self):
        if self.current_user.get('role') != 'admin':
            messagebox.showerror("Error", "Access denied! Admin only.")
            return
        
        self.clear_content()
        
        header = ctk.CTkFrame(self.main_content, height=80, fg_color="#E74C3C", corner_radius=0)
        header.pack(fill="x")
        ctk.CTkLabel(header, text="Manage Users", font=ctk.CTkFont(size=24, weight="bold"),
                    text_color="white").pack(pady=25)
        
        card = ctk.CTkFrame(self.main_content, fg_color="white", corner_radius=20, border_width=1, border_color="#E0E0E0")
        card.pack(expand=True, fill="both", padx=40, pady=30)
        
        users = get_all_users()
        
        if not users:
            ctk.CTkLabel(card, text="No users found!", font=ctk.CTkFont(size=14)).pack(pady=50)
            return
        
        header_frame = ctk.CTkFrame(card, fg_color="#4A90E2", corner_radius=10)
        header_frame.pack(fill="x", padx=20, pady=(20, 5))
        
        headers = ["ID", "Username", "Email", "Full Name", "Role", "Joined"]
        for i, h in enumerate(headers):
            ctk.CTkLabel(header_frame, text=h, font=ctk.CTkFont(size=12, weight="bold"),
                        text_color="white", width=120).grid(row=0, column=i, padx=5, pady=8)
        
        users_scroll = ctk.CTkScrollableFrame(card, fg_color="transparent", height=500)
        users_scroll.pack(expand=True, fill="both", padx=10, pady=10)
        
        for user in users:
            row_frame = ctk.CTkFrame(users_scroll, fg_color="#F8F9FA", corner_radius=10)
            row_frame.pack(fill="x", pady=2)
            ctk.CTkLabel(row_frame, text=user['id'], width=120).grid(row=0, column=0, padx=5, pady=8)
            ctk.CTkLabel(row_frame, text=user['username'], width=120).grid(row=0, column=1, padx=5, pady=8)
            ctk.CTkLabel(row_frame, text=user['email'][:20], width=120).grid(row=0, column=2, padx=5, pady=8)
            ctk.CTkLabel(row_frame, text=user['full_name'] or "-", width=120).grid(row=0, column=3, padx=5, pady=8)
            ctk.CTkLabel(row_frame, text=user['role'], width=120).grid(row=0, column=4, padx=5, pady=8)
            ctk.CTkLabel(row_frame, text=user['created_at'][:10], width=120).grid(row=0, column=5, padx=5, pady=8)
    
    def show_manage_posts(self):
        if self.current_user.get('role') != 'admin':
            messagebox.showerror("Error", "Access denied! Admin only.")
            return
        
        self.clear_content()
        
        header = ctk.CTkFrame(self.main_content, height=80, fg_color="#E74C3C", corner_radius=0)
        header.pack(fill="x")
        ctk.CTkLabel(header, text="Manage All Posts", font=ctk.CTkFont(size=24, weight="bold"),
                    text_color="white").pack(pady=25)
        
        posts = get_all_posts(limit=100)
        
        card = ctk.CTkFrame(self.main_content, fg_color="white", corner_radius=20, border_width=1, border_color="#E0E0E0")
        card.pack(expand=True, fill="both", padx=40, pady=30)
        
        posts_scroll = ctk.CTkScrollableFrame(card, fg_color="transparent")
        posts_scroll.pack(expand=True, fill="both", padx=10, pady=10)
        
        for post in posts:
            post_card = ctk.CTkFrame(posts_scroll, fg_color="#F8F9FA", corner_radius=10, border_width=1, border_color="#E0E0E0")
            post_card.pack(fill="x", pady=5)
            ctk.CTkLabel(post_card, text=f"{post['post_id']} - {post['title']}", font=ctk.CTkFont(size=13, weight="bold"),
                        text_color="#2C3E50").pack(anchor="w", padx=15, pady=(10, 5))
            ctk.CTkLabel(post_card, text=f"by {post['author_name']} | {post['category']} | ❤️ {post['likes']}",
                        font=ctk.CTkFont(size=11), text_color="#7F8C8D").pack(anchor="w", padx=15)
            btn_frame = ctk.CTkFrame(post_card, fg_color="transparent")
            btn_frame.pack(anchor="e", padx=15, pady=(0, 10))
            ctk.CTkButton(btn_frame, text="View", width=70, height=28,
                         fg_color="#4A90E2", command=lambda p=post: self.view_post_detail(p['post_id'])).pack(side="left", padx=2)
            ctk.CTkButton(btn_frame, text="Delete", width=70, height=28,
                         fg_color="#E74C3C", 
                         command=lambda p=post: self.delete_post_confirm(p['post_id'], lambda: self.show_manage_posts())).pack(side="left", padx=2)
    
    def show_manage_comments(self):
        if self.current_user.get('role') != 'admin':
            messagebox.showerror("Error", "Access denied! Admin only.")
            return
        
        self.clear_content()
        
        header = ctk.CTkFrame(self.main_content, height=80, fg_color="#E74C3C", corner_radius=0)
        header.pack(fill="x")
        ctk.CTkLabel(header, text="Manage Comments", font=ctk.CTkFont(size=24, weight="bold"),
                    text_color="white").pack(pady=25)
        
        comments = get_all_comments(200)
        
        card = ctk.CTkFrame(self.main_content, fg_color="white", corner_radius=20, border_width=1, border_color="#E0E0E0")
        card.pack(expand=True, fill="both", padx=40, pady=30)
        
        comments_scroll = ctk.CTkScrollableFrame(card, fg_color="transparent")
        comments_scroll.pack(expand=True, fill="both", padx=10, pady=10)
        
        for comment in comments:
            comment_card = ctk.CTkFrame(comments_scroll, fg_color="#F8F9FA", corner_radius=10, border_width=1, border_color="#E0E0E0")
            comment_card.pack(fill="x", pady=5)
            ctk.CTkLabel(comment_card, text=f"On Post: {comment['post_id']} | By: {comment['commenter_name']} | {comment['created_at'][:16]}",
                        font=ctk.CTkFont(size=11, weight="bold"), text_color="#4A90E2").pack(anchor="w", padx=15, pady=(10, 5))
            ctk.CTkLabel(comment_card, text=comment['content'], font=ctk.CTkFont(size=12),
                        text_color="#555", wraplength=850).pack(anchor="w", padx=15, pady=(0, 5))
            ctk.CTkButton(comment_card, text="Delete", width=70, height=28,
                         fg_color="#E74C3C", 
                         command=lambda cid=comment['id']: [delete_comment(cid), self.show_manage_comments()]
                         ).pack(anchor="e", padx=15, pady=(0, 10))
    
    def show_blog_stats(self):
        if self.current_user.get('role') != 'admin':
            messagebox.showerror("Error", "Access denied! Admin only.")
            return
        
        self.clear_content()
        
        header = ctk.CTkFrame(self.main_content, height=80, fg_color="#9B59B6", corner_radius=0)
        header.pack(fill="x")
        ctk.CTkLabel(header, text="Blog Statistics", font=ctk.CTkFont(size=24, weight="bold"),
                    text_color="white").pack(pady=25)
        
        stats = get_blog_stats()
        
        card = ctk.CTkFrame(self.main_content, fg_color="white", corner_radius=20, border_width=1, border_color="#E0E0E0")
        card.pack(expand=True, fill="both", padx=40, pady=40)
        
        stats_cards = [
            ("Total Posts", str(stats['total_posts']), "#4A90E2"),
            ("Total Users", str(stats['total_users']), "#27AE60"),
            ("Total Comments", str(stats['total_comments']), "#F39C12"),
            ("Total Likes", str(stats['total_likes']), "#E74C3C"),
        ]
        
        for i, (title, value, color) in enumerate(stats_cards):
            s_card = ctk.CTkFrame(card, fg_color="#F8F9FA", corner_radius=15, border_width=1, border_color="#E0E0E0")
            s_card.grid(row=0, column=i, padx=20, pady=30, sticky="nsew")
            card.grid_columnconfigure(i, weight=1)
            ctk.CTkLabel(s_card, text=value, font=ctk.CTkFont(size=36, weight="bold"),
                        text_color=color).pack(pady=(30, 10))
            ctk.CTkLabel(s_card, text=title, font=ctk.CTkFont(size=14, weight="bold"),
                        text_color="#7F8C8D").pack(pady=(0, 30))
    
    def show_my_profile(self):
        if self.current_user.get('role') == 'guest':
            messagebox.showerror("Error", "Guest cannot view profile! Please login.")
            return
        
        self.clear_content()
        
        user = get_user_by_username(self.current_user['username'])
        
        header = ctk.CTkFrame(self.main_content, height=80, fg_color="#4A90E2", corner_radius=0)
        header.pack(fill="x")
        ctk.CTkLabel(header, text="My Profile", font=ctk.CTkFont(size=24, weight="bold"),
                    text_color="white").pack(pady=25)
        
        profile_scroll = ctk.CTkScrollableFrame(self.main_content, fg_color="transparent")
        profile_scroll.pack(expand=True, fill="both", padx=40, pady=20)
        
        card = ctk.CTkFrame(profile_scroll, fg_color="white", corner_radius=20, border_width=1, border_color="#E0E0E0")
        card.pack(fill="both", expand=True, padx=10, pady=10)
        
        ctk.CTkLabel(card, text="👤", font=ctk.CTkFont(size=60)).pack(pady=(20, 10))
        
        fields = [
            ("Username", user['username']),
            ("Email", user['email']),
            ("Full Name", user['full_name'] or "Not set"),
            ("Bio", user['bio'] or "No bio yet"),
            ("Role", user['role']),
            ("Member Since", user['created_at'][:10]),
        ]
        
        for label, value in fields:
            row_frame = ctk.CTkFrame(card, fg_color="transparent")
            row_frame.pack(fill="x", padx=40, pady=8)
            ctk.CTkLabel(row_frame, text=f"{label}:", font=ctk.CTkFont(size=13, weight="bold"),
                        text_color="#2C3E50", width=120).pack(side="left")
            ctk.CTkLabel(row_frame, text=value, font=ctk.CTkFont(size=13),
                        text_color="#555").pack(side="left", padx=20)
        
        ctk.CTkLabel(card, text=" My Posts", font=ctk.CTkFont(size=16, weight="bold"),
                    text_color="#2C3E50").pack(anchor="w", padx=40, pady=(20, 10))
        
        user_posts = get_posts_by_author(user['id'])
        
        if user_posts:
            for post in user_posts[:5]:
                post_frame = ctk.CTkFrame(card, fg_color="#F8F9FA", corner_radius=10)
                post_frame.pack(fill="x", padx=40, pady=3)
                ctk.CTkLabel(post_frame, text=f" {post['title']}", font=ctk.CTkFont(size=12),
                            text_color="#2C3E50").pack(side="left", padx=15, pady=8)
                ctk.CTkLabel(post_frame, text=f"{post['likes']} likes", font=ctk.CTkFont(size=11),
                            text_color="#7F8C8D").pack(side="right", padx=15)
                btn_frame = ctk.CTkFrame(post_frame, fg_color="transparent")
                btn_frame.pack(side="right", padx=10)
                ctk.CTkButton(btn_frame, text="Edit", width=50, height=25,
                             fg_color="#F39C12", font=ctk.CTkFont(size=10),
                             command=lambda p=post: self.show_edit_post(p['post_id'])).pack(side="left", padx=2)
                ctk.CTkButton(btn_frame, text="Delete", width=50, height=25,
                             fg_color="#E74C3C", font=ctk.CTkFont(size=10),
                             command=lambda p=post: self.delete_post_confirm(p['post_id'], lambda: self.show_my_profile())).pack(side="left", padx=2)
        else:
            ctk.CTkLabel(card, text="No posts yet. Create your first post!",
                        font=ctk.CTkFont(size=12), text_color="#7F8C8D").pack(anchor="w", padx=40, pady=10)
    
    def clear_content(self):
        for widget in self.main_content.winfo_children():
            widget.destroy()
    
    def logout(self):
        self.current_user = None
        self.user_likes = {}
        self.show_login_screen()

# ==================== RUN ====================
if __name__ == "__main__":
    app = BlogBackendSystem()