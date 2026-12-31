"""keyart PNG -> jpg va qahramon kesmalari. python3 prep.py SRC_DIR"""
import sys
from PIL import Image
from rembg import remove, new_session
for i in range(1, 22):
    Image.open(f'{sys.argv[1]}/k{i:02d}.png').convert('RGB').save(f'keyart/k{i:02d}.jpg', quality=93)
s = new_session('isnet-anime')
for i in (1, 4, 11, 21):
    remove(Image.open(f'keyart/k{i:02d}.jpg'), session=s, post_process_mask=True).save(f'cut/k{i:02d}.png')
