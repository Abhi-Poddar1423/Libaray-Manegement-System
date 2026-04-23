from utils import books

def add():
    print("\n" + "="*30)
    print("      ADD NEW BOOK MODULE      ")
    print("="*30)

    
    book_name = input("📥 Enter the Book Title to add: ").strip().upper()

    
    if not book_name:
        print("❌ ERROR: Book name cannot be empty!")
        return

    if book_name not in books:
        books.append(book_name)
        
        
        print(f"\n✅ SUCCESS!")
        print(f"📖 Book '{book_name}' has been added to the shelf.")
        print(f"📦 Total books now: {len(books)}")
    else:
        
        print(f"\n⚠️  NOTICE: Duplicate Entry")
        print(f"🔍 '{book_name}' is already present in the library inventory.")
    
    print("="*30 + "\n")