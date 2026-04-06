import os

path = "D:/yolo/my_data/images/train"  
files = os.listdir(path)
i = 1

for file in files:
    if file.endswith('.jpg') or file.endswith('.png'):
        old_name = os.path.join(path, file)
        new_name = os.path.join(path, f"rod_{i:03d}.jpg") # 变成 rod_001.jpg 这种格式
        os.rename(old_name, new_name)
        i += 1
print("搞定！")