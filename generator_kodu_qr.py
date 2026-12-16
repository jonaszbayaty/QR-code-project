import barcode
from barcode.writer import ImageWriter

BarcodeClass = barcode.get_barcode_class('code39')

kod = BarcodeClass('123456789012', writer=ImageWriter())
nazwa_pliku = kod.save('kod_qr')

print (f'Kod QR został zapisany jako {nazwa_pliku}.png')