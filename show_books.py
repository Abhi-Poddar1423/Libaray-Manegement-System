from utils import books, issued_books

def show():
    print("\n" + "="*45)
    print("      📚 LIBRARY MANAGEMENT DASHBOARD 📚      ")
    print("="*45)
    
    # 1. AVAILABLE BOOKS SECTION (Shelf)
    print("\n🟢 [ AVAILABLE ON SHELF ]")
    if not books:
        print("   ❌ No books available currently.")
    else:
        # Enumerate se numbering automatic ho jati hai
        for index, book in enumerate(books, 1):
            print(f"   {index}. {book}")
    
    print("\n" + "-"*45)

    # 2. ISSUED BOOKS SECTION (Student Records)
    print("🔴 [ CURRENTLY ISSUED ]")
    if not issued_books:
        print("   ✅ No books are currently out.")
    else:
        # Table Header jaisa look
        print(f"{'Book Title':<15} | {'Student':<12} | {'Days Left'}")
        print("-" * 45)
        
        for book, details in issued_books.items():
            # Formatting labels for a clean look
            student = details['student']
            duration = details['duration']
            print(f"📖 {book:<12} | 👤 {student:<10} | ⏳ {duration} Days")
            
    print("="*45 + "\n")

