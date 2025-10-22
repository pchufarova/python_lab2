import xml.etree.ElementTree as ET


# два отдельных списка NumCode и CharCode
if __name__ == "__main__":
    tree = ET.parse('currency.xml')
    root = tree.getroot()
    numcodes = []
    charcodes = []
    for valute in root.findall('Valute'):
        numcode = valute.find('NumCode').text
        charcode = valute.find('CharCode').text
        numcodes.append(int(numcode))
        charcodes.append(charcode)
    print(numcodes)
    print(charcodes)