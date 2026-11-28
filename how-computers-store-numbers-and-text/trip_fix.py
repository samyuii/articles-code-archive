import unicodedata

def clean(name):
    return unicodedata.normalize("NFC", name)

# names as they came from the spreadsheet, amounts in whole cents
paid_cents = {clean("Jose\u0301"): 10, clean("Ana"): 20}

print(sum(paid_cents.values()) == 30)      # 10 cents + 20 cents, exactly
print(clean("Jos\u00e9") in paid_cents)    # the name typed into the form
