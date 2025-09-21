
import files
import requests

from commit import Version
path = files.display_current_path_of_directory()

def wit_init():
    files.crate_a_new_folder_in_the_selected_location(files.join_paths(path, ".wit", "commit"))
    files.crate_a_new_folder_in_the_selected_location(files.join_paths(path, ".wit", "stage"))

def wit_add(file_name):
    try:
        wit_dir = files.join_paths(path, ".wit")
        print(wit_dir)
       # if not files.folder_is_exists(wit_dir):
        #    raise FileNotFoundError("fatal: not a wit repository (or any of the parent directories): .wit")
        src = files.join_paths(path, file_name)
        dst = files.join_paths(path, ".wit", "stage", file_name)
        files.copy_file_from_folder_to_another_folder(src, dst)
    except FileNotFoundError as e:
        print(f"Error: {e}")
        return

def wit_commit(massage):
   try:
      #  if not files.folder_is_exists(files.join_paths(path, ".wit")):
          #  raise FileNotFoundError("fatal: not a wit repository (or any of the parent directories): .wit")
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
   except FileNotFoundError as e:
        print(f"Error: {e}")
        return

def wit_log():
   print( files.read_file(files.join_paths(path, ".wit", "commit", "log.txt"))  )

def wit_status():
 try:
    if not files.folder_is_exists(files.join_paths(path, ".wit")):
        raise FileNotFoundError("fatal: not a wit repository (or any of the parent directories): .wit")
    files_names = files.get_name_of_files_and_directories_of_a_directory(files.join_paths(path, ".wit", "stage"))
    if not files_names:
        print("nothing to commit")
    else:
        for i in files_names:
            print("modified: " + i)
 except FileNotFoundError as e:
        print(f"Error: {e}")
        return



def wit_checkOut(commit_id):
   try:
        if not files.folder_is_exists(files.join_paths(path, ".wit")):
            raise FileNotFoundError("fatal: not a wit repository (or any of the parent directories): .wit")
        files.delete_files_except_wit(path)
        v=files.join_paths(path,".wit","commit",str(commit_id))
        files.write_to_file (files.join_paths(path, ".wit", "commit", "id commit.txt"),str(commit_id))
        files.copy_files_of_folder_to_another_folder(v,path)
   except FileNotFoundError as e:
       print(f"Error: {e}")
       return



import requests

def wit_push(server_url_analyze="http://localhost:8000/analyze", server_url_alerts="http://localhost:8000/alerts"):
    try:
        last_commit_id = files.read_file(files.join_paths(path, ".wit", "commit", "id commit.txt")).strip()
        commit_dir = files.join_paths(path, ".wit", "commit", last_commit_id)

        if not files.folder_is_exists(commit_dir):
            print(f"Commit directory not found: {commit_dir}")
            return

        files_to_upload = files.get_name_of_files_of_a_directory(commit_dir)
        if not files_to_upload:
            print("No files found in last commit.")
            return

        files_payload = []
        for file_name in files_to_upload:
            file_path = files.join_paths(commit_dir, file_name)
            with open(file_path, "rb") as f:
                files_payload.append(("files", (file_name, f.read())))

        response_analyze = requests.post(server_url_analyze, files=files_payload)
        response_analyze.raise_for_status()
        analyze_result = response_analyze.json()

        print("\nGraphs created:")
        for graph_url in analyze_result.get("graphs", []):
            print(f"🔗 {graph_url}")

        response_alerts = requests.post(server_url_alerts, files=files_payload)
        response_alerts.raise_for_status()
        alerts_result = response_alerts.json()

        print("\nIdentified problems:")
        for file_result in alerts_result.get("alerts", []):
            print(f"\n{file_result['filename']}")
            for issue in file_result.get("issues", []):
                print(f" - {issue}")

    except Exception as e:
        print(f"Error during wit push: {e}")
