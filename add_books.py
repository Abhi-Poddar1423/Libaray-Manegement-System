from utils import books

def add():
    print("\n" + "="*30)
    print("      ADD NEW BOOK MODULE      ")
    print("="*30)

    # Input redesign with strip() to handle accidental spaces
    book_name = input("📥 Enter the Book Title to add: ").strip().upper()

    # Validation: Khali naam add na ho jaye
    if not book_name:
        print("❌ ERROR: Book name cannot be empty!")
        return

    if book_name not in books:
        books.append(book_name)
        
        # Clear Success Output
        print(f"\n✅ SUCCESS!")
        print(f"📖 Book '{book_name}' has been added to the shelf.")
        print(f"📦 Total books now: {len(books)}")
    else:
        # Clear Notice Output
        print(f"\n⚠️  NOTICE: Duplicate Entry")
        print(f"🔍 '{book_name}' is already present in the library inventory.")
    
    print("="*30 + "\n")