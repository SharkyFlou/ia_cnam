from src.CompteBancaire import CompteBancaire
from PIL import Image, ImageFilter

CptBq = CompteBancaire("Chary", 1200)
CptBq.deposer(200)
CptBq.retirer(1000)
CptBq.afficher_sold()


Img = Image.open("image.webp")

Img = Img.resize((200,100))
Img = Img.rotate(10)

Img = Img.filter(ImageFilter.SMOOTH)

Img.show()