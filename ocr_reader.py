import easyocr
from PIL import Image

reader = easyocr.Reader(['en'])

def extract_text(image_path):

    image = Image.open(image_path)

    result = reader.readtext(image_path)

    text = ""

    for item in result:
        text += item[1] + "\n"

    return text