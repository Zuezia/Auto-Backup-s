import os
import shutil
from datetime import datetime


Source_Folder = r"C:\Users\YOURNAME\OneDrive\Pictures\WHEREYOURFOLDERIS"
Backup_Destination = r"C:\Users\YOURNAME\Music\PUTBACKUPFOLDERHERE"

def run_backup():
   
    if not os.path.exists(Source_Folder):
        
        print(f"error: the source folder '{Source_Folder}' does not exist.")
        return

    if not os.path.exists(Backup_Destination):
        os.makedirs(Backup_Destination)
        print(f"created backup destination Directory at: {Backup_Destination}")

    
    current_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    folder_name = os.path.basename(os.path.normpath(Source_Folder))
    Backup_filename = f"{folder_name}_backup_{current_time}"

    
    full_backup_path = os.path.join(Backup_Destination, Backup_filename)

    try:
        shutil.make_archive(full_backup_path, 'zip', Source_Folder)
        print(f"success! Backup of '{folder_name}' completed.")
    except Exception as e:
      
        print(f"An Error occured During Backup: {e}")


if __name__ == "__main__":
    run_backup()
                                    