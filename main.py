import os
from deleter import secure_delete_file, secure_delete_folder
from report import create_deletion_report

def main_menu():
    """
    Displays the main menu and handles user input for file deletion.
    """
    print("---------------------------------------")
    print(" Secure File Deletion Tool (Linux) ")
    print("---------------------------------------")
    
    target_path = input("Enter the path to the file or folder to delete: ").strip()
    
    if not target_path:
        print("No path entered. Exiting.")
        return
        
    # Check if the path exists
    if not os.path.exists(target_path):
        print(f"Error: Path '{target_path}' does not exist. Please try again.")
        return

    # Confirm before deletion
    confirm = input(f"Are you sure you want to securely delete '{target_path}'? (y/n): ").strip().lower()
    
    if confirm == 'y':
        # Check if it's a file or a folder
        if os.path.isdir(target_path):
            success = secure_delete_folder(target_path)
        else:
            success = secure_delete_file(target_path)
        
        if success:
            # Generate the report only if deletion was successful
            create_deletion_report(target_path)
            
    else:
        print("Deletion cancelled. No changes were made.")

if __name__ == "__main__":
    main_menu()