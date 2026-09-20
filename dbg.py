import os
import glob

path = r'C:\Users\ASUS\AppData\LocalLow\DimensionTravler\WanderHero\Saves\diy\chars'

for filepath in glob.glob(os.path.join(path, '*.png')):
    filename = os.path.basename(filepath)

    # 跳过带 icon_ 的文件
    if 'icon_' in filename:
        continue

    # 只处理文件名中含 _.png 的
    if filename.endswith('_.png'):
        new_name = filename.replace('_.png', '.png')
        new_path = os.path.join(path, new_name)
        os.rename(filepath, new_path)
        print(f'{filename}  ->  {new_name}')

print('done.')