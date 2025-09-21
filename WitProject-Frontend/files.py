import  os
import  shutil

def join_paths(*args):
    return os.path.join(*args)


def display_current_path_of_directory():
    dir_path = os.path.dirname(os.path.realpath(__file__))
    return dir_path

def folder_is_exists(path):
     return os.path.exists(path)


def crate_a_new_folder_in_the_selected_location(newpath):
    if not os.path.exists(newpath):
      os.makedirs(newpath)

def remove_a_file_in_a_selected_location(path):
    for item in os.listdir(path):
        if os.path.isdir(os.path.join(path,item)):
            shutil.rmtree(os.path.join(path,item))
        else:
         os.remove(os.path.join(path,item))

def copy_file_from_folder_to_another_folder(src,dst):
    if os.path.isdir(src):
        shutil.copytree(src, dst)
    else:
     shutil.copy(src,dst)


def copy_files_of_folder_to_another_folder(src, dst):
    for item in os.listdir(src):
        s = os.path.join(src, item)
        d = os.path.join(dst, item)
        if os.path.isdir(s):
            if os.path.exists(d):
                shutil.rmtree(d)
            shutil.copytree(s, d)
        else:
            shutil.copy2(s, d)

def get_latest_directory(path):
    directories = [os.path.join(path, d) for d in os.listdir(path) if os.path.isdir(os.path.join(path, d))]
    if not directories:
        return None
    latest_dir = max(directories, key=os.path.getctime)
    return latest_dir

def append_to_file(file_path, content):
     with open(file_path, 'a') as file:
         file.write(content+"\n")


def write_to_file(file_path, content):
    with open(file_path, 'w') as file:
        file.write(content)


def read_file(path):
    if not os.path.exists(path):
        return None
    with open(path, 'r') as file:
         content = file.read()
         return content


def checking_if_folder_is_empty(path):
    if not os.listdir(path):
        return True
    return False

def get_name_of_files_of_a_directory(path):
    return [f for f in os.listdir(path) if os.path.isfile(os.path.join(path, f))]


def get_name_of_files_and_directories_of_a_directory(path):
    return [f for f in os.listdir(path) if os.path.isfile(os.path.join(path, f)) or os.path.isdir(os.path.join(path, f))]


def delete_files_except_wit(path):
    for item in os.listdir(path):
        item_path = os.path.join(path, item)
        if item != '.wit':
            if os.path.isdir(item_path):
                shutil.rmtree(item_path)
            else:
                os.remove(item_path)
