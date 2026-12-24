import subprocess


def list_folder(folder):
    return subprocess.run("dir " + folder, shell=True)
