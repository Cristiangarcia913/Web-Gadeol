import os
import shutil
import glob

base_dir = r"c:\Users\crist\Desktop\UNIVERSIDAD\Segundo año\Segundo cuatri\Redes y Sistemas web\gadeol-web"

# Move all files to base_dir
for root, dirs, files in os.walk(base_dir, topdown=False):
    if root == base_dir:
        continue
    for f in files:
        src = os.path.join(root, f)
        dest = os.path.join(base_dir, f)
        # Handle naming conflicts if any, though shouldn't be here since unique filenames
        if not os.path.exists(dest):
            shutil.move(src, dest)
        else:
            print(f"File {f} already exists in base_dir!")

# Try removing directories
for d in ['css', 'img', 'scss/base', 'scss/components', 'scss/layout', 'scss']:
    dpath = os.path.normpath(os.path.join(base_dir, d))
    if os.path.exists(dpath) and os.path.isdir(dpath):
        try:
            os.rmdir(dpath)
        except OSError as e:
            print(f"Could not remove {dpath}: {e}")

# Update HTML references
for html_file in glob.glob(os.path.join(base_dir, "*.html")):
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()
    content = content.replace('css/main.css', 'main.css')
    content = content.replace('img/', '')
    with open(html_file, 'w', encoding='utf-8') as f:
        f.write(content)

# Update SCSS references in main.scss
main_scss = os.path.join(base_dir, 'main.scss')
if os.path.exists(main_scss):
    with open(main_scss, 'r', encoding='utf-8') as f:
        content = f.read()
    content = content.replace("@import 'base/", "@import '")
    content = content.replace("@import 'components/", "@import '")
    content = content.replace("@import 'layout/", "@import '")
    with open(main_scss, 'w', encoding='utf-8') as f:
        f.write(content)

print("Flattening completed.")
