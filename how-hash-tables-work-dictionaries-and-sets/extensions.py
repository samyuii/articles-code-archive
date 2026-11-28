from tiny_dict import TinyDict

phones = TinyDict()
for ext, name in [(214, "Ana"), (305, "Kofi"), (117, "Mei"),
                  (530, "Ravi"), (422, "Lena")]:
    phones.put(ext, name)

for index, bucket in enumerate(phones.buckets):
    print(index, bucket)
print(phones.get(422))
