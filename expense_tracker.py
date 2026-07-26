"""
Project: Smart Expense Tracker (DSA Project using Linked List)
Author: Study Trigger (Mahesh Verma)

Description:
This project demonstrates the real-world implementation of Linked List in Python.
It includes CRUD operations, sorting, filtering, and data analysis using a menu-driven program.

Concepts Used:
- Linked List (Custom Implementation)
- Insertion, Deletion, Traversal
- Fast & Slow Pointer (Middle Element)
- Filtering using Conditions
- Real-world DSA application

Purpose:
This project is created to help students understand how Data Structures
can be used in real-world applications.

YouTube: https://youtube.com/playlist?list=PLMsw1Zy78Kz3THKZUYuht-dLB7bwlheZ-&si=sRYugZm9N9MmJXQn
GitHub: https://github.com/StudyTrigger/Data-Structure-In-Python
"""

import os
from datetime import datetime

class Node:
    def __init__(self, category, amount, date_obj):
        self.category = category
        self.amount = amount
        self.date = date_obj
        self.next = None


class ExpenseTracker:
    def __init__(self):
        self.head = None

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    # ================= INSERT =================
    def insert_sorted(self, category, amount, date_obj):
        new_node = Node(category, amount, date_obj)

        if not self.head or new_node.date < self.head.date:
            new_node.next = self.head
            self.head = new_node
            print("[:] Expense Added Successfully!")
            return

        temp = self.head
        while temp.next and temp.next.date <= new_node.date:
            temp = temp.next

        new_node.next = temp.next
        temp.next = new_node
        print("[:] Expense Added Successfully!")

    # ================= DISPLAY =================
    def display_ledger(self):
        if not self.head:
            print("[X] Ledger is Empty!")
            return

        print("\n" + "="*50)
        print(f"{'DATE':<12} | {'CATEGORY':<15} | {'AMOUNT':<10}")
        print("-"*50)

        temp = self.head
        while temp:
            print(f"{temp.date} | {temp.category:<15} | ₹{temp.amount}")
            temp = temp.next

        print("="*50)

    # ================= SUMMARY =================
    def audit_summary(self):
        total, count = 0, 0
        temp = self.head

        while temp:
            total += temp.amount
            count += 1
            temp = temp.next

        if count == 0:
            print("[X] No data available.")
            return

        print("\n--- SUMMARY ---")
        print(f"Total Transactions: {count}")
        print(f"Total Amount: ₹{total}")
        print(f"Average: ₹{total/count:.2f}")

    # ================= MIDDLE =================
    def find_middle(self):
        if not self.head:
            print("[X] Ledger is empty!")
            return

        slow = fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        print(f"Middle Transaction: {slow.category} ₹{slow.amount} on {slow.date}")

    # ================= DELETE (SMART) =================
    def get_filtered_records(self, category=None, date=None):
        temp = self.head
        results = []

        while temp:
            if (category and temp.category.lower() == category.lower()) or \
               (date and temp.date == date):
                results.append(temp)
            temp = temp.next

        if not results:
            print("[X] No matching records!")
            return []

        print("\n--- MATCHING RECORDS ---")
        for i, node in enumerate(results, 1):
            print(f"{i}. [{node.date}] {node.category} → ₹{node.amount}")

        return results

    def delete_selected_node(self, target_node):
        temp = self.head
        prev = None

        while temp:
            if temp == target_node:
                if prev:
                    prev.next = temp.next
                else:
                    self.head = temp.next
                print("[:] Record deleted!")
                return
            prev = temp
            temp = temp.next

    def delete_menu(self):
        print("\nDelete Options:")
        print("1. By Category")
        print("2. By Date")

        try:
            ch = int(input("Enter choice: "))
        except:
            print("[X] Invalid input!")
            return

        if ch == 1:
            cat = input("Enter category: ")
            records = self.get_filtered_records(category=cat)

        elif ch == 2:
            try:
                d = datetime.strptime(input("Enter date (YYYY-MM-DD): "), "%Y-%m-%d").date()
                records = self.get_filtered_records(date=d)
            except:
                print("[X] Invalid date!")
                return
        else:
            print("[X] Invalid choice!")
            return

        if not records:
            return

        try:
            idx = int(input("Enter number to delete: "))
            if idx < 1 or idx > len(records):
                print("[X] Invalid index!")
                return
        except:
            print("[X] Invalid input!")
            return

        confirm = input("Are you sure? (y/n): ").lower()
        if confirm == "y":
            self.delete_selected_node(records[idx-1])
        else:
            print("Deletion cancelled.")

    # ================= FILTER MENU =================
    def filter_menu(self):
        while True:
            print("\n--- FILTER MENU ---")
            print("1. By Amount")
            print("2. By Date")
            print("3. By Month")
            print("4. Back")

            try:
                ch = int(input("Enter choice: "))
            except:
                print("[X] Invalid input!")
                continue

            if ch == 1:
                self.filter_by_amount()
            elif ch == 2:
                self.filter_by_date()
            elif ch == 3:
                self.filter_by_month()
            elif ch == 4:
                break
            else:
                print("[X] Invalid choice!")

    # ================= FILTER BY AMOUNT =================
    def filter_by_amount(self):
        print("\n1. Exact (Search)")
        print("2. Greater Than")
        print("3. Range")

        try:
            ch = int(input("Enter choice: "))
        except:
            print("[X] Invalid input!")
            return

        temp = self.head
        found = False

        try:
            if ch == 1:
                val = float(input("Enter amount: "))
                cond = lambda x: x == val
            elif ch == 2:
                val = float(input("Enter amount: "))
                cond = lambda x: x > val
            elif ch == 3:
                min_a = float(input("Min: "))
                max_a = float(input("Max: "))
                cond = lambda x: min_a <= x <= max_a
            else:
                print("[X] Invalid choice!")
                return
        except:
            print("[X] Invalid amount!")
            return

        while temp:
            if cond(temp.amount):
                print(f"[{temp.date}] {temp.category} → ₹{temp.amount}")
                found = True
            temp = temp.next

        if not found:
            print("[X] No records found.")

    # ================= FILTER BY DATE =================
    def filter_by_date(self):
        print("\n1. Exact (Search)")
        print("2. After Date")
        print("3. Range")

        try:
            ch = int(input("Enter choice: "))
        except:
            print("[X] Invalid input!")
            return

        temp = self.head
        found = False

        try:
            if ch == 1:
                d = datetime.strptime(input("Enter date: "), "%Y-%m-%d").date()
                cond = lambda x: x == d
            elif ch == 2:
                d = datetime.strptime(input("Enter date: "), "%Y-%m-%d").date()
                cond = lambda x: x > d
            elif ch == 3:
                d1 = datetime.strptime(input("Start: "), "%Y-%m-%d").date()
                d2 = datetime.strptime(input("End: "), "%Y-%m-%d").date()
                cond = lambda x: d1 <= x <= d2
            else:
                print("[X] Invalid choice!")
                return
        except:
            print("[X] Invalid date format!")
            return

        while temp:
            if cond(temp.date):
                print(f"[{temp.date}] {temp.category} → ₹{temp.amount}")
                found = True
            temp = temp.next

        if not found:
            print("[X] No records found.")

    # ================= FILTER BY MONTH =================
    def filter_by_month(self):
        try:
            m = int(input("Enter month (1-12): "))
            if m < 1 or m > 12:
                print("[X] Invalid month!")
                return
        except:
            print("[X] Invalid input!")
            return

        temp = self.head
        found = False

        while temp:
            if temp.date.month == m:
                print(f"[{temp.date}] {temp.category} → ₹{temp.amount}")
                found = True
            temp = temp.next

        if not found:
            print("[X] No records found.")


# ================= MAIN =================

ledger = ExpenseTracker()

while True:
    print("\nSmartSpend Tracker")
    print("1. Add Expense")
    print("2. View Ledger")
    print("3. Summary")
    print("4. Filter Options")
    print("5. Delete Record")
    print("6. Middle Transaction")
    print("7. Clear Screen")
    print("8. Exit")

    try:
        ch = int(input("Enter choice: "))
    except:
        print("[X] Invalid input!")
        continue

    if ch == 1:
        cat = input("Category: ").strip()

        try:
            amt = float(input("Amount: "))
            if amt <= 0:
                print("[X] Invalid amount!")
                continue
        except:
            print("[X] Invalid amount!")
            continue

        today = datetime.now().date()
        print("Today's Date:", today)

        if input("Change date? (y/n): ").lower() == "y":
            try:
                d = datetime.strptime(input("Enter date: "), "%Y-%m-%d").date()
            except:
                print("[X] Invalid date! Using today.")
                d = today
        else:
            d = today

        ledger.insert_sorted(cat, amt, d)

    elif ch == 2:
        ledger.display_ledger()

    elif ch == 3:
        ledger.audit_summary()

    elif ch == 4:
        ledger.filter_menu()

    elif ch == 5:
        ledger.delete_menu()

    elif ch == 6:
        ledger.find_middle()

    elif ch == 7:
        ledger.clear_screen()

    elif ch == 8:
        print("Goodbye!")
        break

    else:
        print("[X] Invalid choice!")