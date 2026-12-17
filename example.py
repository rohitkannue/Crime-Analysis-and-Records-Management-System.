import cv2
import pytesseract
from imutils.object_detection import non_max_suppression
import numpy as np
import time
path=r"r1.jpg"
im = cv2.imread(path)

pytesseract.pytesseract.tesseract_cmd = r"C:\\Program Files\\Tesseract-OCR\\tesseract.exe"

text = pytesseract.image_to_string(im, config=pytesseract.pytesseract.tesseract_cmd)

print(text)

