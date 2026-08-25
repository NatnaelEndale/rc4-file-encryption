def rc4(data, key):
    s = list(range(256))
    j = 0

    for i in range(256):
        j = (j + s[i] + key[i % len(key)]) % 256
        s[i], s[j] = s[j], s[i]

    i = 0
    j = 0
    output = bytearray()

    for byte in data:
        i = (i + 1) % 256
        j = (j + s[i]) % 256

        s[i], s[j] = s[j], s[i]

        k = s[(s[i] + s[j]) % 256 ]

        output.append(byte ^ k)

    return bytes(output)

KEY = b"my-secret-key"

with open("file.txt", "rb") as f:
    encrypted = f.read()

decrypted = rc4(encrypted, KEY)

with open("file.txt", "wb") as f:
    f.write(decrypted)

print("File decrypted successfully.")

