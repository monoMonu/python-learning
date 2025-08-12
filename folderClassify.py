from pathlib import Path
import shutil

dir_path = Path.cwd()

for file in dir_path.iterdir():
   if file.is_file():
      ext = file.suffix.lower().lstrip(".")
      if not ext:
         print(f"Skipping file with no extension: {file.name}")
      dest_dir = dir_path / ext
      dest_dir.mkdir(exist_ok=True)
      dest_file = dest_dir / file.name
      if file.resolve() != dest_file.resolve:
         shutil.copy(file, dest_file)


# import os
# import shutil

# dir_path = os.getcwd()

# for filename in os.listdir(dir_path):
#    if os.path.isfile(filename):
#       file_path = os.path.join(dir_path, filename)
#       _, dir_name = os.path.splitext(filename)
#       dir_name = dir_name.removeprefix(".")
#       if not dir_name:
#          print("Skipping file with no extension: "+file_path)
#          continue
#       new_dir_path = os.path.join(dir_path, dir_name)
#       if(not os.path.exists(new_dir_path)):
#          os.mkdir(new_dir_path)
#       shutil.copy(file_path, new_dir_path)
      