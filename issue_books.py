from utils import books, issued_books
from datetime import datetime

def issue():
    print("\n" + "="*30)
    print("       ISSUE BOOK MODULE      ")
    print("="*30)

    # Input statement redesign
    book_name = input("🔍 Enter book name to issue: ").strip().upper()
    
    if book_name in books:
        # Student details input
        student_name = input("👤 Enter Student Name: ").strip().title()
        
        try:
            duration_input = input("⏳ Issued for how many days? ")
            duration = int(duration_input)
            
            issue_date = datetime.now().date()
            
            # Updating Records
            issued_books[book_name] = {
                "student": student_name,
                "date": issue_date,
                "duration": duration
            }
            books.remove(book_name)
            
            # Redesigned Clear Receipt Output
            print(f"\n{'*' * 10} ISSUE CONFIRMED {'*' * 10}")
            print(f"📖 Book Title   : {book_name}")
            print(f"👤 Student      : {student_name}")
            print(f"📅 Issue Date   : {issue_date}")
            print(f"⏱️  Validity     : {duration} Days")
            print(f"{'*' * 37}")
            print("✅ SUCCESS: Records updated and book removed from shelf.")
            
        except ValueError:
            print("\n❌ ERROR: Invalid Duration! Please enter numbers only (e.g., 7, 10, 15).")
            
    else:
        print(f"\n⚠️  STATUS: Book '{book_name}' is not available in the shelf.")
        print("💡 Tip: Check 'Show Books' to see available titles.")

    print("="*30 + "\n")