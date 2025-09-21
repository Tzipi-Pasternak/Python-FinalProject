
import files
from commit import Version
path = files.display_current_path_of_directory()
# path="C:\\Users\\user1\Desktop\p"

def wit_init():
    files.crate_a_new_folder_in_the_selected_location(files.join_paths(path, ".wit", "commit"))
    files.crate_a_new_folder_in_the_selected_location(files.join_paths(path, ".wit", "stage"))

def wit_add(file_name):
    src=files.join_paths(path,file_name)
    dst=files.join_paths(path,".wit","stage",file_name)
    files.copy_file_from_folder_to_another_folder(src, dst)

def wit_commit(massage):
    last_id_version=files.read_file(files.join_paths(path, ".wit", "commit", "id commit.txt"))
    current_version = Version(massage)
    files.append_to_file(files.join_paths(path, ".wit", "commit", "log.txt"), str(current_version))
    files.crate_a_new_folder_in_the_selected_location(files.join_paths(path, ".wit", "commit", str(current_version.id)))
    if last_id_version:
        last_version=files.join_paths(path,".wit","commit",files.read_file(files.join_paths(path, ".wit", "commit", "id commit.txt")))
        files.copy_files_of_folder_to_another_folder(last_version,files.join_paths(path, ".wit", "commit", str(current_version.id)))
    files.copy_files_of_folder_to_another_folder(files.join_paths(path, ".wit", "stage"),(files.join_paths(path, ".wit", "commit", str(current_version.id))))
    files.write_to_file(files.join_paths(path,".wit", "commit", "id commit.txt"),str(current_version.id))
    files.remove_a_file_in_a_selected_location(files.join_paths(path, ".wit", "stage"))

def wit_log():
   print( files.read_file(files.join_paths(path, ".wit", "commit", "log.txt"))  )

def wit_status():
    files_names = files.get_name_of_files_and_directories_of_a_directory(files.join_paths(path, ".wit", "stage"))
    if not files_names:
        print("nothing to commit")
    else:
        for i in files_names:
            print("modified: " + i)



def wit_checkOut(commit_id):
    files.delete_files_except_wit(path)
    v=files.join_paths(path,".wit","commit",str(commit_id))
    files.write_to_file (files.join_paths(path, ".wit", "commit", "id commit.txt"),str(commit_id))
    files.copy_files_of_folder_to_another_folder(v,path)


# wit_init()
# wit_add("index.html")
# wit_add("b.docx")
# wit_add("b.docx")
#print (staging_arr)
# wit_commit("add")
# wit_log()
# wit_status()
# wit_commit("szdfgh")

# wit_log()
# wit_checkOut(1038264777)
#wit_log()
