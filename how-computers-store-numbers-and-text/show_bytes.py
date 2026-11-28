import unicodedata

def show_bytes(text):
    for char in text:
        utf8 = char.encode("utf-8")
        print(f"{char}  U+{ord(char):04X}  {utf8.hex(' '):12}  {unicodedata.name(char)}")
    print(len(text), "code points,", len(text.encode("utf-8")), "bytes in UTF-8")

show_bytes("Aé€😀")
