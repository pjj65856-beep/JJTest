import pytesseract
from PIL import Image
import os
import glob
import sys

os.environ['TESSDATA_PREFIX'] = r'C:\Users\User\Desktop\J-Final\tessdata'
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

folder = r'C:\Users\User\Desktop\J-Final'
png_files = sorted(glob.glob(os.path.join(folder, '*.png')))

with open(os.path.join(folder, 'ocr_result.txt'), 'w', encoding='utf-8') as out:
    for fpath in png_files:
        fname = os.path.basename(fpath)
        out.write(f'===== {fname} =====\n')
        try:
            img = Image.open(fpath)
            text = pytesseract.image_to_string(img, lang='kor+eng')
            out.write(text)
            out.write('\n\n')
        except Exception as e:
            out.write(f'ERROR: {e}\n\n')

print('Done! Written to ocr_result.txt')
