# unpack.py pack.bin outdir : split a "name\nsize\n<bytes>" pack made in the browser
import sys, os
b = open(sys.argv[1], 'rb').read(); o = sys.argv[2]; os.makedirs(o, exist_ok=True); i = 0; n = 0
while i < len(b):
    j = b.index(b'\n', i); name = b[i:j].decode(); k = b.index(b'\n', j + 1); size = int(b[j + 1:k]); i = k + 1
    open(os.path.join(o, os.path.basename(name)), 'wb').write(b[i:i + size]); i += size; n += 1
print(n, 'files')
