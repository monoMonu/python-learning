import os

path = os.getcwd()

files = os.listdir(path)
files.remove('fileRenameDataMani.py')

for filename in files:
   old_path = os.path.join(path, filename)
   if os.path.isfile(old_path):
      new_filename=""

      if(filename.startswith("monu")):
         new_filename = filename.removeprefix("monu")
      else:
         new_filename = "monu"+filename

      new_path = os.path.join(path, new_filename)
      os.rename(old_path, new_path)


file_path = 'example.txt'
if not os.path.exists(os.path.join(path, 'example.txt')):
   file_path = 'monuexample.txt'

with open(file_path, 'r') as fs:
   content = fs.read()
   fs.seek(0)

content = content.replace("NAME", "Monu")
content = content.replace("PLACE", "Delhi")

with open(file_path, 'w') as fs:
   fs.write(content)
