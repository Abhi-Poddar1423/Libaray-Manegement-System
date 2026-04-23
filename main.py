from add_books import add
from issue_books import issue
from show_books import show
from return_book import return_book

def library():
    while True:
        # Redesigned Menu for better clarity
        print("\n" + "╔" + "═"*38 + "╗")
        print("║      📚 LIBRARY MANAGEMENT SYSTEM      ║")
        print("╠" + "═"*38 + "╣")
        print("║  1. 📥 Add New Book                  ║")
        print("║  2. 📋 Show All Books (Shelf/Issued) ║")
        print("║  3. 📑 Issue a Book to Student       ║")
        print("║  4. 🔄 Return a Book (Fine Calc)    ║")
        print("║  5. 🚪 Exit Program                  ║")
        print("╚" + "═"*38 + "╝")

        try:
            # Better prompt interaction
            choice = input("👉 Enter your choice (1-5): ").strip()
            
            if choice == '1':
                add()
            elif choice == '2':
                show()
            elif choice == '3':
                issue()
            elif choice == '4':
                return_book()
            elif choice == '5':
                print("\n👋 Exiting... Thank you for using the Library System!")
                print("="*40)
                break
            else:
                print("\n⚠️  Invalid choice! Please select between 1 and 5.")
        
        except Exception as e:
            print(f"\n❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    library()