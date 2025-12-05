import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import sqlite3
from datetime import datetime, timedelta
import os
import subprocess
import threading
import json

class LoginScreen:
    def __init__(self, root):
        self.root = root
        self.root.title("🐔 نظام إدارة مزرعة دواجن - تسجيل الدخول")
        self.root.geometry("800x600")
        self.root.configure(bg='#f0f0f0')
        
        # Center the window
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (800 // 2)
        y = (self.root.winfo_screenheight() // 2) - (600 // 2)
        self.root.geometry(f'800x600+{x}+{y}')
        
        self.terms_accepted = False
        self.show_terms_of_use()
    
    def show_terms_of_use(self):
        """Display terms of use that must be accepted before login"""
        terms_window = tk.Toplevel(self.root)
        terms_window.title("شروط الاستخدام والخصوصية")
        terms_window.geometry("700x500")
        terms_window.configure(bg='#f0f0f0')
        terms_window.transient(self.root)
        terms_window.grab_set()
        
        # Center the window
        terms_window.update_idletasks()
        x = (terms_window.winfo_screenwidth() // 2) - (700 // 2)
        y = (terms_window.winfo_screenheight() // 2) - (500 // 2)
        terms_window.geometry(f'700x500+{x}+{y}')
        
        # Main frame
        main_frame = tk.Frame(terms_window, bg='#f0f0f0', padx=20, pady=20)
        main_frame.pack(fill='both', expand=True)
        
        # Title
        title_label = tk.Label(main_frame, text="شروط الاستخدام والخصوصية", 
                              font=('Arial', 18, 'bold'), bg='#f0f0f0', fg='#2E7D32')
        title_label.pack(pady=(0, 20))
        
        # Terms text frame
        terms_frame = tk.Frame(main_frame, bg='white', relief=tk.SUNKEN, bd=1)
        terms_frame.pack(fill='both', expand=True, pady=(0, 20))
        
        # Scrollable text widget for terms
        terms_text = scrolledtext.ScrolledText(terms_frame, wrap=tk.WORD, 
                                             font=('Arial', 10), height=15)
        terms_text.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Insert terms of use
        terms_content = """
        🐔 شروط الاستخدام لنظام إدارة مزارع الدواجن

        1. قبول الشروط:
        باستخدامك لهذا البرنامج، فإنك توافق على الالتزام بهذه الشروط والأحكام.

        2. الغرض من البرنامج:
        - هذا البرنامج مخصص لإدارة مزارع الدواجن وتسجيل البيانات اليومية.
        - البرنامج لا يقدم نصائح طبية بيطرية.
        - جميع القرارات المتعلقة بصحة القطيع يجب أن تتخذ بواسطة طبيب بيطري مؤهل.

        3. سياسة الخصوصية:
        - جميع البيانات المدخلة تخزن محلياً على جهازك فقط.
        - لا يتم إرسال أي بيانات إلى خوادم خارجية.
        - أنت المسؤول الوحيد عن نسخ احتياطي للبيانات.
        - البيانات المحذوفة لا يمكن استرجاعها.

        4. مسؤولية المستخدم:
        - أنت المسؤول عن صحة ودقة البيانات المدخلة.
        - الحفاظ على سرية اسم المستخدم وكلمة المرور.
        - الإبلاغ عن أي محاولة اختراق للحساب.

        5. القيود:
        - يمنع استخدام البرنامج لأغراض غير قانونية.
        - يمنع نسخ أو تعديل أو توزيع البرنامج بدون إذن.
        - البيانات التاريخية قد لا تكون دقيقة 100% وتحتاج إلى مراجعة.

        6. إخلاء المسؤولية:
        - المطور لا يتحمل مسؤولية أي خسائر ناتجة عن استخدام البرنامج.
        - البرنامج يوفر "كما هو" بدون أي ضمانات.
        - المستخدم يتحمل كامل المسؤولية عن القرارات المبنية على تقارير البرنامج.

        7. التحديثات:
        - قد يتم إصدار تحديثات تحتوي على تحسينات أو إصلاحات.
        - شروط الاستخدام قد تتغير مع التحديثات.

        8. إنهاء الاستخدام:
        - يحق لك التوقف عن استخدام البرنامج في أي وقت.
        - يحق للمطور تعليق الوصول في حالة انتهاك الشروط.

        بالضغط على "أوافق"، فإنك تقر بأنك قرأت وفهمت هذه الشروط وتوافق على الالتزام بها.
        """
        
        terms_text.insert(1.0, terms_content)
        terms_text.configure(state='disabled')  # Make it read-only
        
        # Acceptance frame
        accept_frame = tk.Frame(main_frame, bg='#f0f0f0')
        accept_frame.pack(fill='x', pady=(0, 10))
        
        self.accept_var = tk.BooleanVar(value=False)
        accept_check = tk.Checkbutton(accept_frame, text="أقر بأني قرأت وفهمت وأوافق على شروط الاستخدام", 
                                     variable=self.accept_var, font=('Arial', 10, 'bold'),
                                     bg='#f0f0f0', fg='#C62828')
        accept_check.pack()
        
        # Buttons frame
        button_frame = tk.Frame(main_frame, bg='#f0f0f0')
        button_frame.pack(fill='x')
        
        def proceed_to_login():
            if self.accept_var.get():
                self.terms_accepted = True
                terms_window.destroy()
                self.show_login_screen()
            else:
                messagebox.showwarning("تحذير", "يجب الموافقة على شروط الاستخدام للمتابعة")
        
        def exit_program():
            self.root.quit()
        
        tk.Button(button_frame, text="أوافق ومتابعة", command=proceed_to_login,
                 bg='#4CAF50', fg='white', font=('Arial', 12, 'bold'),
                 width=15).pack(side=tk.RIGHT, padx=(10, 0))
        tk.Button(button_frame, text="رفض والخروج", command=exit_program,
                 bg='#f44336', fg='white', font=('Arial', 12),
                 width=15).pack(side=tk.RIGHT)
    
    def show_login_screen(self):
        """Display login screen after accepting terms"""
        # Clear any existing widgets
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Configure root window
        self.root.title("🐔 نظام إدارة مزرعة دواجن - تسجيل الدخول")
        
        # Main container
        main_container = tk.Frame(self.root, bg='#2E7D32')
        main_container.pack(fill='both', expand=True)
        
        # Login frame
        login_frame = tk.Frame(main_container, bg='white', padx=40, pady=40)
        login_frame.place(relx=0.5, rely=0.5, anchor='center')
        
        # Title
        title_label = tk.Label(login_frame, text="🐔 نظام إدارة مزرعة دواجن", 
                              font=('Arial', 24, 'bold'), bg='white', fg='#2E7D32')
        title_label.pack(pady=(0, 30))
        
        # Subtitle
        subtitle_label = tk.Label(login_frame, text="تسجيل الدخول إلى النظام", 
                                 font=('Arial', 14), bg='white', fg='#666')
        subtitle_label.pack(pady=(0, 30))
        
        # Username field
        username_frame = tk.Frame(login_frame, bg='white')
        username_frame.pack(fill='x', pady=(0, 15))
        
        tk.Label(username_frame, text="اسم المستخدم:", font=('Arial', 12, 'bold'), 
                bg='white', fg='#333').pack(anchor='w')
        
        self.username_entry = tk.Entry(username_frame, font=('Arial', 12), width=25)
        self.username_entry.pack(fill='x', pady=(5, 0))
        self.username_entry.insert(0, "admin")  # Default username
        
        # Password field
        password_frame = tk.Frame(login_frame, bg='white')
        password_frame.pack(fill='x', pady=(0, 25))
        
        tk.Label(password_frame, text="كلمة السر:", font=('Arial', 12, 'bold'), 
                bg='white', fg='#333').pack(anchor='w')
        
        self.password_entry = tk.Entry(password_frame, font=('Arial', 12), 
                                     width=25, show="•")
        self.password_entry.pack(fill='x', pady=(5, 0))
        self.password_entry.insert(0, "123")  # Default password
        
        # Login button
        login_button = tk.Button(login_frame, text="تسجيل الدخول", 
                                font=('Arial', 14, 'bold'),
                                bg='#4CAF50', fg='white',
                                width=20, height=2,
                                command=self.attempt_login)
        login_button.pack(pady=(0, 10))
        
        # Default credentials hint (optional - can be removed for security)
        hint_label = tk.Label(login_frame, 
                             text="",
                             font=('Arial', 9), bg='white', fg='#666')
        hint_label.pack()
        
        # Bind Enter key to login
        self.root.bind('<Return>', lambda event: self.attempt_login())
        
        # Focus on password field
        self.password_entry.focus()
    
    def attempt_login(self):
        """Attempt to login with provided credentials"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        
        # Default credentials
        DEFAULT_USERNAME = "admin"
        DEFAULT_PASSWORD = "123"
        
        if username == DEFAULT_USERNAME and password == DEFAULT_PASSWORD:
            messagebox.showinfo("نجاح", "تم تسجيل الدخول بنجاح!")
            self.root.destroy()  # Close login window
            self.start_main_application()
        else:
            messagebox.showerror("خطأ", "اسم المستخدم أو كلمة المرور غير صحيحة!")
            self.password_entry.delete(0, tk.END)
            self.password_entry.focus()
    
    def start_main_application(self):
        """Start the main application after successful login"""
        # Create new root window for main application
        main_root = tk.Tk()
        app = ChickenFarmManager(main_root)
        main_root.mainloop()

# class FarmAIAgent:
#     def __init__(self):
#         """Initialize AI agent for farm management"""
#         self.model = "gpt-oss:120b-cloud"  # Ultra-lightweight model
#         self.is_ollama_available = self.check_ollama()
#         self.encoding_fixed = False  # تتبع إذا تم إصلاح الترميز

#     def check_ollama(self):
#         """Check if Ollama is installed and model is available"""
#         try:
#             result = subprocess.run(
#                 ["ollama", "list"],
#                 capture_output=True,
#                 text=True,
#                 timeout=10
#             )
#             return self.model in result.stdout
#         except:
#             return False
    
#     def get_farm_summary(self, *args):
#         """قراءة كامل قاعدة البيانات وإرجاعها بصيغة JSON"""
#         try:
#             # Create a new database connection for this function
#             # This allows the function to work independently without external cursor
#             db_path = 'data/farm.db'
            
#             # Check if database exists
#             if not os.path.exists(db_path):
#                 error_summary = {
#                     "خطأ": "قاعدة البيانات غير موجودة",
#                     "تفاصيل_الخطأ": f"ملف قاعدة البيانات غير موجود في: {db_path}",
#                     "التاريخ": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#                 }
#                 return json.dumps(error_summary, ensure_ascii=False, indent=2)
            
#             # Create connection and cursor
#             conn = sqlite3.connect(db_path)
#             cursor = conn.cursor()
            
#             summary = {
#                 "المزرعة": {},
#                 "القطعان": [],
#                 "التسجيلات_اليومية": [],
#                 "التكاليف": [],
#                 "الملخص": {},
#                 "المعلومات": {
#                     "تاريخ_التحديث": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
#                     "إصدار_البيانات": "1.0"
#                 }
#             }
            
#             # ===== 1. قراءة جميع القطعان =====
#             cursor.execute('''
#                 SELECT id, name, breed, start_date, initial_count, current_count, 
#                        status, price_per_bird, created_at 
#                 FROM flocks 
#                 ORDER BY start_date DESC
#             ''')
#             flocks = cursor.fetchall()
            
#             total_initial_birds = 0
#             total_current_birds = 0
#             total_flock_value = 0
            
#             for flock in flocks:
#                 id, name, breed, start_date, initial_count, current_count, status, price_per_bird, created_at = flock
                
#                 # حساب الإحصائيات
#                 total_initial_birds += initial_count
#                 total_current_birds += current_count
#                 flock_value = current_count * (price_per_bird or 0)
#                 total_flock_value += flock_value
                
#                 # حساب العمر
#                 try:
#                     start_date_obj = datetime.strptime(start_date, '%Y-%m-%d')
#                     age_days = (datetime.now() - start_date_obj).days
#                 except:
#                     age_days = 0
                
#                 # حساب معدل النفوق
#                 mortality_rate = 0
#                 if initial_count > 0:
#                     mortality_rate = ((initial_count - current_count) / initial_count) * 100
                
#                 summary["القطعان"].append({
#                     "رقم_المعرف": id,
#                     "اسم_القطيع": name,
#                     "السلالة": breed or "غير محددة",
#                     "تاريخ_البداية": start_date,
#                     "العمر_بالأيام": age_days,
#                     "العدد_الابتدائي": initial_count,
#                     "العدد_الحالي": current_count,
#                     "سعر_الطائر": f"${price_per_bird or 0:.2f}",
#                     "قيمة_القطيع": f"${flock_value:.2f}",
#                     "الفقدان": initial_count - current_count,
#                     "معدل_النفوق": f"{mortality_rate:.2f}%",
#                     "الحالة": status,
#                     "تاريخ_الإضافة": created_at
#                 })
            
#             # ===== 2. قراءة جميع التسجيلات اليومية =====
#             cursor.execute('''
#                 SELECT dr.id, f.name as flock_name, dr.flock_id, dr.record_date, 
#                     dr.mortality, dr.feed_consumption, dr.water_consumption, 
#                     dr.average_weight, dr.temperature, dr.notes
#                 FROM daily_records dr
#                 JOIN flocks f ON dr.flock_id = f.id
#                 ORDER BY dr.record_date DESC, dr.id DESC
#             ''')
#             daily_records = cursor.fetchall()
            
#             total_mortality = 0
#             total_feed_consumption = 0
#             total_water_consumption = 0
#             records_count = len(daily_records)
            
#             for record in daily_records:
#                 id, flock_name, flock_id, date, mortality, feed, water, weight, temperature, notes = record
                
#                 # جمع الإحصائيات
#                 total_mortality += mortality or 0
#                 total_feed_consumption += feed or 0
#                 total_water_consumption += water or 0
                
#                 summary["التسجيلات_اليومية"].append({
#                     "رقم_المعرف": id,
#                     "رقم_القطيع": flock_id,
#                     "اسم_القطيع": flock_name,
#                     "تاريخ_التسجيل": date,
#                     "عدد_النفوق": mortality or 0,
#                     "استهلاك_العلف_كجم": feed or 0,
#                     "استهلاك_الماء_لتر": water or 0,
#                     "متوسط_الوزن_كجم": weight or 0,
#                     "درجة_الحرارة": f"{temperature or 0}°C",
#                     "ملاحظات": notes or ""
#                 })
            
#             # ===== 3. قراءة جميع التكاليف =====
#             cursor.execute('''
#                 SELECT e.id, f.name as flock_name, e.flock_id, e.expense_date, 
#                     e.category, e.amount, e.description
#                 FROM expenses e
#                 JOIN flocks f ON e.flock_id = f.id
#                 ORDER BY e.expense_date DESC, e.id DESC
#             ''')
#             expenses = cursor.fetchall()
            
#             total_expenses = 0
#             expenses_by_category = {}
            
#             for expense in expenses:
#                 id, flock_name, flock_id, date, category, amount, description = expense
                
#                 # جمع الإحصائيات
#                 total_expenses += amount
                
#                 # تصنيف التكاليف
#                 if category in expenses_by_category:
#                     expenses_by_category[category] += amount
#                 else:
#                     expenses_by_category[category] = amount
                
#                 summary["التكاليف"].append({
#                     "رقم_المعرف": id,
#                     "رقم_القطيع": flock_id,
#                     "اسم_القطيع": flock_name,
#                     "تاريخ_المصروف": date,
#                     "فئة_المصروف": category,
#                     "المبلغ": amount,
#                     "الوصف": description or ""
#                 })
            
#             # ===== 4. معلومات المزرعة العامة =====
#             summary["المزرعة"] = {
#                 "إجمالي_القطعان": len(flocks),
#                 "القطعان_النشطة": len([f for f in summary["القطعان"] if f["الحالة"] == "active"]),
#                 "القطعان_المغلقة": len([f for f in summary["القطعان"] if f["الحالة"] != "active"]),
#                 "إجمالي_الطيور_الأولى": total_initial_birds,
#                 "إجمالي_الطيور_الحالية": total_current_birds,
#                 "إجمالي_الفقدان": total_initial_birds - total_current_birds,
#                 "إجمالي_قيمة_القطعان": f"${total_flock_value:.2f}",
#                 "معدل_النفوق_الإجمالي": f"{((total_initial_birds - total_current_birds) / total_initial_birds * 100) if total_initial_birds > 0 else 0:.2f}%"
#             }
            
#             # ===== 5. ملخص الإحصائيات =====
#             avg_mortality_per_record = total_mortality / records_count if records_count > 0 else 0
#             avg_feed_per_record = total_feed_consumption / records_count if records_count > 0 else 0
#             avg_water_per_record = total_water_consumption / records_count if records_count > 0 else 0
            
#             summary["الملخص"] = {
#                 "التسجيلات_اليومية": {
#                     "إجمالي_التسجيلات": records_count,
#                     "إجمالي_النفوق": total_mortality,
#                     "متوسط_النفوق_يومياً": f"{avg_mortality_per_record:.1f}",
#                     "إجمالي_العلف_كجم": f"{total_feed_consumption:.1f}",
#                     "متوسط_العلف_يومياً_كجم": f"{avg_feed_per_record:.1f}",
#                     "إجمالي_الماء_لتر": f"{total_water_consumption:.1f}",
#                     "متوسط_الماء_يومياً_لتر": f"{avg_water_per_record:.1f}"
#                 },
#                 "التكاليف": {
#                     "إجمالي_التكاليف": f"${total_expenses:.2f}",
#                     "عدد_الفواتير": len(expenses),
#                     "متوسط_المصروف_فواتير": f"${total_expenses / len(expenses) if len(expenses) > 0 else 0:.2f}",
#                     "التكاليف_حسب_الفئة": {cat: f"${amount:.2f}" for cat, amount in expenses_by_category.items()}
#                 },
#                 "التواريخ": {
#                     "أول_تسجيل": summary["التسجيلات_اليومية"][-1]["تاريخ_التسجيل"] if summary["التسجيلات_اليومية"] else "لا يوجد",
#                     "آخر_تسجيل": summary["التسجيلات_اليومية"][0]["تاريخ_التسجيل"] if summary["التسجيلات_اليومية"] else "لا يوجد",
#                     "أقدم_قطيع": summary["القطعان"][-1]["تاريخ_البداية"] if summary["القطعان"] else "لا يوجد",
#                     "أحدث_قطيع": summary["القطعان"][0]["تاريخ_البداية"] if summary["القطعان"] else "لا يوجد"
#                 },
#                 "الأسعار": {
#                     "إجمالي_قيمة_القطعان": f"${total_flock_value:.2f}",
#                     "متوسط_سعر_الطائر": f"${total_flock_value / total_current_birds if total_current_birds > 0 else 0:.2f}"
#                 }
#             }
            
#             # ===== 6. إحصائيات إضافية =====
#             if summary["القطعان"]:
#                 # أفضل وأسوأ أداء
#                 flocks_with_mortality = [
#                     (f["اسم_القطيع"], float(f["معدل_النفوق"].replace('%', ''))) 
#                     for f in summary["القطعان"] 
#                     if f["العدد_الابتدائي"] > 0
#                 ]
                
#                 if flocks_with_mortality:
#                     best_flock = min(flocks_with_mortality, key=lambda x: x[1])
#                     worst_flock = max(flocks_with_mortality, key=lambda x: x[1])
                    
#                     summary["الملخص"]["أفضل_أداء"] = {
#                         "اسم_القطيع": best_flock[0],
#                         "معدل_النفوق": f"{best_flock[1]}%"
#                     }
                    
#                     summary["الملخص"]["أسوأ_أداء"] = {
#                         "اسم_القطيع": worst_flock[0],
#                         "معدل_النفوق": f"{worst_flock[1]}%"
#                     }
            
#             # ===== 7. الإحصائيات الحالية =====
#             today = datetime.now().strftime('%Y-%m-%d')
#             cursor.execute('''
#                 SELECT SUM(mortality), SUM(feed_consumption), SUM(water_consumption), AVG(temperature)
#                 FROM daily_records 
#                 WHERE record_date = ?
#             ''', (today,))
            
#             today_stats = cursor.fetchone()
#             summary["اليوم"] = {
#                 "التاريخ": today,
#                 "النفوق": today_stats[0] or 0,
#                 "العلف_كجم": today_stats[1] or 0,
#                 "الماء_لتر": today_stats[2] or 0,
#                 "متوسط_الحرارة": f"{today_stats[3] or 0:.1f}°C"
#             }
            
#             # حساب الحجم التقريبي
#             json_data = json.dumps(summary, ensure_ascii=False, indent=2)
#             data_size = len(json_data)
            
#             summary["المعلومات"]["حجم_البيانات"] = f"{data_size} حرف"
#             summary["المعلومات"]["عدد_السجلات"] = {
#                 "القطعان": len(summary["القطعان"]),
#                 "التسجيلات_اليومية": len(summary["التسجيلات_اليومية"]),
#                 "التكاليف": len(summary["التكاليف"])
#             }
            
#             # Close the database connection
#             conn.close()
            
#             return json.dumps(summary, ensure_ascii=False, indent=2)
            
#         except Exception as e:
#             error_summary = {
#                 "خطأ": "فشل في قراءة قاعدة البيانات",
#                 "تفاصيل_الخطأ": str(e),
#                 "التاريخ": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#             }
#             return json.dumps(error_summary, ensure_ascii=False, indent=2)

#     # Also need to update the query_ai method to call it without arguments
#     def query_ai(self, question, context=None):
#         """Query AI model with farm context - UPDATED VERSION"""
#         if not self.is_ollama_available:
#             return "⚠️ المساعد الذكي غير متوفر. يرجى تثبيت Ollama ونموذج qwen2.5:0.5b.\n\nلا يزال بإمكانك استخدام النظام لإدارة البيانات."
        
#         # إصلاح الترميز أولاً
#         self.fix_encoding()
        
#         # If context is not provided, get it from get_farm_summary
#         if context is None:
#             context = self.get_farm_summary()  # Now calls without arguments
        
#         # إنشاء prompt معالج للعربية
#         prompt = f"""أنت مساعد ذكي لنظام إدارة مزارع الدواجن.
#     أجب باللغة العربية قدر الإمكان، أو استخدم الإنجليزية المبسطة.

#     بيانات المزرعة:
#     {context[:2000]}  # تقليل حجم السياق

#     سؤال المستخدم: {question}

#     قدم رداً مفيداً يركز على:
#     1. **تحليل البيانات** (من بيانات المزرعة)
#     2. **توصيات عملية** (ممكنة التطبيق)
#     3. **ملاحظات مهمة** (للانتباه لها)

#     إذا كنت تناقش معدلات النفوق أو المشاكل الصحية، دائماً انصح باستشارة طبيب بيطري.
#     اجعل الرد واضحاً ومختصراً. استخدم النقاط للقراءة الأفضل.

#     الرد:"""
        
#         try:
#             # استخدم Popen بدلاً من run للتحكم الأفضل
#             process = subprocess.Popen(
#                 ["ollama", "run", self.model],
#                 stdin=subprocess.PIPE,
#                 stdout=subprocess.PIPE,
#                 stderr=subprocess.PIPE,
#                 text=True,
#                 encoding='utf-8',  # تحديد الترميز
#                 errors='ignore',   # تجاهل الأخطاء
#                 creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0
#             )
            
#             # أرسل المدخلات وانتظر الناتج
#             stdout, stderr = process.communicate(
#                 input=prompt,
#                 timeout=1000  # زيادة المهلة
#             )
            
#             if stdout:
#                 response = stdout.strip()
#                 # تنظيف الناتج
#                 response = self.clean_arabic_text(response)
                
#                 # إزالة كلمة "الرد:" إذا وجدت
#                 if response.startswith("الرد:"):
#                     response = response[5:].strip()
                
#                 return response  # تقليل الطول
            
#             return "⚠️ لم أستلم رداً من النموذج. حاول مرة أخرى."
            
#         except subprocess.TimeoutExpired:
#             return "⏱️ استغرقت الاستجابة وقتاً طويلاً. حاول بسؤال أبسط."
#         except Exception as e:
#             error_msg = str(e)
#             if "'charmap' codec" in error_msg:
#                 return "⚠️ مشكلة في عرض الأحرف العربية. جاري إصلاحها تلقائياً..."
#             return f"⚠️ خطأ: {error_msg[:80]}"

#     # Update get_smart_suggestions to also work independently
#     def get_smart_suggestions(self, cursor=None):
#         """Generate smart suggestions based on farm data - UPDATED VERSION"""
#         suggestions = []
        
#         try:
#             # Create database connection if cursor not provided
#             if cursor is None:
#                 conn = sqlite3.connect('data/farm.db')
#                 cursor = conn.cursor()
#                 created_connection = True
#             else:
#                 created_connection = False
            
#             # Check for high mortality rates
#             cursor.execute('''
#                 SELECT f.name, f.initial_count, f.current_count
#                 FROM flocks f
#                 WHERE f.status = 'active'
#             ''')
#             flocks = cursor.fetchall()
            
#             for flock in flocks:
#                 name, initial, current = flock
#                 if initial > 0:
#                     mortality_rate = ((initial - current) / initial) * 100
#                     if mortality_rate > 10:
#                         suggestions.append(f"⚠️ نسبة النفوق مرتفعة في قطيع '{name}': {mortality_rate:.1f}%. راجع الظروف الصحية.")
#                     elif mortality_rate < 5:
#                         suggestions.append(f"✅ أداء جيد لقطيع '{name}' مع نسبة نفوق {mortality_rate:.1f}%.")
            
#             # Check feed consumption patterns
#             cursor.execute('''
#                 SELECT f.name, AVG(dr.feed_consumption)
#                 FROM daily_records dr
#                 JOIN flocks f ON dr.flock_id = f.id
#                 WHERE dr.record_date >= date('now', '-3 days')
#                 GROUP BY f.name
#             ''')
#             feed_stats = cursor.fetchall()
            
#             for stat in feed_stats:
#                 name, avg_feed = stat
#                 if avg_feed and avg_feed > 0:
#                     if avg_feed < 50:
#                         suggestions.append(f"📊 استهلاك العلف منخفض في قطيع '{name}': {avg_feed:.1f} كجم/يوم. تأكد من كفاية التغذية.")
            
#             # Check temperature patterns
#             cursor.execute('''
#                 SELECT f.name, AVG(dr.temperature)
#                 FROM daily_records dr
#                 JOIN flocks f ON dr.flock_id = f.id
#                 WHERE dr.record_date >= date('now', '-7 days')
#                 GROUP BY f.name
#             ''')
#             temp_stats = cursor.fetchall()
            
#             for stat in temp_stats:
#                 name, avg_temp = stat
#                 if avg_temp:
#                     if avg_temp > 28:
#                         suggestions.append(f"🌡️ درجة الحرارة مرتفعة في قطيع '{name}': {avg_temp:.1f}°C. تأكد من التهوية المناسبة.")
#                     elif avg_temp < 20:
#                         suggestions.append(f"🌡️ درجة الحرارة منخفضة في قطيع '{name}': {avg_temp:.1f}°C. تأكد من التدفئة المناسبة.")
            
#             # Check for missing recent records
#             cursor.execute('''
#                 SELECT f.name, MAX(dr.record_date) as last_record
#                 FROM flocks f
#                 LEFT JOIN daily_records dr ON f.id = dr.flock_id
#                 WHERE f.status = 'active'
#                 GROUP BY f.name
#             ''')
#             last_records = cursor.fetchall()
            
#             today = datetime.now().date()
#             for record in last_records:
#                 name, last_record = record
#                 if last_record:
#                     last_date = datetime.strptime(last_record, '%Y-%m-%d').date()
#                     days_since = (today - last_date).days
#                     if days_since > 1:
#                         suggestions.append(f"📝 لم يتم تسجيل بيانات قطيع '{name}' منذ {days_since} أيام.")
#                 else:
#                     suggestions.append(f"📝 قطيع '{name}' ليس له سجلات يومية بعد.")
            
#             # Close connection if we created it
#             if created_connection:
#                 conn.close()
            
#             return suggestions[:5]  # Return top 5 suggestions
            
#         except Exception as e:
#             return [f"Error generating suggestions: {str(e)}"]
#     def fix_encoding(self):
#         """إصلاح مشاكل ترميز الأحرف العربية"""
#         if not self.encoding_fixed and os.name == 'nt':  # Windows فقط
#             try:
#                 # تحويل الترميز في موجه الأوامر
#                 import ctypes
#                 ctypes.windll.kernel32.SetConsoleCP(65001)  # UTF-8
#                 ctypes.windll.kernel32.SetConsoleOutputCP(65001)  # UTF-8
#                 self.encoding_fixed = True
#             except:
#                 pass
    
#     def clean_arabic_text(self, text):
#         """تنظيف النص العربي من الأحرف غير المدعومة"""
#         if not text:
#             return text
        
#         # قائمة بالأحرف العربية المسموحة (بما في ذلك التشكيل)
#         arabic_chars = set(
#             'ابتثجحخدذرزسشصضطظعغفقكلمنهوي'
#             'ءآأؤإئابةتثجحخدذرزسشصضطظعغفقكلمنهوي'
#             'ًٌٍَُِّْ'  # حركات التشكيل
#         )
        
#         cleaned = []
#         for char in text:
#             # السماح بـ: أحرف عربية، أحرف إنجليزية، أرقام، علامات ترقيم، مسافات
#             if (char in arabic_chars or 
#                 char.isascii() or 
#                 char.isspace() or
#                 char.isdigit() or
#                 char in '.,!?:;()[]{}«»-"\''):
#                 cleaned.append(char)
#             else:
#                 cleaned.append(' ')  # استبدال الأحرف غير المدعومة بمسافة
        
#         return ''.join(cleaned)
#     def query_ai(self, question, context):
#         """Query AI model with farm context - FIXED VERSION"""
#         if not self.is_ollama_available:
#             return "⚠️ المساعد الذكي غير متوفر. يرجى تثبيت Ollama ونموذج qwen2.5:0.5b.\n\nلا يزال بإمكنك استخدام النظام لإدارة البيانات."
        
#         # إصلاح الترميز أولاً
#         self.fix_encoding()
        
#         # إنشاء prompt معالج للعربية
#         prompt = f"""أنت مساعد ذكي لنظام إدارة مزارع الدواجن.
#     أجب باللغة العربية قدر الإمكان، أو استخدم الإنجليزية المبسطة.

#     بيانات المزرعة:
#     {context}  # تقليل حجم السياق

#     سؤال المستخدم: {question}

#     قدم رداً مفيداً يركز على:
#     1. **تحليل البيانات** (من بيانات المزرعة)
#     2. **توصيات عملية** (ممكنة التطبيق)
#     3. **ملاحظات مهمة** (للانتباه لها)

#     إذا كنت تناقش معدلات النفوق أو المشاكل الصحية، دائماً انصح باستشارة طبيب بيطري.
#     اجعل الرد واضحاً ومختصراً. استخدم النقاط للقراءة الأفضل.

#     الرد:"""
        
#         try:
#             # استخدم Popen بدلاً من run للتحكم الأفضل
#             process = subprocess.Popen(
#                 ["ollama", "run", self.model],
#                 stdin=subprocess.PIPE,
#                 stdout=subprocess.PIPE,
#                 stderr=subprocess.PIPE,
#                 text=True,
#                 encoding='utf-8',  # تحديد الترميز
#                 errors='ignore',   # تجاهل الأخطاء
#                 creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0
#             )
            
#             # أرسل المدخلات وانتظر الناتج
#             stdout, stderr = process.communicate(
#                 input=prompt,
#                 timeout=1000  # زيادة المهلة
#             )
            
#             if stdout:
#                 response = stdout.strip()
#                 # تنظيف الناتج
#                 response = self.clean_arabic_text(response)
                
#                 # إزالة كلمة "الرد:" إذا وجدت
#                 if response.startswith("الرد:"):
#                     response = response[5:].strip()
                
#                 return response[:1000]  # تقليل الطول
            
#             return "⚠️ لم أستلم رداً من النموذج. حاول مرة أخرى."
            
#         except subprocess.TimeoutExpired:
#             return "⏱️ استغرقت الاستجابة وقتاً طويلاً. حاول بسؤال أبسط."
#         except Exception as e:
#             error_msg = str(e)
#             if "'charmap' codec" in error_msg:
#                 return "⚠️ مشكلة في عرض الأحرف العربية. جاري إصلاحها تلقائياً..."
#             return f"⚠️ خطأ: {error_msg[:80]}"

#     def get_smart_suggestions(self, cursor):
#         """Generate smart suggestions based on farm data"""
#         suggestions = []
        
#         try:
#             # Check for high mortality rates
#             cursor.execute('''
#                 SELECT f.name, f.initial_count, f.current_count
#                 FROM flocks f
#                 WHERE f.status = 'active'
#             ''')
#             flocks = cursor.fetchall()
            
#             for flock in flocks:
#                 name, initial, current = flock
#                 if initial > 0:
#                     mortality_rate = ((initial - current) / initial) * 100
#                     if mortality_rate > 10:
#                         suggestions.append(f"⚠️ نسبة النفوق مرتفعة في قطيع '{name}': {mortality_rate:.1f}%. راجع الظروف الصحية.")
#                     elif mortality_rate < 5:
#                         suggestions.append(f"✅ أداء جيد لقطيع '{name}' مع نسبة نفوق {mortality_rate:.1f}%.")
            
#             # Check feed consumption patterns
#             cursor.execute('''
#                 SELECT f.name, AVG(dr.feed_consumption)
#                 FROM daily_records dr
#                 JOIN flocks f ON dr.flock_id = f.id
#                 WHERE dr.record_date >= date('now', '-3 days')
#                 GROUP BY f.name
#             ''')
#             feed_stats = cursor.fetchall()
            
#             for stat in feed_stats:
#                 name, avg_feed = stat
#                 if avg_feed and avg_feed > 0:
#                     if avg_feed < 50:
#                         suggestions.append(f"📊 استهلاك العلف منخفض في قطيع '{name}': {avg_feed:.1f} كجم/يوم. تأكد من كفاية التغذية.")
            
#             # Check temperature patterns
#             cursor.execute('''
#                 SELECT f.name, AVG(dr.temperature)
#                 FROM daily_records dr
#                 JOIN flocks f ON dr.flock_id = f.id
#                 WHERE dr.record_date >= date('now', '-7 days')
#                 GROUP BY f.name
#             ''')
#             temp_stats = cursor.fetchall()
            
#             for stat in temp_stats:
#                 name, avg_temp = stat
#                 if avg_temp:
#                     if avg_temp > 28:
#                         suggestions.append(f"🌡️ درجة الحرارة مرتفعة في قطيع '{name}': {avg_temp:.1f}°C. تأكد من التهوية المناسبة.")
#                     elif avg_temp < 20:
#                         suggestions.append(f"🌡️ درجة الحرارة منخفضة في قطيع '{name}': {avg_temp:.1f}°C. تأكد من التدفئة المناسبة.")
            
#             # Check for missing recent records
#             cursor.execute('''
#                 SELECT f.name, MAX(dr.record_date) as last_record
#                 FROM flocks f
#                 LEFT JOIN daily_records dr ON f.id = dr.flock_id
#                 WHERE f.status = 'active'
#                 GROUP BY f.name
#             ''')
#             last_records = cursor.fetchall()
            
#             today = datetime.now().date()
#             for record in last_records:
#                 name, last_record = record
#                 if last_record:
#                     last_date = datetime.strptime(last_record, '%Y-%m-%d').date()
#                     days_since = (today - last_date).days
#                     if days_since > 1:
#                         suggestions.append(f"📝 لم يتم تسجيل بيانات قطيع '{name}' منذ {days_since} أيام.")
#                 else:
#                     suggestions.append(f"📝 قطيع '{name}' ليس له سجلات يومية بعد.")
            
#             return suggestions[:5]  # Return top 5 suggestions
            
#         except Exception as e:
#             return [f"Error generating suggestions: {str(e)}"]

class FarmAIAgent:
    def __init__(self):
        """Initialize AI agent for farm management"""
        self.model = "qwen3-coder:480b-cloud"#"deepseek-v3.1:671b-cloud"#"gpt-oss:120b-cloud"  # Your cloud model
        self.is_ollama_available = self.check_ollama()
        self.encoding_fixed = False  # تتبع إذا تم إصلاح الترميز
        
    def check_ollama(self):
        """Check if Ollama is installed and the model is available"""
        try:
            # First check if Ollama is installed
            result = subprocess.run(
                ["ollama", "--version"],
                capture_output=True,
                text=True,
                timeout=5
            )
            
            if result.returncode == 0:
                # Check if model is available
                result = subprocess.run(
                    ["ollama", "list"],
                    capture_output=True,
                    text=True,
                    timeout=10
                )
                
                # Check if model exists in list OR if it's a cloud model that can be pulled
                if self.model in result.stdout:
                    return True
                else:
                    # Try to pull the cloud model
                    print(f"Model '{self.model}' not found. Attempting to pull...")
                    try:
                        pull_result = subprocess.run(
                            ["ollama", "pull", self.model],
                            capture_output=True,
                            text=True,
                            timeout=60
                        )
                        if pull_result.returncode == 0:
                            print(f"Successfully pulled model: {self.model}")
                            return True
                        else:
                            print(f"Failed to pull model: {pull_result.stderr}")
                            return False
                    except:
                        return False
                return False
        except FileNotFoundError:
            print("Ollama not found. Please install Ollama from https://ollama.ai/")
            return False
        except Exception as e:
            print(f"Error checking Ollama: {str(e)}")
            return False
    
    def get_farm_summary(self, *args):
        """قراءة كامل قاعدة البيانات وإرجاعها بصيغة JSON"""
        try:
            # Create a new database connection for this function
            db_path = 'data/farm.db'
            
            # Check if database exists
            if not os.path.exists(db_path):
                error_summary = {
                    "خطأ": "قاعدة البيانات غير موجودة",
                    "تفاصيل_الخطأ": f"ملف قاعدة البيانات غير موجود في: {db_path}",
                    "التاريخ": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                return json.dumps(error_summary, ensure_ascii=False, indent=2)
            
            # Create connection and cursor
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            summary = {
                "المزرعة": {},
                "القطعان": [],
                "التسجيلات_اليومية": [],
                "التكاليف": [],
                "الملخص": {},
                "المعلومات": {
                    "تاريخ_التحديث": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "إصدار_البيانات": "1.0"
                }
            }
            
            # ===== 1. قراءة جميع القطعان =====
            cursor.execute('''
                SELECT id, name, breed, start_date, initial_count, current_count, 
                       status, price_per_bird, created_at 
                FROM flocks 
                ORDER BY start_date DESC
            ''')
            flocks = cursor.fetchall()
            
            total_initial_birds = 0
            total_current_birds = 0
            total_flock_value = 0
            
            for flock in flocks:
                id, name, breed, start_date, initial_count, current_count, status, price_per_bird, created_at = flock
                
                # حساب الإحصائيات
                total_initial_birds += initial_count
                total_current_birds += current_count
                flock_value = current_count * (price_per_bird or 0)
                total_flock_value += flock_value
                
                # حساب العمر
                try:
                    start_date_obj = datetime.strptime(start_date, '%Y-%m-%d')
                    age_days = (datetime.now() - start_date_obj).days
                except:
                    age_days = 0
                
                # حساب معدل النفوق
                mortality_rate = 0
                if initial_count > 0:
                    mortality_rate = ((initial_count - current_count) / initial_count) * 100
                
                summary["القطعان"].append({
                    "رقم_المعرف": id,
                    "اسم_القطيع": name,
                    "السلالة": breed or "غير محددة",
                    "تاريخ_البداية": start_date,
                    "العمر_بالأيام": age_days,
                    "العدد_الابتدائي": initial_count,
                    "العدد_الحالي": current_count,
                    "سعر_الطائر": f"${price_per_bird or 0:.2f}",
                    "قيمة_القطيع": f"${flock_value:.2f}",
                    "الفقدان": initial_count - current_count,
                    "معدل_النفوق": f"{mortality_rate:.2f}%",
                    "الحالة": status,
                    "تاريخ_الإضافة": created_at
                })
            
            # ===== 2. قراءة جميع التسجيلات اليومية =====
            cursor.execute('''
                SELECT dr.id, f.name as flock_name, dr.flock_id, dr.record_date, 
                    dr.mortality, dr.feed_consumption, dr.water_consumption, 
                    dr.average_weight, dr.temperature, dr.notes
                FROM daily_records dr
                JOIN flocks f ON dr.flock_id = f.id
                ORDER BY dr.record_date DESC, dr.id DESC
            ''')
            daily_records = cursor.fetchall()
            
            total_mortality = 0
            total_feed_consumption = 0
            total_water_consumption = 0
            records_count = len(daily_records)
            
            for record in daily_records:
                id, flock_name, flock_id, date, mortality, feed, water, weight, temperature, notes = record
                
                # جمع الإحصائيات
                total_mortality += mortality or 0
                total_feed_consumption += feed or 0
                total_water_consumption += water or 0
                
                summary["التسجيلات_اليومية"].append({
                    "رقم_المعرف": id,
                    "رقم_القطيع": flock_id,
                    "اسم_القطيع": flock_name,
                    "تاريخ_التسجيل": date,
                    "عدد_النفوق": mortality or 0,
                    "استهلاك_العلف_كجم": feed or 0,
                    "استهلاك_الماء_لتر": water or 0,
                    "متوسط_الوزن_كجم": weight or 0,
                    "درجة_الحرارة": f"{temperature or 0}°C",
                    "ملاحظات": notes or ""
                })
            
            # ===== 3. قراءة جميع التكاليف =====
            cursor.execute('''
                SELECT e.id, f.name as flock_name, e.flock_id, e.expense_date, 
                    e.category, e.amount, e.description
                FROM expenses e
                JOIN flocks f ON e.flock_id = f.id
                ORDER BY e.expense_date DESC, e.id DESC
            ''')
            expenses = cursor.fetchall()
            
            total_expenses = 0
            expenses_by_category = {}
            
            for expense in expenses:
                id, flock_name, flock_id, date, category, amount, description = expense
                
                # جمع الإحصائيات
                total_expenses += amount
                
                # تصنيف التكاليف
                if category in expenses_by_category:
                    expenses_by_category[category] += amount
                else:
                    expenses_by_category[category] = amount
                
                summary["التكاليف"].append({
                    "رقم_المعرف": id,
                    "رقم_القطيع": flock_id,
                    "اسم_القطيع": flock_name,
                    "تاريخ_المصروف": date,
                    "فئة_المصروف": category,
                    "المبلغ": amount,
                    "الوصف": description or ""
                })
            
            # ===== 4. معلومات المزرعة العامة =====
            summary["المزرعة"] = {
                "إجمالي_القطعان": len(flocks),
                "القطعان_النشطة": len([f for f in summary["القطعان"] if f["الحالة"] == "active"]),
                "القطعان_المغلقة": len([f for f in summary["القطعان"] if f["الحالة"] != "active"]),
                "إجمالي_الطيور_الأولى": total_initial_birds,
                "إجمالي_الطيور_الحالية": total_current_birds,
                "إجمالي_الفقدان": total_initial_birds - total_current_birds,
                "إجمالي_قيمة_القطعان": f"${total_flock_value:.2f}",
                "معدل_النفوق_الإجمالي": f"{((total_initial_birds - total_current_birds) / total_initial_birds * 100) if total_initial_birds > 0 else 0:.2f}%"
            }
            
            # ===== 5. ملخص الإحصائيات =====
            avg_mortality_per_record = total_mortality / records_count if records_count > 0 else 0
            avg_feed_per_record = total_feed_consumption / records_count if records_count > 0 else 0
            avg_water_per_record = total_water_consumption / records_count if records_count > 0 else 0
            
            summary["الملخص"] = {
                "التسجيلات_اليومية": {
                    "إجمالي_التسجيلات": records_count,
                    "إجمالي_النفوق": total_mortality,
                    "متوسط_النفوق_يومياً": f"{avg_mortality_per_record:.1f}",
                    "إجمالي_العلف_كجم": f"{total_feed_consumption:.1f}",
                    "متوسط_العلف_يومياً_كجم": f"{avg_feed_per_record:.1f}",
                    "إجمالي_الماء_لتر": f"{total_water_consumption:.1f}",
                    "متوسط_الماء_يومياً_لتر": f"{avg_water_per_record:.1f}"
                },
                "التكاليف": {
                    "إجمالي_التكاليف": f"${total_expenses:.2f}",
                    "عدد_الفواتير": len(expenses),
                    "متوسط_المصروف_فواتير": f"${total_expenses / len(expenses) if len(expenses) > 0 else 0:.2f}",
                    "التكاليف_حسب_الفئة": {cat: f"${amount:.2f}" for cat, amount in expenses_by_category.items()}
                },
                "التواريخ": {
                    "أول_تسجيل": summary["التسجيلات_اليومية"][-1]["تاريخ_التسجيل"] if summary["التسجيلات_اليومية"] else "لا يوجد",
                    "آخر_تسجيل": summary["التسجيلات_اليومية"][0]["تاريخ_التسجيل"] if summary["التسجيلات_اليومية"] else "لا يوجد",
                    "أقدم_قطيع": summary["القطعان"][-1]["تاريخ_البداية"] if summary["القطعان"] else "لا يوجد",
                    "أحدث_قطيع": summary["القطعان"][0]["تاريخ_البداية"] if summary["القطعان"] else "لا يوجد"
                },
                "الأسعار": {
                    "إجمالي_قيمة_القطعان": f"${total_flock_value:.2f}",
                    "متوسط_سعر_الطائر": f"${total_flock_value / total_current_birds if total_current_birds > 0 else 0:.2f}"
                }
            }
            
            # ===== 6. إحصائيات إضافية =====
            if summary["القطعان"]:
                # أفضل وأسوأ أداء
                flocks_with_mortality = [
                    (f["اسم_القطيع"], float(f["معدل_النفوق"].replace('%', ''))) 
                    for f in summary["القطعان"] 
                    if f["العدد_الابتدائي"] > 0
                ]
                
                if flocks_with_mortality:
                    best_flock = min(flocks_with_mortality, key=lambda x: x[1])
                    worst_flock = max(flocks_with_mortality, key=lambda x: x[1])
                    
                    summary["الملخص"]["أفضل_أداء"] = {
                        "اسم_القطيع": best_flock[0],
                        "معدل_النفوق": f"{best_flock[1]}%"
                    }
                    
                    summary["الملخص"]["أسوأ_أداء"] = {
                        "اسم_القطيع": worst_flock[0],
                        "معدل_النفوق": f"{worst_flock[1]}%"
                    }
            
            # ===== 7. الإحصائيات الحالية =====
            today = datetime.now().strftime('%Y-%m-%d')
            cursor.execute('''
                SELECT SUM(mortality), SUM(feed_consumption), SUM(water_consumption), AVG(temperature)
                FROM daily_records 
                WHERE record_date = ?
            ''', (today,))
            
            today_stats = cursor.fetchone()
            summary["اليوم"] = {
                "التاريخ": today,
                "النفوق": today_stats[0] or 0,
                "العلف_كجم": today_stats[1] or 0,
                "الماء_لتر": today_stats[2] or 0,
                "متوسط_الحرارة": f"{today_stats[3] or 0:.1f}°C"
            }
            
            # حساب الحجم التقريبي
            json_data = json.dumps(summary, ensure_ascii=False, indent=2)
            data_size = len(json_data)
            
            summary["المعلومات"]["حجم_البيانات"] = f"{data_size} حرف"
            summary["المعلومات"]["عدد_السجلات"] = {
                "القطعان": len(summary["القطعان"]),
                "التسجيلات_اليومية": len(summary["التسجيلات_اليومية"]),
                "التكاليف": len(summary["التكاليف"])
            }
            
            # Close the database connection
            conn.close()
            
            return json.dumps(summary, ensure_ascii=False, indent=2)
            
        except Exception as e:
            error_summary = {
                "خطأ": "فشل في قراءة قاعدة البيانات",
                "تفاصيل_الخطأ": str(e),
                "التاريخ": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            return json.dumps(error_summary, ensure_ascii=False, indent=2)

    def query_ai(self, question, context=None):
        """Query AI model with farm context - SIMPLIFIED VERSION"""
        if not self.is_ollama_available:
            return "⚠️ المساعد الذكي غير متوفر. يرجى تثبيت Ollama وتشغيله.\n\nلا يزال بإمكانك استخدام النظام لإدارة البيانات."
        
        # إصلاح الترميز أولاً
        self.fix_encoding()
        
        # If context is not provided, get it from get_farm_summary
        if context is None:
            context = self.get_farm_summary()  # Now calls without arguments
        
        prompt = f"""You are an intelligent and professional assistant specialized in analyzing poultry farm data.

Your rules:
- All responses must be in Modern Standard Arabic only.
- Never reveal internal reasoning, chain-of-thought, or hidden analysis steps.
- Make every response suitable for user question
- Responses must be concise, professional, and free of unnecessary details.
Context:{context}
User Question:{question}
Do not add irrelevant information. Do not generate anything not grounded in the provided data.
All final output must be in Arabic only.
        """  
        try:
            # استخدم Popen مع تحسينات
            process = subprocess.Popen(
                [
                    "ollama",
                    "run",
                    self.model,
                    ],
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                encoding='utf-8',
                errors='ignore',
                creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0
            )
            
            # أرسل المدخلات وانتظر الناتج
            stdout, stderr = process.communicate(
                input=prompt,
                timeout=30  # تقليل المهلة
            )
            
            if stdout:
                response = stdout.strip()
                # تنظيف الناتج
                response = self.clean_arabic_text(response)
                
                # إزالة أي نص قبل "الرد:" إذا وجد
                # if "الرد:" in response:
                #     response = response.split("الرد:")[-1].strip()
                # if "done thinking.:" in response:
                response = response.split("done thinking.")[-1].strip()
                response = response.replace('**', '')  # Remove bold
                response = response.replace('*', '')   # Remove italics/asterisks
                response = response.replace('__', '')  # Remove underline
                response = response.replace('_', '')   # Remove underscore formatting
                return response  # تقليل الطول
            
            if stderr:
                return f"⚠️ خطأ في النموذج: {stderr[:100]}"
            
            return "⚠️ لم أستلم رداً من النموذج. حاول مرة أخرى."
            
        except subprocess.TimeoutExpired:
            return "⏱️ استغرقت الاستجابة وقتاً طويلاً. حاول بسؤال أبسط."
        except Exception as e:
            error_msg = str(e)
            return f"⚠️ خطأ: {error_msg[:100]}"

    def get_smart_suggestions(self, cursor=None):
        """Generate smart suggestions based on farm data - SIMPLIFIED VERSION"""
        suggestions = []
        
        try:
            # Create database connection if cursor not provided
            if cursor is None:
                conn = sqlite3.connect('data/farm.db')
                cursor = conn.cursor()
                created_connection = True
            else:
                created_connection = False
            
            # Check for high mortality rates
            cursor.execute('''
                SELECT f.name, f.initial_count, f.current_count
                FROM flocks f
                WHERE f.status = 'active'
            ''')
            flocks = cursor.fetchall()
            
            for flock in flocks:
                name, initial, current = flock
                if initial > 0:
                    mortality_rate = ((initial - current) / initial) * 100
                    if mortality_rate > 10:
                        suggestions.append(f"⚠️ نسبة النفوق مرتفعة في قطيع '{name}': {mortality_rate:.1f}%. راجع الظروف الصحية.")
                    elif mortality_rate < 5:
                        suggestions.append(f"✅ أداء جيد لقطيع '{name}' مع نسبة نفوق {mortality_rate:.1f}%.")
            
            # Check for missing recent records
            cursor.execute('''
                SELECT f.name, MAX(dr.record_date) as last_record
                FROM flocks f
                LEFT JOIN daily_records dr ON f.id = dr.flock_id
                WHERE f.status = 'active'
                GROUP BY f.name
            ''')
            last_records = cursor.fetchall()
            
            today = datetime.now().date()
            for record in last_records:
                name, last_record = record
                if last_record:
                    last_date = datetime.strptime(last_record, '%Y-%m-%d').date()
                    days_since = (today - last_date).days
                    if days_since > 1:
                        suggestions.append(f"📝 لم يتم تسجيل بيانات قطيع '{name}' منذ {days_since} أيام.")
                else:
                    suggestions.append(f"📝 قطيع '{name}' ليس له سجلات يومية بعد.")
            
            # Check temperature
            cursor.execute('''
                SELECT f.name, AVG(dr.temperature)
                FROM daily_records dr
                JOIN flocks f ON dr.flock_id = f.id
                WHERE dr.record_date >= date('now', '-3 days')
                GROUP BY f.name
            ''')
            temp_stats = cursor.fetchall()
            
            for stat in temp_stats:
                name, avg_temp = stat
                if avg_temp:
                    if avg_temp > 28:
                        suggestions.append(f"🌡️ درجة الحرارة مرتفعة في قطيع '{name}': {avg_temp:.1f}°C.")
                    elif avg_temp < 20:
                        suggestions.append(f"🌡️ درجة الحرارة منخفضة في قطيع '{name}': {avg_temp:.1f}°C.")
            
            # Close connection if we created it
            if created_connection:
                conn.close()
            
            if not suggestions:
                suggestions.append("📊 لا توجد اقتراحات حالياً. استمر في تسجيل البيانات اليومية.")
            
            return suggestions[:5]  # Return top 5 suggestions
            
        except Exception as e:
            return [f"📊 جاري تحليل بيانات المزرعة..."]
    
    def fix_encoding(self):
        """إصلاح مشاكل ترميز الأحرف العربية"""
        if not self.encoding_fixed and os.name == 'nt':  # Windows فقط
            try:
                # تحويل الترميز في موجه الأوامر
                import ctypes
                ctypes.windll.kernel32.SetConsoleCP(65001)  # UTF-8
                ctypes.windll.kernel32.SetConsoleOutputCP(65001)  # UTF-8
                self.encoding_fixed = True
            except:
                pass
    
    def clean_arabic_text(self, text):
        """تنظيف النص العربي من الأحرف غير المدعومة"""
        if not text:
            return text
        
        cleaned = []
        for char in text:
            # السماح بـ: أحرف عربية، أحرف إنجليزية، أرقام، علامات ترقيم، مسافات
            if (ord('ا') <= ord(char) <= ord('ي') or  # Arabic letters
                ord('أ') <= ord(char) <= ord('غ') or  # More Arabic
                char.isascii() or 
                char.isspace() or
                char.isdigit() or
                char in '.,!?:;()[]{}«»-"\'' or
                char in 'ًٌٍَُِّْ'):  # Arabic diacritics
                cleaned.append(char)
            else:
                cleaned.append(' ')  # استبدال الأحرف غير المدعومة بمسافة
        
        return ''.join(cleaned)

class ChickenFarmManager:
    def __init__(self, root):
        self.root = root
        self.root.title("🐔 نظام إدارة مزرعة دواجن")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize database
        self.setup_database()
        
        # Initialize AI agent
        self.ai_agent = FarmAIAgent()
        
        # Create main interface
        self.create_main_interface()
        
        # Load initial data
        self.load_dashboard_data()
        
        # Check AI availability
        self.check_ai_status()
    
    # def check_ai_status(self):
    #     """Check and display AI agent status"""
    #     if not self.ai_agent.is_ollama_available:
    #         self.status_bar.config(text="⚠️ المساعد الذكي غير متوفر. تثبيت Ollama للاستفادة من التحليلات المتقدمة.")
    
    def check_ai_status(self):
        """Check and display AI agent status"""
        if not self.ai_agent.is_ollama_available:
            self.status_bar.config(text="⚠️ المساعد الذكي غير متوفر. تثبيت Ollama وتشغيله للاستفادة من التحليلات المتقدمة.")
        else:
            self.status_bar.config(text="✅ المساعد الذكي جاهز للاستخدام. استخدم تبويب '🤖 مساعد ذكي' للاستفادة منه.")

    def setup_database(self):
        """Initialize SQLite database"""
        # Create data directory if it doesn't exist
        if not os.path.exists('data'):
            os.makedirs('data')
            
        self.conn = sqlite3.connect('data/farm.db')
        self.cursor = self.conn.cursor()
        
        # Create tables if they don't exist
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS flocks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                start_date TEXT NOT NULL,
                initial_count INTEGER,
                current_count INTEGER,
                price_per_bird REAL DEFAULT 0,
                status TEXT DEFAULT 'active',
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Check if breed column exists, if not add it
        try:
            self.cursor.execute("SELECT breed FROM flocks LIMIT 1")
        except sqlite3.OperationalError:
            # السلالة column doesn't exist, so add it
            self.cursor.execute('ALTER TABLE flocks ADD COLUMN breed TEXT')
            print("Added breed column to flocks table")
        
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS daily_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                flock_id INTEGER,
                record_date TEXT NOT NULL,
                mortality INTEGER DEFAULT 0,
                feed_consumption REAL,
                water_consumption REAL,
                average_weight REAL,
                temperature REAL,
                notes TEXT,
                FOREIGN KEY (flock_id) REFERENCES flocks (id)
            )
        ''')
        
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                flock_id INTEGER,
                expense_date TEXT NOT NULL,
                category TEXT NOT NULL,
                amount REAL NOT NULL,
                description TEXT,
                FOREIGN KEY (flock_id) REFERENCES flocks (id)
            )
        ''')
        
        # Check if water_consumption column exists
        try:
            self.cursor.execute("SELECT water_consumption FROM daily_records LIMIT 1")
        except sqlite3.OperationalError:
            # water_consumption column doesn't exist, so add it
            self.cursor.execute('ALTER TABLE daily_records ADD COLUMN water_consumption REAL')
            print("Added water_consumption column to daily_records table")
        
        # Check if temperature column exists
        try:
            self.cursor.execute("SELECT temperature FROM daily_records LIMIT 1")
        except sqlite3.OperationalError:
            # temperature column doesn't exist, so add it
            self.cursor.execute('ALTER TABLE daily_records ADD COLUMN temperature REAL')
            print("Added temperature column to daily_records table")
        
        # Check if price_per_bird column exists
        try:
            self.cursor.execute("SELECT price_per_bird FROM flocks LIMIT 1")
        except sqlite3.OperationalError:
            # price_per_bird column doesn't exist, so add it
            self.cursor.execute('ALTER TABLE flocks ADD COLUMN price_per_bird REAL DEFAULT 0')
            print("Added price_per_bird column to flocks table")
            
        self.conn.commit()
    
    def create_main_interface(self):
        """Create the main window with tabs"""
        
        # Header
        header_frame = tk.Frame(self.root, bg='#2E7D32', height=80)
        header_frame.pack(fill='x', padx=10, pady=10)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame,
            text="🐔 نظام إدارة مزرعة دواجن",
            font=('Arial', 20, 'bold'),
            fg='white',
            bg='#2E7D32'
        )
        title_label.pack(pady=20)
        
        # Create notebook (tabs)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create tabs
        self.create_dashboard_tab()
        self.create_flocks_tab()
        self.create_daily_tab()
        self.create_expenses_tab()
        self.create_reports_tab()
        self.create_ai_assistant_tab()  # New AI Assistant tab
        
        # الحالة bar
        self.status_bar = tk.Label(
            self.root,
            text="مرحباً بك في نظام إدارة مزرعة الدواجن",
            bd=1,
            relief=tk.SUNKEN,
            anchor=tk.W
        )
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def create_ai_assistant_tab(self):
        """Create AI Assistant tab"""
        self.ai_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.ai_tab, text="🤖 مساعد ذكي")
        
        # Main container
        main_container = tk.Frame(self.ai_tab, bg='#f0f0f0')
        main_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Left panel - Smart Suggestions
        left_panel = tk.Frame(main_container, bg='white', relief=tk.RAISED, borderwidth=1)
        left_panel.pack(side=tk.LEFT, fill='both', expand=True, padx=(0, 5), pady=5)
        
        tk.Label(left_panel, text="💡 اقتراحات ذكية", 
                font=('Arial', 12, 'bold'), bg='white').pack(pady=10)
        
        self.suggestions_text = scrolledtext.ScrolledText(
            left_panel,
            height=15,
            wrap=tk.WORD,
            font=('Arial', 10),
            bg='#fafafa'
        )
        self.suggestions_text.pack(fill='both', expand=True, padx=10, pady=(0, 10))
        
        tk.Button(left_panel, text="🔄 تحديث الاقتراحات", 
                 command=self.update_suggestions,
                 bg='#4CAF50', fg='white').pack(pady=(0, 10))
        
        # Right panel - AI Chat
        right_panel = tk.Frame(main_container, bg='white', relief=tk.RAISED, borderwidth=1)
        right_panel.pack(side=tk.RIGHT, fill='both', expand=True, padx=(5, 0), pady=5)
        
        tk.Label(right_panel, text="🧠 مساعد المزرعة الذكي", 
                font=('Arial', 12, 'bold'), bg='white').pack(pady=10)
        
        # AI status
        self.ai_status_label = tk.Label(
            right_panel, 
            text="الحالة: جاهز" if self.ai_agent.is_ollama_available else "⚠️ المساعد غير متوفر",
            bg='white',
            fg='#2E7D32' if self.ai_agent.is_ollama_available else '#C62828'
        )
        self.ai_status_label.pack(pady=(0, 10))
        
        # Chat display
        self.ai_chat_display = scrolledtext.ScrolledText(
            right_panel,
            height=12,
            wrap=tk.WORD,
            font=('Arial', 10),
            bg='#fafafa'
        )
        self.ai_chat_display.pack(fill='both', expand=True, padx=10, pady=(0, 10))
        
        # Welcome message
        welcome_msg = "🤖 مرحباً! أنا مساعدك الذكي لتحليل بيانات المزرعة.\n"
        welcome_msg += "يمكنني:\n"
        welcome_msg += "• تحليل أداء القطعان\n• تقديم توصيات عملية\n• اكتشاف الأنماط في البيانات\n"
        welcome_msg += "• الإجابة على أسئلتك عن المزرعة\n\n"
        welcome_msg += "جرب أن تسأل:\n"
        welcome_msg += "- ما هو أفضل أداء للقطيع؟\n"
        welcome_msg += "- كيف يمكن تحسين نسبة النفوق؟\n"
        welcome_msg += "- ما هي التكاليف الرئيسية؟\n"
        welcome_msg += "=" * 40 + "\n"
        self.ai_chat_display.insert(tk.END, welcome_msg)
        
        # Input area
        input_frame = tk.Frame(right_panel, bg='white')
        input_frame.pack(fill='x', padx=10, pady=(0, 10))
        
        self.ai_input = tk.Entry(input_frame, font=('Arial', 10))
        self.ai_input.pack(side=tk.LEFT, fill='x', expand=True, padx=(0, 10))
        self.ai_input.bind('<Return>', lambda e: self.ask_ai_question())
        
        tk.Button(input_frame, text="سؤال", 
                 command=self.ask_ai_question,
                 bg='#2196F3', fg='white').pack(side=tk.RIGHT)
        
        # Quick questions buttons
        quick_frame = tk.Frame(right_panel, bg='white')
        quick_frame.pack(fill='x', padx=10, pady=(0, 10))
        
        quick_questions = [
            ("📊 تحليل القطعان", "حلل أداء كل القطعان"),
            ("💰 تحليل التكاليف", "ما هي التكاليف الرئيسية؟"),
            ("📈 نسبة النفوق", "ما هي أفضل وأسوأ نسبة نفوق؟"),
            ("🍗 توصيات العلف", "ما هي توصياتك للعلف؟")
        ]
        
        for i, (text, question) in enumerate(quick_questions):
            btn = tk.Button(
                quick_frame,
                text=text,
                command=lambda q=question: self.ask_quick_ai_question(q),
                width=15,
                bg='#E3F2FD',
                font=('Arial', 9)
            )
            btn.grid(row=0, column=i, padx=2)
        
#         # Setup instructions (if AI not available)
#         if not self.ai_agent.is_ollama_available:
#             setup_frame = tk.Frame(right_panel, bg='#FFF3E0', relief=tk.RIDGE, borderwidth=1)
#             setup_frame.pack(fill='x', padx=10, pady=10)
            
#             tk.Label(setup_frame, text="⚙️ تثبيت المساعد الذكي", 
#                     font=('Arial', 10, 'bold'), bg='#FFF3E0').pack(pady=5)
            
#             instructions = """لتشغيل المساعد الذكي:
# 1. قم بتنزيل Ollama من: ollama.ai
# 2. قم بتثبيته على جهازك
# 3. افتح Terminal/CMD وأكتب:
#    ollama pull qwen2.5:0.5b
# 4. أعد تشغيل البرنامج"""
            
#             tk.Label(setup_frame, text=instructions, 
#                     font=('Arial', 9), bg='#FFF3E0', justify=tk.LEFT).pack(pady=5)
        
#         # Load initial suggestions
#         self.update_suggestions()
                # Setup instructions (if AI not available)
        if not self.ai_agent.is_ollama_available:
            setup_frame = tk.Frame(right_panel, bg='#FFF3E0', relief=tk.RIDGE, borderwidth=1)
            setup_frame.pack(fill='x', padx=10, pady=10)
            
            tk.Label(setup_frame, text="⚙️ تثبيت المساعد الذكي", 
                    font=('Arial', 10, 'bold'), bg='#FFF3E0').pack(pady=5)
            
            instructions = """لتشغيل المساعد الذكي:
1. قم بتنزيل Ollama من: https://ollama.ai/
2. قم بتثبيته على جهازك
3. افتح Terminal/CMD وأكتب:
   ollama pull gpt-oss:120b-cloud
4. تأكد من تشغيل Ollama في الخلفية
5. أعد تشغيل البرنامج"""
            
            tk.Label(setup_frame, text=instructions, 
                    font=('Arial', 9), bg='#FFF3E0', justify=tk.LEFT).pack(pady=5)
    
    def update_suggestions(self):
        """Update smart suggestions panel"""
        self.suggestions_text.delete(1.0, tk.END)
        
        suggestions = self.ai_agent.get_smart_suggestions(self.cursor)
        
        if suggestions:
            self.suggestions_text.insert(tk.END, "💡 اقتراحات ذكية للمزرعة:\n\n")
            for i, suggestion in enumerate(suggestions, 1):
                self.suggestions_text.insert(tk.END, f"{i}. {suggestion}\n\n")
        else:
            self.suggestions_text.insert(tk.END, "📊 جاري تحليل بيانات المزرعة...\n\n")
            self.suggestions_text.insert(tk.END, "لا توجد اقتراحات حالياً. تأكد من تسجيل البيانات اليومية.")
    
    def ask_ai_question(self):
        """Ask question to AI assistant"""
        question = self.ai_input.get().strip()
        if not question:
            return
        
        # Add user question to chat
        self.ai_chat_display.insert(tk.END, f"\n👤 أنا: {question}\n")
        self.ai_chat_display.see(tk.END)
        
        # Clear input
        self.ai_input.delete(0, tk.END)
        
        # Disable input while processing
        self.ai_input.config(state='disabled')
        
        # Process in background thread
        threading.Thread(
            target=self.process_ai_question,
            args=(question,),
            daemon=True
        ).start()
    
    def ask_quick_ai_question(self, question):
        """Use predefined quick question"""
        self.ai_input.delete(0, tk.END)
        self.ai_input.insert(0, question)
        self.ask_ai_question()
    
    def process_ai_question(self, question):
        """Process AI question in background"""
        try:
            # Get farm data context
            context = self.ai_agent.get_farm_summary(self.cursor)
            
            # Get AI response
            response = self.ai_agent.query_ai(question, context)
            
            # Update chat display
            self.root.after(0, lambda: self.show_ai_response(response))
            
        except Exception as e:
            error_msg = f"⚠️ خطأ في المعالجة: {str(e)}"
            self.root.after(0, lambda: self.show_ai_response(error_msg))
    
    def show_ai_response(self, response):
        """Show AI response in chat"""
        # Re-enable input
        self.ai_input.config(state='normal')
        
        # Add AI response to chat
        self.ai_chat_display.insert(tk.END, f"\n🤖 المساعد: {response}\n")
        self.ai_chat_display.insert(tk.END, "=" * 40 + "\n")
        self.ai_chat_display.see(tk.END)
    
    def create_dashboard_tab(self):
        """Create dashboard tab"""
        self.dashboard_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.dashboard_tab, text="📊 لوحة التحكم")
        
        # Quick stats frame
        stats_frame = ttk.LabelFrame(self.dashboard_tab, text="بيان الحالة", padding=10)
        stats_frame.pack(fill='x', padx=10, pady=10)
        
        # Stats widgets
        stats_grid = tk.Frame(stats_frame)
        stats_grid.pack(fill='x')
        
        # Total Flocks
        total_flocks_frame = tk.Frame(stats_grid, bg='#E3F2FD', relief=tk.RAISED, bd=1)
        total_flocks_frame.grid(row=0, column=0, padx=5, pady=5, sticky='ew')
        
        tk.Label(total_flocks_frame, text="أجمالى القطيع", font=('Arial', 12, 'bold'), 
                bg='#E3F2FD').pack(pady=(10, 0))
        self.total_flocks_label = tk.Label(total_flocks_frame, text="0", font=('Arial', 24, 'bold'), 
                                         bg='#E3F2FD', fg='#1976D2')
        self.total_flocks_label.pack(pady=(0, 10))
        
        # Active Flocks
        active_flocks_frame = tk.Frame(stats_grid, bg='#E8F5E8', relief=tk.RAISED, bd=1)
        active_flocks_frame.grid(row=0, column=1, padx=5, pady=5, sticky='ew')
        
        tk.Label(active_flocks_frame, text="القطعان النشطة", font=('Arial', 12, 'bold'), 
                bg='#E8F5E8').pack(pady=(10, 0))
        self.active_flocks_label = tk.Label(active_flocks_frame, text="0", font=('Arial', 24, 'bold'), 
                                          bg='#E8F5E8', fg='#2E7D32')
        self.active_flocks_label.pack(pady=(0, 10))
        
        # اليوم's وفيات
        mortality_frame = tk.Frame(stats_grid, bg='#FFEBEE', relief=tk.RAISED, bd=1)
        mortality_frame.grid(row=0, column=2, padx=5, pady=5, sticky='ew')
        
        tk.Label(mortality_frame, text="وفيات اليوم", font=('Arial', 12, 'bold'), 
                bg='#FFEBEE').pack(pady=(10, 0))
        self.mortality_label = tk.Label(mortality_frame, text="0", font=('Arial', 24, 'bold'), 
                                      bg='#FFEBEE', fg='#C62828')
        self.mortality_label.pack(pady=(0, 10))
        
        # أجمالى التكاليف
        expenses_frame = tk.Frame(stats_grid, bg='#FFF3E0', relief=tk.RAISED, bd=1)
        expenses_frame.grid(row=0, column=3, padx=5, pady=5, sticky='ew')
        
        tk.Label(expenses_frame, text="أجمالى التكاليف", font=('Arial', 12, 'bold'), 
                bg='#FFF3E0').pack(pady=(10, 0))
        self.expenses_label = tk.Label(expenses_frame, text="$0", font=('Arial', 24, 'bold'), 
                                     bg='#FFF3E0', fg='#EF6C00')
        self.expenses_label.pack(pady=(0, 10))
        
        # قيمة القطعان
        flock_value_frame = tk.Frame(stats_grid, bg='#F3E5F5', relief=tk.RAISED, bd=1)
        flock_value_frame.grid(row=1, column=0, padx=5, pady=5, sticky='ew')
        
        tk.Label(flock_value_frame, text="قيمة القطعان", font=('Arial', 12, 'bold'), 
                bg='#F3E5F5').pack(pady=(10, 0))
        self.flock_value_label = tk.Label(flock_value_frame, text="$0", font=('Arial', 24, 'bold'), 
                                        bg='#F3E5F5', fg='#7B1FA2')
        self.flock_value_label.pack(pady=(0, 10))
        
        # متوسط الحرارة
        temperature_frame = tk.Frame(stats_grid, bg='#E1F5FE', relief=tk.RAISED, bd=1)
        temperature_frame.grid(row=1, column=1, padx=5, pady=5, sticky='ew')
        
        tk.Label(temperature_frame, text="متوسط الحرارة", font=('Arial', 12, 'bold'), 
                bg='#E1F5FE').pack(pady=(10, 0))
        self.temperature_label = tk.Label(temperature_frame, text="0°C", font=('Arial', 24, 'bold'), 
                                        bg='#E1F5FE', fg='#0277BD')
        self.temperature_label.pack(pady=(0, 10))
        
        # Configure grid weights
        for i in range(4):
            stats_grid.columnconfigure(i, weight=1)
        
        # Quick actions
        actions_frame = ttk.LabelFrame(self.dashboard_tab, text="عمليات سريعة", padding=10)
        actions_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Button(actions_frame, text="➕ إضافة قطيع جديد", command=self.add_new_flock,
                 bg='#4CAF50', fg='white', font=('Arial', 11)).pack(side=tk.LEFT, padx=5)
        tk.Button(actions_frame, text="📝 تسجيل البيانات اليومية", command=self.record_daily_data,
                 bg='#2196F3', fg='white', font=('Arial', 11)).pack(side=tk.LEFT, padx=5)
        tk.Button(actions_frame, text="💰 إضافة تكلفة", command=self.add_expense,
                 bg='#FF9800', fg='white', font=('Arial', 11)).pack(side=tk.LEFT, padx=5)
        
        # Recent activity
        activity_frame = ttk.LabelFrame(self.dashboard_tab, text="النشاط مؤخرا", padding=10)
        activity_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.activity_text = tk.Text(activity_frame, height=10, wrap=tk.WORD)
        scrollbar = ttk.Scrollbar(activity_frame, orient="vertical", command=self.activity_text.yview)
        self.activity_text.configure(yscrollcommand=scrollbar.set)
        
        self.activity_text.pack(side=tk.LEFT, fill='both', expand=True)
        scrollbar.pack(side=tk.RIGHT, fill='y')
    
    def create_flocks_tab(self):
        """Create flocks management tab"""
        self.flocks_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.flocks_tab, text="🐔 القطعان")
        
        # Controls frame
        controls_frame = tk.Frame(self.flocks_tab)
        controls_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Button(controls_frame, text="➕ إضافة قطيع جديد", command=self.add_new_flock,
                 bg='#4CAF50', fg='white').pack(side=tk.LEFT, padx=5)
        tk.Button(controls_frame, text="🔄 تحديث", command=self.load_flocks_data,
                 bg='#2196F3', fg='white').pack(side=tk.LEFT, padx=5)
        
        # Flocks table
        table_frame = ttk.LabelFrame(self.flocks_tab, text="قائمة القطعان", padding=10)
        table_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create treeview
        columns = ('ترقيم', 'الأسم', 'تاريخ البداية', 'عدد البداية', 'العدد الحالى', 'سعر الطائر', 'قيمة القطيع', 'الحالة')
        self.flocks_tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=15)
        
        # Define headings
        for col in columns:
            self.flocks_tree.heading(col, text=col)
            if col == 'قيمة القطيع' or col == 'سعر الطائر':
                self.flocks_tree.column(col, width=120)
            else:
                self.flocks_tree.column(col, width=100)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.flocks_tree.yview)
        self.flocks_tree.configure(yscrollcommand=scrollbar.set)
        
        self.flocks_tree.pack(side=tk.LEFT, fill='both', expand=True)
        scrollbar.pack(side=tk.RIGHT, fill='y')
        
        # Load data
        self.load_flocks_data()
    
    def create_daily_tab(self):
        """Create daily records tab"""
        self.daily_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.daily_tab, text="📝 تقارير يومية")
        
        # Controls frame
        controls_frame = tk.Frame(self.daily_tab)
        controls_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Button(controls_frame, text="➕ إضافة بيان يومى", command=self.record_daily_data,
                 bg='#4CAF50', fg='white').pack(side=tk.LEFT, padx=5)
        tk.Button(controls_frame, text="🔄 تحديث", command=self.load_daily_records,
                 bg='#2196F3', fg='white').pack(side=tk.LEFT, padx=5)
        
        # Daily records table
        table_frame = ttk.LabelFrame(self.daily_tab, text="تقارير يومية", padding=10)
        table_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create treeview
        columns = ('ترقيم', 'قطيع', 'تاريخ', 'وفيات', 'تغذية (كج)', 'مياة (لتر)', 'متوسط الأوزان', 'درجة الحرارة', 'ملاحظات')
        self.daily_tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=15)
        
        # Define headings
        column_widths = {'ترقيم': 50, 'قطيع': 100, 'تاريخ': 100, 'وفيات': 80, 
                        'تغذية (كج)': 80, 'مياة (لتر)': 80, 'متوسط الأوزان': 90, 
                        'درجة الحرارة': 90, 'ملاحظات': 150}
        
        for col in columns:
            self.daily_tree.heading(col, text=col)
            self.daily_tree.column(col, width=column_widths.get(col, 100))
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.daily_tree.yview)
        self.daily_tree.configure(yscrollcommand=scrollbar.set)
        
        self.daily_tree.pack(side=tk.LEFT, fill='both', expand=True)
        scrollbar.pack(side=tk.RIGHT, fill='y')
        
        # Load data
        self.load_daily_records()
    
    def create_expenses_tab(self):
        """Create expenses tab"""
        self.expenses_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.expenses_tab, text="💰 التكاليف")
        
        # Controls frame
        controls_frame = tk.Frame(self.expenses_tab)
        controls_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Button(controls_frame, text="➕ إضافة تكلفة", command=self.add_expense,
                 bg='#4CAF50', fg='white').pack(side=tk.LEFT, padx=5)
        tk.Button(controls_frame, text="🔄 تحديث", command=self.load_expenses_data,
                 bg='#2196F3', fg='white').pack(side=tk.LEFT, padx=5)
        
        # Summary frame
        summary_frame = ttk.LabelFrame(self.expenses_tab, text="ملخص التكلفة", padding=10)
        summary_frame.pack(fill='x', padx=10, pady=5)
        
        summary_text = tk.Frame(summary_frame)
        summary_text.pack(fill='x')
        
        self.total_expenses_label = tk.Label(summary_text, text="أجمالى التكاليف: $0.00", 
                                           font=('Arial', 12, 'bold'), fg='#C62828')
        self.total_expenses_label.pack(side=tk.LEFT, padx=10)
        
        self.total_flock_value_label = tk.Label(summary_text, text="قيمة القطعان: $0.00", 
                                              font=('Arial', 12, 'bold'), fg='#2E7D32')
        self.total_flock_value_label.pack(side=tk.LEFT, padx=10)
        
        # التكاليف table
        table_frame = ttk.LabelFrame(self.expenses_tab, text="كل التكاليف", padding=10)
        table_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create treeview
        columns = ('ترقيم', 'قطيع', 'تاريخ', 'الصنف', 'المبلغ', 'الوصف')
        self.expenses_tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=15)
        
        # Define headings
        column_widths = {'ترقيم': 50, 'قطيع': 100, 'تاريخ': 100, 'الصنف': 100, 
                        'المبلغ': 100, 'الوصف': 200}
        
        for col in columns:
            self.expenses_tree.heading(col, text=col)
            self.expenses_tree.column(col, width=column_widths.get(col, 100))
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.expenses_tree.yview)
        self.expenses_tree.configure(yscrollcommand=scrollbar.set)
        
        self.expenses_tree.pack(side=tk.LEFT, fill='both', expand=True)
        scrollbar.pack(side=tk.RIGHT, fill='y')
        
        # Load data
        self.load_expenses_data()
    
    def create_reports_tab(self):
        """Create reports tab"""
        self.reports_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.reports_tab, text="📊 التقارير")
        
        # Controls frame
        controls_frame = tk.Frame(self.reports_tab)
        controls_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Button(controls_frame, text="🔄 Generate Report", command=self.generate_report,
                 bg='#2196F3', fg='white').pack(side=tk.LEFT, padx=5)
        
        # Report options frame
        options_frame = ttk.LabelFrame(self.reports_tab, text="Report Options", padding=10)
        options_frame.pack(fill='x', padx=10, pady=5)
        
        # قطيع selection
        tk.Label(options_frame, text="إختيار قطيع:", font=('Arial', 10)).grid(row=0, column=0, sticky='w', pady=5)
        self.report_flock_var = tk.StringVar(value="كل القطعان")
        self.report_flock_combo = ttk.Combobox(options_frame, textvariable=self.report_flock_var, width=20)
        self.report_flock_combo.grid(row=0, column=1, sticky='w', pady=5, padx=(10, 0))
        
        # تاريخ range
        tk.Label(options_frame, text="تاريخ :", font=('Arial', 10)).grid(row=0, column=2, sticky='w', pady=5, padx=(20,0))
        
        # Start date
        self.start_date_var = tk.StringVar()
        start_entry = tk.Entry(options_frame, textvariable=self.start_date_var, width=12)
        start_entry.grid(row=0, column=3, sticky='w', pady=5, padx=(10, 0))
        start_entry.insert(0, (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d'))
        
        # End date
        tk.Label(options_frame, text="إلى", font=('Arial', 10)).grid(row=0, column=4, sticky='w', pady=5, padx=(5,0))
        self.end_date_var = tk.StringVar()
        end_entry = tk.Entry(options_frame, textvariable=self.end_date_var, width=12)
        end_entry.grid(row=0, column=5, sticky='w', pady=5, padx=(5, 0))
        end_entry.insert(0, datetime.now().strftime('%Y-%m-%d'))
        
        # Report display area
        report_frame = ttk.LabelFrame(self.reports_tab, text="نتائج التقرير", padding=10)
        report_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Text widget for report
        self.report_text = tk.Text(report_frame, height=20, wrap=tk.WORD, font=('Arial', 10))
        report_scrollbar = ttk.Scrollbar(report_frame, orient="vertical", command=self.report_text.yview)
        self.report_text.configure(yscrollcommand=report_scrollbar.set)
        
        self.report_text.pack(side=tk.LEFT, fill='both', expand=True)
        report_scrollbar.pack(side=tk.RIGHT, fill='y')
        
        # Load flock options
        self.load_report_flocks()
    
    def generate_report(self):
        """Generate comprehensive report based on selected options"""
        try:
            # Clear previous report
            self.report_text.delete(1.0, tk.END)
            
            # Get report parameters
            selected_flock = self.report_flock_var.get()
            start_date = self.start_date_var.get()
            end_date = self.end_date_var.get()
            
            # Validate dates
            try:
                datetime.strptime(start_date, '%Y-%m-%d')
                datetime.strptime(end_date, '%Y-%m-%d')
            except ValueError:
                messagebox.showerror("Error", "Please enter valid dates in YYYY-MM-DD format")
                return
            
            # Extract flock ترقيم if specific flock is selected
            flock_id = None
            if selected_flock != "كل القطعان":
                flock_id = int(selected_flock.split(" - ")[0])
            
            # Generate report header
            self.report_text.insert(tk.END, "🐔 CHICKEN FARM MANAGEMENT REPORT\n")
            self.report_text.insert(tk.END, "=" * 50 + "\n\n")
            
            self.report_text.insert(tk.END, f"Report Period: {start_date} إلى {end_date}\n")
            self.report_text.insert(tk.END, f"قطيع: {selected_flock}\n")
            self.report_text.insert(tk.END, f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n")
            
            # 1. قطيع Summary
            self.report_text.insert(tk.END, "1. FLOCK SUMMARY\n")
            self.report_text.insert(tk.END, "-" * 30 + "\n")
            
            if flock_id:
                # Specific flock report
                self.cursor.execute('''
                    SELECT name, start_date, initial_count, current_count, price_per_bird, status 
                    FROM flocks WHERE id = ?
                ''', (flock_id,))
                flock = self.cursor.fetchone()
                
                if flock:
                    name, start_date_flock, initial, current, price_per_bird, status = flock
                    mortality_rate = ((initial - current) / initial * 100) if initial > 0 else 0
                    flock_value = current * price_per_bird
                    
                    self.report_text.insert(tk.END, f"قطيع الأسم: {name}\n")
                    self.report_text.insert(tk.END, f"تاريخ البداية: {start_date_flock}\n")
                    self.report_text.insert(tk.END, f"عدد البداية : {initial}\n")
                    self.report_text.insert(tk.END, f"العدد الحالى : {current}\n")
                    self.report_text.insert(tk.END, f"سعر الطائر: ${price_per_bird:.2f}\n")
                    self.report_text.insert(tk.END, f"قيمة القطيع: ${flock_value:.2f}\n")
                    self.report_text.insert(tk.END, f"وفيات Rate: {mortality_rate:.1f}%\n")
                    self.report_text.insert(tk.END, f"الحالة: {status}\n\n")
            else:
                # كل flocks summary
                self.cursor.execute('''
                    SELECT name, initial_count, current_count, price_per_bird, status 
                    FROM flocks 
                    ORDER BY start_date DESC
                ''')
                flocks = self.cursor.fetchall()
                
                total_flock_value = 0
                for flock in flocks:
                    name, initial, current, price_per_bird, status = flock
                    mortality_rate = ((initial - current) / initial * 100) if initial > 0 else 0
                    flock_value = current * price_per_bird
                    total_flock_value += flock_value
                    self.report_text.insert(tk.END, f"{name}: {current}/{initial} birds (${price_per_bird:.2f} each) - {mortality_rate:.1f}% loss - ${flock_value:.2f}\n")
                self.report_text.insert(tk.END, f"\nإجمالي قيمة القطعان: ${total_flock_value:.2f}\n\n")
            
            # 2. تقارير يومية Summary
            self.report_text.insert(tk.END, "2. DAILY RECORDS SUMMARY\n")
            self.report_text.insert(tk.END, "-" * 30 + "\n")
            
            # Build query for daily records
            daily_query = '''
                SELECT f.name, SUM(dr.mortality), SUM(dr.feed_consumption), 
                       AVG(dr.average_weight), AVG(dr.temperature), COUNT(dr.id)
                FROM daily_records dr
                JOIN flocks f ON dr.flock_id = f.id
                WHERE dr.record_date BETWEEN ? AND ?
            '''
            daily_params = [start_date, end_date]
            
            if flock_id:
                daily_query += " AND dr.flock_id = ?"
                daily_params.append(flock_id)
            
            daily_query += " GROUP BY f.name ORDER BY f.name"
            
            self.cursor.execute(daily_query, daily_params)
            daily_stats = self.cursor.fetchall()
            
            if daily_stats:
                for stat in daily_stats:
                    name, total_mortality, total_feed, avg_weight, avg_temp, record_count = stat
                    self.report_text.insert(tk.END, f"{name}:\n")
                    self.report_text.insert(tk.END, f"  • Total وفيات: {total_mortality or 0} birds\n")
                    self.report_text.insert(tk.END, f"  • Total Feed: {total_feed or 0:.1f} kg\n")
                    self.report_text.insert(tk.END, f"  • متوسط الأوزان: {avg_weight or 0:.2f} kg\n")
                    self.report_text.insert(tk.END, f"  • متوسط الحرارة: {avg_temp or 0:.1f}°C\n")
                    self.report_text.insert(tk.END, f"  • Records: {record_count} days\n")
            else:
                self.report_text.insert(tk.END, "No daily records found for the selected period.\n")
            self.report_text.insert(tk.END, "\n")
            
            # 3. التكاليف Summary
            self.report_text.insert(tk.END, "3. EXPENSES SUMMARY\n")
            self.report_text.insert(tk.END, "-" * 30 + "\n")
            
            # Build query for expenses
            expense_query = '''
                SELECT category, SUM(amount), COUNT(*)
                FROM expenses
                WHERE expense_date BETWEEN ? AND ?
            '''
            expense_params = [start_date, end_date]
            
            if flock_id:
                expense_query += " AND flock_id = ?"
                expense_params.append(flock_id)
            
            expense_query += " GROUP BY category ORDER BY SUM(amount) DESC"
            
            self.cursor.execute(expense_query, expense_params)
            expense_stats = self.cursor.fetchall()
            
            total_expenses = 0
            if expense_stats:
                for stat in expense_stats:
                    category, amount, count = stat
                    total_expenses += amount
                    self.report_text.insert(tk.END, f"{category}: ${amount:.2f} ({count} records)\n")
                
                self.report_text.insert(tk.END, f"\nTotal التكاليف: ${total_expenses:.2f}\n")
                
                # Calculate cost per bird if we have flock data
                if flock_id:
                    self.cursor.execute('SELECT current_count FROM flocks WHERE id = ?', (flock_id,))
                    current_count = self.cursor.fetchone()[0]
                    if current_count > 0:
                        cost_per_bird = total_expenses / current_count
                        self.report_text.insert(tk.END, f"Cost per Bird: ${cost_per_bird:.2f}\n")
            else:
                self.report_text.insert(tk.END, "No expenses found for the selected period.\n")
            self.report_text.insert(tk.END, "\n")
            
            # 4. Performance Metrics
            self.report_text.insert(tk.END, "4. PERFORMANCE METRICS\n")
            self.report_text.insert(tk.END, "-" * 30 + "\n")
            
            if daily_stats and total_expenses > 0:
                total_feed = sum(stat[2] or 0 for stat in daily_stats)
                total_mortality = sum(stat[1] or 0 for stat in daily_stats)
                total_birds_start = sum(stat[1] for stat in flocks) if not flock_id else initial
                
                if total_feed > 0 and total_birds_start > 0:
                    avg_feed_per_bird = total_feed / total_birds_start
                    self.report_text.insert(tk.END, f"Average Feed per Bird: {avg_feed_per_bird:.2f} kg\n")
                
                if total_mortality > 0:
                    self.report_text.insert(tk.END, f"Total وفيات: {total_mortality} birds\n")
                
                # Temperature analysis
                avg_temperature = sum(stat[4] or 0 for stat in daily_stats) / len(daily_stats) if daily_stats else 0
                self.report_text.insert(tk.END, f"Average Temperature: {avg_temperature:.1f}°C\n")
                if avg_temperature > 28:
                    self.report_text.insert(tk.END, "⚠️ High temperature detected. Consider improving ventilation.\n")
                elif avg_temperature < 20:
                    self.report_text.insert(tk.END, "⚠️ Low temperature detected. Consider improving heating.\n")
            
            self.report_text.insert(tk.END, "\n" + "=" * 50 + "\n")
            self.report_text.insert(tk.END, "END OF REPORT\n")
            
            # Scroll to top
            self.report_text.see(1.0)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed إلى generate report: {str(e)}")
    
    def load_dashboard_data(self):
        """Load data for dashboard"""
        try:
            # Total flocks
            self.cursor.execute("SELECT COUNT(*) FROM flocks")
            total_flocks = self.cursor.fetchone()[0]
            self.total_flocks_label.config(text=str(total_flocks))
            
            # Active flocks
            self.cursor.execute("SELECT COUNT(*) FROM flocks WHERE status = 'active'")
            active_flocks = self.cursor.fetchone()[0]
            self.active_flocks_label.config(text=str(active_flocks))
            
            # اليوم's mortality
            today = datetime.now().strftime('%Y-%m-%d')
            self.cursor.execute("SELECT SUM(mortality) FROM daily_records WHERE record_date = ?", (today,))
            mortality = self.cursor.fetchone()[0] or 0
            self.mortality_label.config(text=str(mortality))
            
            # Total expenses
            self.cursor.execute("SELECT SUM(amount) FROM expenses")
            expenses = self.cursor.fetchone()[0] or 0
            self.expenses_label.config(text=f"${expenses:,.2f}")
            
            # Total flock value
            self.cursor.execute("SELECT SUM(current_count * price_per_bird) FROM flocks WHERE status = 'active'")
            flock_value = self.cursor.fetchone()[0] or 0
            self.flock_value_label.config(text=f"${flock_value:,.2f}")
            
            # Average temperature today
            self.cursor.execute("SELECT AVG(temperature) FROM daily_records WHERE record_date = ?", (today,))
            avg_temp = self.cursor.fetchone()[0] or 0
            self.temperature_label.config(text=f"{avg_temp:.1f}°C")
            
            # Recent activity
            self.load_recent_activity()
            
        except Exception as e:
            self.show_error(f"Error loading dashboard data: {str(e)}")
    
    def load_flocks_data(self):
        """Load flocks data into treeview"""
        try:
            # Clear existing data
            for item in self.flocks_tree.get_children():
                self.flocks_tree.delete(item)
            
            # Fetch flocks data
            self.cursor.execute('''
                SELECT id, name, start_date, initial_count, current_count, 
                       price_per_bird, status 
                FROM flocks 
                ORDER BY start_date DESC
            ''')
            
            flocks = self.cursor.fetchall()
            
            # Insert data into treeview
            for flock in flocks:
                id, name, start_date, initial_count, current_count, price_per_bird, status = flock
                flock_value = current_count * price_per_bird
                formatted_flock = (
                    id,
                    name,
                    start_date,
                    initial_count,
                    current_count,
                    f"${price_per_bird:.2f}",
                    f"${flock_value:.2f}",
                    status
                )
                self.flocks_tree.insert('', 'end', values=formatted_flock)
                
        except Exception as e:
            self.show_error(f"Error loading flocks data: {str(e)}")
    
    def load_daily_records(self):
        """Load daily records into treeview"""
        try:
            # Clear existing data
            for item in self.daily_tree.get_children():
                self.daily_tree.delete(item)
            
            # Fetch daily records with flock names
            self.cursor.execute('''
                SELECT dr.id, f.name, dr.record_date, dr.mortality, dr.feed_consumption, 
                       dr.water_consumption, dr.average_weight, dr.temperature, dr.notes
                FROM daily_records dr
                JOIN flocks f ON dr.flock_id = f.id
                ORDER BY dr.record_date DESC, dr.id DESC
            ''')
            
            records = self.cursor.fetchall()
            
            # Insert data into treeview
            for record in records:
                # Format the data for display
                formatted_record = (
                    record[0],  # ترقيم
                    record[1],  # قطيع name
                    record[2],  # تاريخ
                    record[3],  # وفيات
                    f"{record[4] or 0:.1f}",  # Feed
                    f"{record[5] or 0:.1f}",  # Water
                    f"{record[6] or 0:.2f}" if record[6] else "N/A",  # متوسط الأوزان
                    f"{record[7] or 0:.1f}°C" if record[7] else "N/A",  # درجة الحرارة
                    record[8] or ""  # ملاحظات
                )
                self.daily_tree.insert('', 'end', values=formatted_record)
                
        except Exception as e:
            self.show_error(f"Error loading daily records: {str(e)}")
    
    def load_expenses_data(self):
        """Load expenses data into treeview"""
        try:
            # Clear existing data
            for item in self.expenses_tree.get_children():
                self.expenses_tree.delete(item)
            
            # Fetch expenses with flock names
            self.cursor.execute('''
                SELECT e.id, f.name, e.expense_date, e.category, e.amount, e.description
                FROM expenses e
                JOIN flocks f ON e.flock_id = f.id
                ORDER BY e.expense_date DESC, e.id DESC
            ''')
            
            expenses = self.cursor.fetchall()
            
            # Insert data into treeview
            for expense in expenses:
                formatted_expense = (
                    expense[0],  # ترقيم
                    expense[1],  # قطيع name
                    expense[2],  # تاريخ
                    expense[3],  # الصنف
                    f"${expense[4]:.2f}",  # المبلغ
                    expense[5] or ""  # الوصف
                )
                self.expenses_tree.insert('', 'end', values=formatted_expense)
            
            # Update total expenses
            self.cursor.execute("SELECT SUM(amount) FROM expenses")
            total_expenses = self.cursor.fetchone()[0] or 0
            self.total_expenses_label.config(text=f"أجمالى التكاليف: ${total_expenses:,.2f}")
            
            # Update total flock value
            self.cursor.execute("SELECT SUM(current_count * price_per_bird) FROM flocks WHERE status = 'active'")
            total_flock_value = self.cursor.fetchone()[0] or 0
            self.total_flock_value_label.config(text=f"قيمة القطعان: ${total_flock_value:,.2f}")
                
        except Exception as e:
            self.show_error(f"Error loading expenses data: {str(e)}")
    
    def load_recent_activity(self):
        """Load recent activity into dashboard"""
        try:
            self.activity_text.delete(1.0, tk.END)
            
            # Get recent daily records
            self.cursor.execute('''
                SELECT f.name, dr.record_date, dr.mortality, dr.feed_consumption, dr.temperature
                FROM daily_records dr
                JOIN flocks f ON dr.flock_id = f.id
                ORDER BY dr.record_date DESC, dr.id DESC
                LIMIT 10
            ''')
            
            records = self.cursor.fetchall()
            
            for record in records:
                flock_name, date, mortality, feed, temp = record
                self.activity_text.insert(tk.END, 
                    f"• {date} - {flock_name}: {mortality} وفيات, {feed}kg تغذية, {temp}°C\n")
            
            # Get recent expenses
            self.cursor.execute('''
                SELECT f.name, e.expense_date, e.amount, e.category
                FROM expenses e
                JOIN flocks f ON e.flock_id = f.id
                ORDER BY e.expense_date DESC, e.id DESC
                LIMIT 5
            ''')
            
            expenses = self.cursor.fetchall()
            
            for expense in expenses:
                flock_name, date, amount, category = expense
                self.activity_text.insert(tk.END, 
                    f"• {date} - {flock_name}: ${amount:.2f} for {category}\n")
            
        except Exception as e:
            self.activity_text.insert(tk.END, f"Error loading activity: {str(e)}")
    
    def load_report_flocks(self):
        """Load flock options for reports"""
        try:
            self.cursor.execute("SELECT id, name FROM flocks WHERE status = 'active'")
            flocks = self.cursor.fetchall()
            
            flock_options = ["كل القطعان"]
            for flock in flocks:
                flock_options.append(f"{flock[0]} - {flock[1]}")
            
            self.report_flock_combo['values'] = flock_options
            
        except Exception as e:
            self.show_error(f"Error loading flock options: {str(e)}")
    
    def add_new_flock(self):
        """Open dialog to add new flock"""
        # Create a new top-level window
        add_window = tk.Toplevel(self.root)
        add_window.title("إضافة قطيع جديد")
        add_window.geometry("400x400")
        add_window.configure(bg='#f0f0f0')
        add_window.transient(self.root)
        add_window.grab_set()
        
        # Center the window
        add_window.update_idletasks()
        x = (add_window.winfo_screenwidth() // 2) - (400 // 2)
        y = (add_window.winfo_screenheight() // 2) - (400 // 2)
        add_window.geometry(f'400x400+{x}+{y}')
        
        # Main frame
        main_frame = tk.Frame(add_window, bg='#f0f0f0', padx=20, pady=20)
        main_frame.pack(fill='both', expand=True)
        
        # Title
        title_label = tk.Label(main_frame, text="إضافة قطيع جديد", 
                              font=('Arial', 16, 'bold'), bg='#f0f0f0')
        title_label.pack(pady=(0, 20))
        
        # Form frame
        form_frame = tk.Frame(main_frame, bg='#f0f0f0')
        form_frame.pack(fill='x')
        
        # قطيع الأسم
        tk.Label(form_frame, text="قطيع الأسم:*", bg='#f0f0f0', 
                font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky='w', pady=5)
        name_entry = tk.Entry(form_frame, width=30, font=('Arial', 10))
        name_entry.grid(row=0, column=1, sticky='ew', pady=5, padx=(10, 0))
        
        # السلالة (Optional)
        tk.Label(form_frame, text="السلالة:", bg='#f0f0f0', 
                font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky='w', pady=5)
        breed_combobox = ttk.Combobox(form_frame, width=27, font=('Arial', 10),
                                     values=["دجاج لاحم", "بياض", "بط", "وز", "أخرى"])
        breed_combobox.grid(row=1, column=1, sticky='ew', pady=5, padx=(10, 0))
        breed_combobox.set("دجاج لاحم")
        
        # تاريخ البداية
        tk.Label(form_frame, text="تاريخ البداية:*", bg='#f0f0f0', 
                font=('Arial', 10, 'bold')).grid(row=2, column=0, sticky='w', pady=5)
        date_frame = tk.Frame(form_frame, bg='#f0f0f0')
        date_frame.grid(row=2, column=1, sticky='ew', pady=5, padx=(10, 0))
        
        today = datetime.now().strftime('%Y-%m-%d')
        date_entry = tk.Entry(date_frame, width=15, font=('Arial', 10))
        date_entry.pack(side=tk.LEFT)
        date_entry.insert(0, today)
        
        tk.Button(date_frame, text="اليوم", command=lambda: date_entry.delete(0, tk.END) or date_entry.insert(0, today),
                 bg='#E0E0E0', font=('Arial', 8)).pack(side=tk.LEFT, padx=(5, 0))
        
        # عدد البداية 
        tk.Label(form_frame, text="عدد البداية :*", bg='#f0f0f0', 
                font=('Arial', 10, 'bold')).grid(row=3, column=0, sticky='w', pady=5)
        count_entry = tk.Entry(form_frame, width=30, font=('Arial', 10))
        count_entry.grid(row=3, column=1, sticky='ew', pady=5, padx=(10, 0))
        count_entry.insert(0, "100")
        
        # سعر الطائر
        tk.Label(form_frame, text="سعر الطائر ($):*", bg='#f0f0f0', 
                font=('Arial', 10, 'bold')).grid(row=4, column=0, sticky='w', pady=5)
        price_entry = tk.Entry(form_frame, width=30, font=('Arial', 10))
        price_entry.grid(row=4, column=1, sticky='ew', pady=5, padx=(10, 0))
        price_entry.insert(0, "5.00")
        
        # Configure grid weights
        form_frame.columnconfigure(1, weight=1)
        
        # Button frame
        button_frame = tk.Frame(main_frame, bg='#f0f0f0')
        button_frame.pack(fill='x', pady=(20, 0))
        
        def save_flock():
            """حفظ the new flock to database"""
            try:
                name = name_entry.get().strip()
                breed = breed_combobox.get().strip()
                start_date = date_entry.get().strip()
                initial_count = count_entry.get().strip()
                price_per_bird = price_entry.get().strip()
                
                if not name:
                    messagebox.showerror("Error", "Please enter a flock name")
                    return
                
                if not start_date:
                    messagebox.showerror("Error", "Please enter a start date")
                    return
                
                try:
                    initial_count = int(initial_count)
                    if initial_count <= 0:
                        messagebox.showerror("Error", "عدد البداية count must be greater than 0")
                        return
                except ValueError:
                    messagebox.showerror("Error", "عدد البداية count must be a valid number")
                    return
                
                try:
                    price_per_bird = float(price_per_bird)
                    if price_per_bird < 0:
                        messagebox.showerror("Error", "سعر الطائر must be 0 or greater")
                        return
                except ValueError:
                    messagebox.showerror("Error", "سعر الطائر must be a valid number")
                    return
                
                # Insert into database
                try:
                    self.cursor.execute('''
                        INSERT INTO flocks (name, breed, start_date, initial_count, current_count, price_per_bird)
                        VALUES (?, ?, ?, ?, ?, ?)
                    ''', (name, breed, start_date, initial_count, initial_count, price_per_bird))
                except sqlite3.OperationalError:
                    self.cursor.execute('''
                        INSERT INTO flocks (name, start_date, initial_count, current_count, price_per_bird)
                        VALUES (?, ?, ?, ?, ?)
                    ''', (name, start_date, initial_count, initial_count, price_per_bird))
                
                self.conn.commit()
                
                messagebox.showinfo("Success", f"قطيع '{name}' added successfully!\nسعر الطائر: ${price_per_bird:.2f}")
                self.load_dashboard_data()
                self.load_flocks_data()
                self.load_report_flocks()
                add_window.destroy()
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed إلى add flock: {str(e)}")
        
        def cancel():
            add_window.destroy()
        
        tk.Button(button_frame, text="حفظ قطيع", command=save_flock,
                 bg='#4CAF50', fg='white', font=('Arial', 10, 'bold'),
                 width=12).pack(side=tk.RIGHT, padx=(10, 0))
        tk.Button(button_frame, text="إلغاء", command=cancel,
                 bg='#f44336', fg='white', font=('Arial', 10),
                 width=10).pack(side=tk.RIGHT)
        
        name_entry.focus()
    
    def record_daily_data(self):
        """Open dialog to record daily data"""
        # Check if there are active flocks
        self.cursor.execute("SELECT COUNT(*) FROM flocks WHERE status = 'active'")
        if self.cursor.fetchone()[0] == 0:
            messagebox.showwarning("Warning", "No active flocks found. Please add a flock first.")
            return
        
        # Create a new top-level window
        daily_window = tk.Toplevel(self.root)
        daily_window.title("تسجيل البيانات اليومية")
        daily_window.geometry("500x450")
        daily_window.configure(bg='#f0f0f0')
        daily_window.transient(self.root)
        daily_window.grab_set()
        
        # Center the window
        daily_window.update_idletasks()
        x = (daily_window.winfo_screenwidth() // 2) - (500 // 2)
        y = (daily_window.winfo_screenheight() // 2) - (450 // 2)
        daily_window.geometry(f'500x450+{x}+{y}')
        
        # Main frame
        main_frame = tk.Frame(daily_window, bg='#f0f0f0', padx=20, pady=20)
        main_frame.pack(fill='both', expand=True)
        
        # Title
        title_label = tk.Label(main_frame, text="تسجيل البيانات اليومية", 
                              font=('Arial', 16, 'bold'), bg='#f0f0f0')
        title_label.pack(pady=(0, 20))
        
        # Form frame
        form_frame = tk.Frame(main_frame, bg='#f0f0f0')
        form_frame.pack(fill='x')
        
        # قطيع selection
        tk.Label(form_frame, text="إختيار قطيع:*", bg='#f0f0f0', 
                font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky='w', pady=5)
        
        self.cursor.execute("SELECT id, name FROM flocks WHERE status = 'active'")
        flocks = self.cursor.fetchall()
        flock_options = [f"{flock[0]} - {flock[1]}" for flock in flocks]
        
        flock_combo = ttk.Combobox(form_frame, values=flock_options, width=30, font=('Arial', 10))
        flock_combo.grid(row=0, column=1, sticky='ew', pady=5, padx=(10, 0))
        if flock_options:
            flock_combo.set(flock_options[0])
        
        # تاريخ
        tk.Label(form_frame, text="تاريخ:*", bg='#f0f0f0', 
                font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky='w', pady=5)
        
        date_frame = tk.Frame(form_frame, bg='#f0f0f0')
        date_frame.grid(row=1, column=1, sticky='ew', pady=5, padx=(10, 0))
        
        today = datetime.now().strftime('%Y-%m-%d')
        date_entry = tk.Entry(date_frame, width=15, font=('Arial', 10))
        date_entry.pack(side=tk.LEFT)
        date_entry.insert(0, today)
        
        tk.Button(date_frame, text="اليوم", command=lambda: date_entry.delete(0, tk.END) or date_entry.insert(0, today),
                 bg='#E0E0E0', font=('Arial', 8)).pack(side=tk.LEFT, padx=(5, 0))
        
        # وفيات
        tk.Label(form_frame, text="وفيات:", bg='#f0f0f0', 
                font=('Arial', 10, 'bold')).grid(row=2, column=0, sticky='w', pady=5)
        mortality_entry = tk.Entry(form_frame, width=30, font=('Arial', 10))
        mortality_entry.grid(row=2, column=1, sticky='ew', pady=5, padx=(10, 0))
        mortality_entry.insert(0, "0")
        
        # Feed Consumption
        tk.Label(form_frame, text="تغذية (كج):", bg='#f0f0f0', 
                font=('Arial', 10, 'bold')).grid(row=3, column=0, sticky='w', pady=5)
        feed_entry = tk.Entry(form_frame, width=30, font=('Arial', 10))
        feed_entry.grid(row=3, column=1, sticky='ew', pady=5, padx=(10, 0))
        feed_entry.insert(0, "0")
        
        # Water Consumption
        tk.Label(form_frame, text="مياة (لتر):", bg='#f0f0f0', 
                font=('Arial', 10, 'bold')).grid(row=4, column=0, sticky='w', pady=5)
        water_entry = tk.Entry(form_frame, width=30, font=('Arial', 10))
        water_entry.grid(row=4, column=1, sticky='ew', pady=5, padx=(10, 0))
        water_entry.insert(0, "0")
        
        # Average Weight
        tk.Label(form_frame, text="متوسط الأوزان (kg):", bg='#f0f0f0', 
                font=('Arial', 10, 'bold')).grid(row=5, column=0, sticky='w', pady=5)
        weight_entry = tk.Entry(form_frame, width=30, font=('Arial', 10))
        weight_entry.grid(row=5, column=1, sticky='ew', pady=5, padx=(10, 0))
        
        # Temperature
        tk.Label(form_frame, text="درجة الحرارة (°C):", bg='#f0f0f0', 
                font=('Arial', 10, 'bold')).grid(row=6, column=0, sticky='w', pady=5)
        temp_entry = tk.Entry(form_frame, width=30, font=('Arial', 10))
        temp_entry.grid(row=6, column=1, sticky='ew', pady=5, padx=(10, 0))
        temp_entry.insert(0, "25.0")
        
        # ملاحظات
        tk.Label(form_frame, text="ملاحظات:", bg='#f0f0f0', 
                font=('Arial', 10, 'bold')).grid(row=7, column=0, sticky='w', pady=5)
        notes_entry = tk.Entry(form_frame, width=30, font=('Arial', 10))
        notes_entry.grid(row=7, column=1, sticky='ew', pady=5, padx=(10, 0))
        
        # Configure grid weights
        form_frame.columnconfigure(1, weight=1)
        
        # Button frame
        button_frame = tk.Frame(main_frame, bg='#f0f0f0')
        button_frame.pack(fill='x', pady=(20, 0))
        
        def save_daily_record():
            """حفظ the daily record to database"""
            try:
                # Get values from form
                flock_selection = flock_combo.get()
                date = date_entry.get().strip()
                mortality = mortality_entry.get().strip()
                feed = feed_entry.get().strip()
                water = water_entry.get().strip()
                weight = weight_entry.get().strip()
                temperature = temp_entry.get().strip()
                notes = notes_entry.get().strip()
                
                # Validation
                if not flock_selection:
                    messagebox.showerror("Error", "Please select a flock")
                    return
                
                if not date:
                    messagebox.showerror("Error", "Please enter a date")
                    return
                
                # Extract flock ترقيم
                flock_id = int(flock_selection.split(" - ")[0])
                
                # Convert numeric values
                try:
                    mortality = int(mortality) if mortality else 0
                    feed = float(feed) if feed else 0
                    water = float(water) if water else 0
                    weight = float(weight) if weight else None
                    temperature = float(temperature) if temperature else None
                except ValueError:
                    messagebox.showerror("Error", "Please enter valid numbers for all fields")
                    return
                
                # Insert into database
                self.cursor.execute('''
                    INSERT INTO daily_records (flock_id, record_date, mortality, feed_consumption, 
                                             water_consumption, average_weight, temperature, notes)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ''', (flock_id, date, mortality, feed, water, weight, temperature, notes))
                
                # Update flock current count
                self.cursor.execute('SELECT current_count FROM flocks WHERE id = ?', (flock_id,))
                current_count = self.cursor.fetchone()[0]
                new_count = current_count - mortality
                self.cursor.execute('UPDATE flocks SET current_count = ? WHERE id = ?', (new_count, flock_id))
                
                self.conn.commit()
                
                messagebox.showinfo("Success", "Daily record added successfully!")
                self.load_dashboard_data()
                self.load_daily_records()
                daily_window.destroy()
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to add daily record: {str(e)}")
        
        def cancel():
            daily_window.destroy()
        
        tk.Button(button_frame, text="حفظ Record", command=save_daily_record,
                 bg='#4CAF50', fg='white', font=('Arial', 10, 'bold'),
                 width=12).pack(side=tk.RIGHT, padx=(10, 0))
        tk.Button(button_frame, text="إلغاء", command=cancel,
                 bg='#f44336', fg='white', font=('Arial', 10),
                 width=10).pack(side=tk.RIGHT)
        
        flock_combo.focus()
    
    def add_expense(self):
        """Open dialog to add expense"""
        # Check if there are active flocks
        self.cursor.execute("SELECT COUNT(*) FROM flocks WHERE status = 'active'")
        if self.cursor.fetchone()[0] == 0:
            messagebox.showwarning("Warning", "No active flocks found. Please add a flock first.")
            return
        
        # Create a new top-level window
        expense_window = tk.Toplevel(self.root)
        expense_window.title("إضافة تكلفة")
        expense_window.geometry("500x350")
        expense_window.configure(bg='#f0f0f0')
        expense_window.transient(self.root)
        expense_window.grab_set()
        
        # Center the window
        expense_window.update_idletasks()
        x = (expense_window.winfo_screenwidth() // 2) - (500 // 2)
        y = (expense_window.winfo_screenheight() // 2) - (350 // 2)
        expense_window.geometry(f'500x350+{x}+{y}')
        
        # Main frame
        main_frame = tk.Frame(expense_window, bg='#f0f0f0', padx=20, pady=20)
        main_frame.pack(fill='both', expand=True)
        
        # Title
        title_label = tk.Label(main_frame, text="إضافة تكلفة", 
                              font=('Arial', 16, 'bold'), bg='#f0f0f0')
        title_label.pack(pady=(0, 20))
        
        # Form frame
        form_frame = tk.Frame(main_frame, bg='#f0f0f0')
        form_frame.pack(fill='x')
        
        # قطيع selection
        tk.Label(form_frame, text="إختيار قطيع:*", bg='#f0f0f0', 
                font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky='w', pady=5)
        
        self.cursor.execute("SELECT id, name FROM flocks WHERE status = 'active'")
        flocks = self.cursor.fetchall()
        flock_options = [f"{flock[0]} - {flock[1]}" for flock in flocks]
        
        flock_combo = ttk.Combobox(form_frame, values=flock_options, width=30, font=('Arial', 10))
        flock_combo.grid(row=0, column=1, sticky='ew', pady=5, padx=(10, 0))
        if flock_options:
            flock_combo.set(flock_options[0])
        
        # تاريخ
        tk.Label(form_frame, text="تاريخ:*", bg='#f0f0f0', 
                font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky='w', pady=5)
        
        date_frame = tk.Frame(form_frame, bg='#f0f0f0')
        date_frame.grid(row=1, column=1, sticky='ew', pady=5, padx=(10, 0))
        
        today = datetime.now().strftime('%Y-%m-%d')
        date_entry = tk.Entry(date_frame, width=15, font=('Arial', 10))
        date_entry.pack(side=tk.LEFT)
        date_entry.insert(0, today)
        
        tk.Button(date_frame, text="اليوم", command=lambda: date_entry.delete(0, tk.END) or date_entry.insert(0, today),
                 bg='#E0E0E0', font=('Arial', 8)).pack(side=tk.LEFT, padx=(5, 0))
        
        # الصنف
        tk.Label(form_frame, text="الصنف:*", bg='#f0f0f0', 
                font=('Arial', 10, 'bold')).grid(row=2, column=0, sticky='w', pady=5)
        category_combo = ttk.Combobox(form_frame, width=27, font=('Arial', 10),
                                     values=["Feed", "Medicine", "Equipment", "Labor", "Utilities", "Other"])
        category_combo.grid(row=2, column=1, sticky='ew', pady=5, padx=(10, 0))
        category_combo.set("Feed")
        
        # المبلغ
        tk.Label(form_frame, text="المبلغ ($):*", bg='#f0f0f0', 
                font=('Arial', 10, 'bold')).grid(row=3, column=0, sticky='w', pady=5)
        amount_entry = tk.Entry(form_frame, width=30, font=('Arial', 10))
        amount_entry.grid(row=3, column=1, sticky='ew', pady=5, padx=(10, 0))
        
        # الوصف
        tk.Label(form_frame, text="الوصف:", bg='#f0f0f0', 
                font=('Arial', 10, 'bold')).grid(row=4, column=0, sticky='w', pady=5)
        desc_entry = tk.Entry(form_frame, width=30, font=('Arial', 10))
        desc_entry.grid(row=4, column=1, sticky='ew', pady=5, padx=(10, 0))
        
        # Configure grid weights
        form_frame.columnconfigure(1, weight=1)
        
        # Button frame
        button_frame = tk.Frame(main_frame, bg='#f0f0f0')
        button_frame.pack(fill='x', pady=(20, 0))
        
        def save_expense():
            """حفظ the expense to database"""
            try:
                # Get values from form
                flock_selection = flock_combo.get()
                date = date_entry.get().strip()
                category = category_combo.get().strip()
                amount = amount_entry.get().strip()
                description = desc_entry.get().strip()
                
                # Validation
                if not flock_selection:
                    messagebox.showerror("Error", "Please select a flock")
                    return
                
                if not date:
                    messagebox.showerror("Error", "Please enter a date")
                    return
                
                if not category:
                    messagebox.showerror("Error", "Please select a category")
                    return
                
                if not amount:
                    messagebox.showerror("Error", "Please enter an amount")
                    return
                
                # Extract flock ترقيم and convert amount
                flock_id = int(flock_selection.split(" - ")[0])
                
                try:
                    amount = float(amount)
                    if amount <= 0:
                        messagebox.showerror("Error", "المبلغ must be greater than 0")
                        return
                except ValueError:
                    messagebox.showerror("Error", "Please enter a valid amount")
                    return
                
                # Insert into database
                self.cursor.execute('''
                    INSERT INTO expenses (flock_id, expense_date, category, amount, description)
                    VALUES (?, ?, ?, ?, ?)
                ''', (flock_id, date, category, amount, description))
                
                self.conn.commit()
                
                messagebox.showinfo("Success", "Expense added successfully!")
                self.load_dashboard_data()
                self.load_expenses_data()
                expense_window.destroy()
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to add expense: {str(e)}")
        
        def cancel():
            expense_window.destroy()
        
        tk.Button(button_frame, text="حفظ Expense", command=save_expense,
                 bg='#4CAF50', fg='white', font=('Arial', 10, 'bold'),
                 width=12).pack(side=tk.RIGHT, padx=(10, 0))
        tk.Button(button_frame, text="إلغاء", command=cancel,
                 bg='#f44336', fg='white', font=('Arial', 10),
                 width=10).pack(side=tk.RIGHT)
        
        category_combo.focus()
    
    def show_error(self, message):
        """Show error message"""
        messagebox.showerror("Error", message)
    
    def __del__(self):
        """Close database connection when object is destroyed"""
        if hasattr(self, 'conn'):
            self.conn.close()

def main():
    """Main function to run the application"""
    root = tk.Tk()
    login_screen = LoginScreen(root)
    root.mainloop()

if __name__ == "__main__":
    main()