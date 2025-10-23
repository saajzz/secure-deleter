import os
import subprocess
import shutil

def secure_delete_file(file_path):
    """
    Securely deletes a single file using the `shred` command.
    
    Args:
        file_path (str): The path to the file to be deleted.
        
    Returns:
        bool: True if deletion was successful, False otherwise.
    """
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' does not exist.")
        return False

    print(f"Securely deleting file: {file_path}...")
    try:
        # The 'shred' command is used to securely delete files
        # -n 3: Overwrite the file 3 times with random data
        # -z: Add a final overwrite with zeros to hide shredding
        # -u: Deallocate and remove the file after overwriting
        subprocess.run(['shred', '-n', '3', '-z', '-u', file_path], check=True)
        print("File deletion successful.")
        return True
    except FileNotFoundError:
        print("Error: The 'shred' command was not found. Please ensure it is installed.")
        return False
    except subprocess.CalledProcessError as e:
        print(f"Error during shredding: {e}")
        return False

def secure_delete_folder(folder_path):
    """
    Securely deletes a folder by shredding its contents and then removing the directory.
    
    Args:
        folder_path (str): The path to the folder to be deleted.
        
    Returns:
        bool: True if deletion was successful, False otherwise.
    """
    if not os.path.exists(folder_path) or not os.path.isdir(folder_path):
        print(f"Error: Folder '{folder_path}' does not exist.")
        return False

    print(f"Securely deleting folder and its contents: {folder_path}...")
    try:
        # Walk through the directory and shred each file
        for dirpath, _, filenames in os.walk(folder_path):
            for filename in filenames:
                file_path = os.path.join(dirpath, filename)
                secure_delete_file(file_path)

        # After all files are shredded, remove the now empty directory tree
        shutil.rmtree(folder_path)
        print("Folder deletion successful.")
        return True
    except Exception as e:
        print(f"Error during folder deletion: {e}")
        return False