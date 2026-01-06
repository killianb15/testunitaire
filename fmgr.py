import os
import shutil

""" File Manager Console Application 
    Generated with Claude 3.5 Haiku
    With 2 prompts : 
        Génère un programme console python qui permet d'explorer les fichiers, 
        en sélectionner pour copier, déplacer et supprimer les fichiers sélectionnés. 
        Une classe "métier" regroupe les fonctions de sélection, copie, déplacement 
        et suppression.

        Deux rectifications : il faudrait passer le code et l'interface en anglais 
        et sortir la sélection de la classe "métier"
"""

""" class permettant de gérer le système de fichiers et donc testé filemanager"""
class NewFileSystem:
    
    def listdir(self, directory_path):
        """List directory contents"""
        return os.listdir(directory_path)
    
    def join_path(self, *paths):
        """Join path components"""
        return os.path.join(*paths)
    
    def exists(self, path):
        """Check if path exists"""
        return os.path.exists(path)
    
    def isfile(self, path):
        """Check if path is a file"""
        return os.path.isfile(path)
    
    def isdir(self, path):
        """Check if path is a directory"""
        return os.path.isdir(path)
    
    def basename(self, path):
        """Get the base name of a path"""
        return os.path.basename(path)
    
    def dirname(self, path):
        """Get the directory name of a path"""
        return os.path.dirname(path)
    
    def expanduser(self, path):
        """Expand user home directory"""
        return os.path.expanduser(path)
    
    def remove(self, path):
        """Remove a file"""
        return os.remove(path)
    
    def copy2(self, src, dst):
        """Copy a file with metadata"""
        return shutil.copy2(src, dst)
    
    def move(self, src, dst):
        """Move a file or directory"""
        return shutil.move(src, dst)
    
    def rmtree(self, path):
        """Remove a directory tree"""
        return shutil.rmtree(path)

class FileSelector:
    def __init__(self, file_system=None):
        self.selected_files = []
        self.current_directory_contents = []
        self.fs = file_system if file_system else NewFileSystem()

    def load_directory_contents(self, directory_path):
        """Load the contents of a directory"""
        try:
            self.current_directory_contents = self.fs.listdir(directory_path)
            return self.current_directory_contents
        except Exception as e:
            print(f"Error loading directory contents: {e}")
            return []

    def select_files_by_indices(self, indices, directory_path):
        """Select files based on indices"""
        try:
            # Convert input string to list of indices
            selected_indices = [int(i.strip()) for i in indices.split(',')]
            
            # Reset previous selection
            self.selected_files.clear()
            
            # Select files
            for index in selected_indices:
                if 0 <= index < len(self.current_directory_contents):
                    full_path = self.fs.join_path(directory_path, self.current_directory_contents[index])
                    self.selected_files.append(full_path)
            
            print("Selected files:")
            for file in self.selected_files:
                print(f" - {self.fs.basename(file)}")
            
            return self.selected_files
        except ValueError:
            print("Invalid input. Please enter valid indices.")
            return []
        except Exception as e:
            print(f"Error selecting files: {e}")
            return []

    def get_selected_files(self):
        """Return the list of currently selected files"""
        return self.selected_files

    def clear_selection(self):
        """Clear the current file selection"""
        self.selected_files.clear()


class FileManager:
    def __init__(self, file_system=None):
        self.fs = file_system if file_system else NewFileSystem()
        self.file_selector = FileSelector(self.fs)

    def copy_files(self, destination):
        """Copy selected files"""
        try:
            selected_files = self.file_selector.get_selected_files()
            for file in selected_files:
                if self.fs.exists(file):
                    self.fs.copy2(file, destination)
            print(f"{len(selected_files)} file(s) copied")
            self.file_selector.clear_selection()
        except Exception as e:
            print(f"Copy error: {e}")

    def move_files(self, destination):
        """Move selected files"""
        try:
            selected_files = self.file_selector.get_selected_files()
            for file in selected_files:
                if self.fs.exists(file):
                    self.fs.move(file, destination)
            print(f"{len(selected_files)} file(s) moved")
            self.file_selector.clear_selection()
        except Exception as e:
            print(f"Move error: {e}")

    def delete_files(self):
        """Delete selected files"""
        try:
            selected_files = self.file_selector.get_selected_files()
            for file in selected_files:
                if self.fs.isfile(file):
                    self.fs.remove(file)
                elif self.fs.isdir(file):
                    self.fs.rmtree(file)
            print(f"{len(selected_files)} file(s)/folder(s) deleted")
            self.file_selector.clear_selection()
        except Exception as e:
            print(f"Delete error: {e}")


class FileExplorer:
    def __init__(self, initial_path=None, file_system=None):
        """Initialize FileExplorer with a starting path"""
        self.fs = file_system if file_system else NewFileSystem()
        self.current_path = initial_path if initial_path else self.fs.expanduser('~')

    def display_directory_contents(self):
        """Display contents of the current directory"""
        try:
            contents = self.fs.listdir(self.current_path)
            print(f"\nCurrent Directory: {self.current_path}")
            print("-" * 50)
            for index, element in enumerate(contents):
                full_path = self.fs.join_path(self.current_path, element)
                element_type = "📁 Folder" if self.fs.isdir(full_path) else "📄 File"
                print(f"{index}. {element_type}: {element}")
            return contents
        except PermissionError:
            print("Access denied to this directory.")
            return []
        except Exception as e:
            print(f"Error: {e}")
            return []

    def navigate(self, index):
        """Navigate to a subdirectory"""
        try:
            contents = self.fs.listdir(self.current_path)
            selected_element = contents[index]
            full_path = self.fs.join_path(self.current_path, selected_element)
            
            if self.fs.isdir(full_path):
                self.current_path = full_path
                self.display_directory_contents()
            else:
                print(f"Cannot open file {selected_element}")
        except Exception as e:
            print(f"Navigation error: {e}")

    def go_to_parent_directory(self):
        """Move to the parent directory"""
        self.current_path = self.fs.dirname(self.current_path)
        self.display_directory_contents()

    def get_current_path(self):
        """Return the current directory path"""
        return self.current_path


def main_menu():
    file_explorer = FileExplorer()
    file_manager = FileManager()
    
    while True:
        print("\n--- File Explorer ---")
        print("1. Display Directory")
        print("2. Navigate")
        print("3. Go to Parent Directory")
        print("4. Select Files")
        print("5. Copy")
        print("6. Move")
        print("7. Delete")
        print("8. Quit")
        
        choice = input("Your choice: ")
        
        try:
            if choice == '1':
                file_explorer.display_directory_contents()
            
            elif choice == '2':
                index = int(input("Enter navigation index: "))
                file_explorer.navigate(index)
            
            elif choice == '3':
                file_explorer.go_to_parent_directory()
            
            elif choice == '4':
                file_explorer.display_directory_contents()
                indices = input("Enter file indices to select (comma-separated): ")
                file_manager.file_selector.select_files_by_indices(indices, file_explorer.get_current_path())
            
            elif choice == '5':
                dest = input("Enter destination path for copying: ")
                file_manager.copy_files(dest)
            
            elif choice == '6':
                dest = input("Enter destination path for moving: ")
                file_manager.move_files(dest)
            
            elif choice == '7':
                file_manager.delete_files()
            
            elif choice == '8':
                print("Goodbye!")
                break
            
            else:
                print("Invalid choice")
        
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    main_menu()