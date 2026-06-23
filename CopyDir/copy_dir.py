import shutil
import os

SOURCE = "CopyDir/unittests/copy_dir_basic/input"
DESTINATION = "CopyDir/unittests/copy_dir_basic/output/tst"

def ignore_files(dir, files):
    # Ignore anything that isn't a directory
    return [f for f in files if os.path.isfile(os.path.join(dir, f))]

if __name__ == "__main__":
    shutil.copytree(SOURCE, DESTINATION, ignore=ignore_files)