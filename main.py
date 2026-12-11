import pathlib, shutil
shutil.copy(pathlib.Path(__file__).with_name("fridge.jpg"), "/output/entry.png")
