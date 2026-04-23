from utils import books, issued_books
from datetime import datetime

def return_book():
    print("\n" + "="*30)
    print("      RETURN BOOK MODULE      ")
    print("="*30)
    
    # Redesigned Input
    book_name = input("📝 Enter Book Title to return: ").strip().upper()
    
    if book_name in issued_books:
        record = issued_books[book_name]
        return_date = datetime.now().date()
        issue_date = record["date"]
        allotted_days = record["duration"]
        
        days_kept = (return_date - issue_date).days
        
        # Redesigned Output Details
        print(f"\n{'-'*10} TRANSACTION RECEIPT {'-'*10}")
        print(f"📖 Book Name    : {book_name}")
        print(f"👤 Issued To    : {record['student']}")
        print(f"📅 Issue Date   : {issue_date}")
        print(f"📅 Return Date  : {return_date}")
        print(f"⏳ Days Kept    : {days_kept} days (Allowed: {allotted_days} days)")
        
        # Fine Logic Output Redesign
        if days_kept > allotted_days:
            extra_days = days_kept - allotted_days
            fine = 0
            for day in range(1, extra_days + 1):
                week_num = ((day - 1) // 7) + 1
                if week_num == 1: fine += 10
                elif week_num == 2: fine += 20
                elif week_num == 3: fine += 60
                else: fine += 100
            
            print(f"⚠️  STATUS       : LATE RETURN")
            print(f"💸 TOTAL FINE    : Rs. {fine}")
        else:
            print(f"✅ STATUS       : RETURNED ON TIME")
            print(f"💸 TOTAL FINE    : Nil")

        # Data update logic
        del issued_books[book_name]
        books.append(book_name)
        
        print("-" * 41)
        print("✅ SUCCESS: Records updated. Book is back on shelf.")
        print("=" * 41)
        
    else:
        print(f"\n❌ ERROR: '{book_name}' is not found in our issued records!")
        print("Please check the spelling or 'Show Books' list.")