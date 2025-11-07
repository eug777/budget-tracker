
# main.py - Modern Budget Tracker 2025
import sqlite3
from datetime import datetime, timedelta
import os

class ModernBudgetTracker:
    def __init__(self, db_name="modern_budget.db"):
        self.db_name = db_name
        self.currency = "MDL"
        self.init_database()
    
    def init_database(self):
        """Initialize database with modern categories for 2025"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        # Modern categories table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                icon TEXT NOT NULL,
                color TEXT DEFAULT '#6366F1',
                monthly_budget REAL DEFAULT 0,
                created_date TEXT NOT NULL,
                is_active BOOLEAN DEFAULT 1
            )
        ''')
        
        # Expenses table with modern fields
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category_id INTEGER NOT NULL,
                amount REAL NOT NULL,
                description TEXT,
                payment_method TEXT DEFAULT 'cash',
                priority TEXT DEFAULT 'normal',
                date TEXT NOT NULL,
                created_date TEXT NOT NULL,
                FOREIGN KEY (category_id) REFERENCES categories(id)
            )
        ''')
        
        # Budget goals table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS budget_goals (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                target_amount REAL NOT NULL,
                current_amount REAL DEFAULT 0,
                deadline TEXT,
                created_date TEXT NOT NULL
            )
        ''')
        
        # Modern categories for late 2025 (updated prices)
        modern_categories = [
            ('🍔 Food & Dining', '🍔', '#EF4444', 8000),
            ('🏠 Housing & Rent', '🏠', '#8B5CF6', 6000),
            ('🚗 Transportation', '🚗', '#06B6D4', 3000),
            ('⚡ Utilities', '⚡', '#10B981', 3500),
            ('🏥 Healthcare', '🏥', '#EC4899', 2000),
            ('🎓 Education', '🎓', '#F59E0B', 2500),
            ('🎬 Entertainment', '🎬', '#84CC16', 1800),
            ('👗 Shopping', '👗', '#F97316', 2200),
            ('📱 Technology', '📱', '#6366F1', 1500),
            ('✈️ Travel', '✈️', '#14B8A6', 4000),
            ('💼 Investments', '💼', '#84CC16', 5000),
            ('🎁 Gifts & Donations', '🎁', '#EC4899', 1000)
        ]
        
        for name, icon, color, budget in modern_categories:
            cursor.execute('''
                INSERT OR IGNORE INTO categories (name, icon, color, monthly_budget, created_date)
                VALUES (?, ?, ?, ?, ?)
            ''', (name, icon, color, budget, datetime.now().isoformat()))
        
        conn.commit()
        conn.close()
    
    def execute_query(self, query, params=()):
        """Execute SQL query and return results"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute(query, params)
        result = cursor.fetchall()
        conn.commit()
        conn.close()
        return result
    
    def clear_screen(self):
        """Clear terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self, title):
        """Print modern header"""
        print("\n" + "✨" * 25)
        print(f"🎯 {title}")
        print("✨" * 25)
    
    def print_success(self, message):
        """Print success message"""
        print(f"✅ {message}")
    
    def print_error(self, message):
        """Print error message"""
        print(f"❌ {message}")
    
    def print_warning(self, message):
        """Print warning message"""
        print(f"⚠️  {message}")
    
    def show_dashboard(self):
        """Modern dashboard with overview"""
        self.clear_screen()
        self.print_header("FINANCIAL DASHBOARD 2025")
        
        # Current month stats
        current_month = datetime.now().strftime('%Y-%m')
        monthly_data = self.execute_query('''
            SELECT 
                SUM(c.monthly_budget) as total_budget,
                COALESCE(SUM(e.amount), 0) as total_spent
            FROM categories c
            LEFT JOIN expenses e ON c.id = e.category_id AND strftime('%Y-%m', e.date) = ?
            WHERE c.is_active = 1
        ''', (current_month,))
        
        total_budget, total_spent = monthly_data[0]
        remaining = total_budget - total_spent
        
        # Progress bar for monthly budget
        progress = min((total_spent / total_budget) * 100, 100) if total_budget > 0 else 0
        progress_bar = "█" * int(progress / 5) + "░" * (20 - int(progress / 5))
        
        print(f"\n📅 {datetime.now().strftime('%B %Y')}")
        print(f"💰 Monthly Budget: {total_budget:,.0f} {self.currency}")
        print(f"💸 Spent: {total_spent:,.0f} {self.currency}")
        print(f"🎯 Remaining: {remaining:,.0f} {self.currency}")
        print(f"\n📊 Progress: [{progress_bar}] {progress:.1f}%")
        
        # Quick stats
        today_expenses = self.execute_query('''
            SELECT SUM(amount) FROM expenses 
            WHERE date(date) = date('now')
        ''')[0][0] or 0
        
        weekly_expenses = self.execute_query('''
            SELECT SUM(amount) FROM expenses 
            WHERE date >= date('now', '-7 days')
        ''')[0][0] or 0
        
        print(f"\n🚀 Today: {today_expenses:,.0f} {self.currency}")
        print(f"📈 Last 7 days: {weekly_expenses:,.0f} {self.currency}")
        
        # Top spending categories
        print(f"\n🔥 TOP SPENDING CATEGORIES:")
        top_categories = self.execute_query('''
            SELECT c.name, SUM(e.amount) as spent
            FROM categories c
            JOIN expenses e ON c.id = e.category_id AND strftime('%Y-%m', e.date) = ?
            GROUP BY c.id
            ORDER BY spent DESC
            LIMIT 3
        ''', (current_month,))
        
        for name, spent in top_categories:
            print(f"   {name}: {spent:,.0f} {self.currency}")
    
    def show_categories(self):
        """Modern category view"""
        self.clear_screen()
        self.print_header("CATEGORIES OVERVIEW")
        
        categories = self.execute_query('''
            SELECT c.id, c.name, c.icon, c.monthly_budget, 
                   COALESCE(SUM(e.amount), 0) as spent,
                   (c.monthly_budget - COALESCE(SUM(e.amount), 0)) as remaining
            FROM categories c
            LEFT JOIN expenses e ON c.id = e.category_id AND strftime('%Y-%m', e.date) = strftime('%Y-%m', 'now')
            WHERE c.is_active = 1
            GROUP BY c.id
            ORDER BY c.name
        ''')
        
        for cat_id, name, icon, budget, spent, remaining in categories:
            status = "🟢" if remaining >= budget * 0.3 else "🟡" if remaining > 0 else "🔴"
            percentage = (spent / budget) * 100 if budget > 0 else 0
            
            print(f"\n{icon} {name}")
            print(f"   💰 Budget: {budget:,.0f} {self.currency}")
            print(f"   💸 Spent: {spent:,.0f} {self.currency} ({percentage:.1f}%)")
            print(f"   🎯 Left: {remaining:,.0f} {self.currency} {status}")
    
    def add_expense_flow(self):
        """Modern expense addition flow"""
        self.clear_screen()
        self.print_header("ADD NEW EXPENSE")
        
        # Show categories
        categories = self.execute_query('''
            SELECT id, name, icon FROM categories WHERE is_active = 1 ORDER BY name
        ''')
        
        print("\n📁 SELECT CATEGORY:")
        for cat_id, name, icon in categories:
            print(f"   {cat_id}. {icon} {name}")
        
        try:
            category_id = int(input("\n🎯 Category ID: "))
            amount = float(input(f"💰 Amount ({self.currency}): "))
            description = input("📝 Description: ")
            
            # Payment method
            print("\n💳 Payment Method:")
            print("   1. 💵 Cash")
            print("   2. 💳 Card")
            print("   3. 📱 Mobile Payment")
            print("   4. 🌐 Online Transfer")
            
            payment_choice = input("Select (1-4): ") or "1"
            payment_methods = {
                "1": "cash", "2": "card", 
                "3": "mobile", "4": "online"
            }
            payment_method = payment_methods.get(payment_choice, "cash")
            
            # Priority
            print("\n🚨 Priority Level:")
            print("   1. 🔴 High (Essential)")
            print("   2. 🟡 Medium (Regular)")
            print("   3. 🟢 Low (Discretionary)")
            
            priority_choice = input("Select (1-3): ") or "2"
            priorities = {
                "1": "high", "2": "medium", "3": "low"
            }
            priority = priorities.get(priority_choice, "medium")
            
            self.execute_query('''
                INSERT INTO expenses (category_id, amount, description, payment_method, priority, date, created_date)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (category_id, amount, description, payment_method, priority, 
                  datetime.now().isoformat(), datetime.now().isoformat()))
            
            self.print_success(f"Expense of {amount:,.0f} {self.currency} added successfully!")
            
        except ValueError:
            self.print_error("Invalid input! Please enter valid numbers.")
    
    def show_analytics(self):
        """Modern analytics dashboard"""
        self.clear_screen()
        self.print_header("ADVANCED ANALYTICS")
        
        # Monthly comparison
        current_month = datetime.now().strftime('%Y-%m')
        last_month = (datetime.now().replace(day=1) - timedelta(days=1)).strftime('%Y-%m')
        
        current_data = self.execute_query('''
            SELECT SUM(amount) FROM expenses WHERE strftime('%Y-%m', date) = ?
        ''', (current_month,))[0][0] or 0
        
        last_data = self.execute_query('''
            SELECT SUM(amount) FROM expenses WHERE strftime('%Y-%m', date) = ?
        ''', (last_month,))[0][0] or 0
        
        change = current_data - last_data
        change_percent = (change / last_data * 100) if last_data > 0 else 0
        
        print(f"\n📊 MONTHLY COMPARISON:")
        print(f"   This Month: {current_data:,.0f} {self.currency}")
        print(f"   Last Month: {last_data:,.0f} {self.currency}")
        print(f"   Change: {change:+,.0f} {self.currency} ({change_percent:+.1f}%)")
        
        # Spending by category
        print(f"\n🎯 SPENDING BY CATEGORY:")
        category_stats = self.execute_query('''
            SELECT c.name, c.icon, SUM(e.amount) as spent,
                   (SUM(e.amount) / (SELECT SUM(amount) FROM expenses WHERE strftime('%Y-%m', date) = ?)) * 100 as percentage
            FROM categories c
            JOIN expenses e ON c.id = e.category_id AND strftime('%Y-%m', e.date) = ?
            GROUP BY c.id
            ORDER BY spent DESC
        ''', (current_month, current_month))
        
        for name, icon, spent, percentage in category_stats:
            print(f"   {icon} {name}: {spent:,.0f} {self.currency} ({percentage:.1f}%)")
        
        # Payment method analysis
        print(f"\n💳 PAYMENT METHODS:")
        payment_stats = self.execute_query('''
            SELECT payment_method, SUM(amount), COUNT(*)
            FROM expenses 
            WHERE strftime('%Y-%m', date) = ?
            GROUP BY payment_method
            ORDER BY SUM(amount) DESC
        ''', (current_month,))
        
        for method, amount, count in payment_stats:
            method_icons = {
                'cash': '💵', 'card': '💳', 
                'mobile': '📱', 'online': '🌐'
            }
            icon = method_icons.get(method, '💳')
            print(f"   {icon} {method.title()}: {amount:,.0f} {self.currency} ({count} transactions)")
    
    def financial_goals(self):
        """Financial goals tracking"""
        self.clear_screen()
        self.print_header("FINANCIAL GOALS")
        
        goals = self.execute_query('SELECT id, name, target_amount, current_amount, deadline FROM budget_goals')
        
        if not goals:
            print("\n🎯 No goals set yet. Create your first financial goal!")
        
        for goal_id, name, target, current, deadline in goals:
            progress = (current / target) * 100 if target > 0 else 0
            progress_bar = "█" * int(progress / 5) + "░" * (20 - int(progress / 5))
            remaining = target - current
            
            print(f"\n🎯 {name}")
            print(f"   Target: {target:,.0f} {self.currency}")
            print(f"   Saved: {current:,.0f} {self.currency}")
            print(f"   Progress: [{progress_bar}] {progress:.1f}%")
            print(f"   Remaining: {remaining:,.0f} {self.currency}")
            if deadline:
                print(f"   📅 Deadline: {deadline}")
        
        # Add new goal option
        print(f"\n➕ ADD NEW GOAL")
        try:
            name = input("Goal name: ")
            if name:
                target = float(input(f"Target amount ({self.currency}): "))
                deadline = input("Deadline (YYYY-MM-DD, optional): ") or None
                
                self.execute_query('''
                    INSERT INTO budget_goals (name, target_amount, current_amount, deadline, created_date)
                    VALUES (?, ?, ?, ?, ?)
                ''', (name, target, 0, deadline, datetime.now().isoformat()))
                
                self.print_success("Financial goal created successfully!")
                
        except ValueError:
            self.print_error("Invalid amount!")

class ModernBudgetApp:
    def __init__(self):
        self.tracker = ModernBudgetTracker()
        self.run()
    
    def show_main_menu(self):
        """Modern main menu with emoji buttons"""
        self.tracker.clear_screen()
        self.tracker.print_header("MODERN BUDGET TRACKER 2025")
        
        print("\n🚀 QUICK ACTIONS:")
        print("   1. 📊 Dashboard Overview")
        print("   2. 📁 View Categories")
        print("   3. 💰 Add Expense")
        print("   4. 📈 Analytics")
        print("   5. 🎯 Financial Goals")
        print("   6. ⚙️ Settings")
        print("   7. 🚪 Exit")
        
        print("\n💡 Tip: Use numbers 1-7 to navigate")
    
    def run(self):
        """Main application loop"""
        while True:
            self.show_main_menu()
            choice = input("\n🎯 Select option (1-7): ").strip()
            
            if choice == '1':
                self.tracker.show_dashboard()
                input("\n↵ Press Enter to continue...")
            elif choice == '2':
                self.tracker.show_categories()
                input("\n↵ Press Enter to continue...")
            elif choice == '3':
                self.tracker.add_expense_flow()
                input("\n↵ Press Enter to continue...")
            elif choice == '4':
                self.tracker.show_analytics()
                input("\n↵ Press Enter to continue...")
            elif choice == '5':
                self.tracker.financial_goals()
                input("\n↵ Press Enter to continue...")
            elif choice == '6':
                self.tracker.print_header("SETTINGS")
                print("⚙️  Settings coming soon...")
                input("\n↵ Press Enter to continue...")
            elif choice == '7':
                print("\n👋 Thank you for using Modern Budget Tracker 2025!")
                print("💫 Your financial future looks bright! 🌟")
                break
            else:
                self.tracker.print_error("Invalid selection! Please choose 1-7.")
                input("\n↵ Press Enter to continue...")

if __name__ == "__main__":
    ModernBudgetApp()
