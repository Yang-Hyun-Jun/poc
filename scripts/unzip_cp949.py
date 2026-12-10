import sys, zipfile
from pathlib import Path
for z in sys.argv[1:]:
    z = Path(z); out = z.with_suffix("")
    out.mkdir(exist_ok=True)
    with zipfile.ZipFile(z) as zf:
        for info in zf.infolist():
            name = info.filename
            if not info.flag_bits & 0x800:
                try: name = name.encode("cp437").decode("cp949", "replace")
                except UnicodeEncodeError: pass
            name = Path(name).name
            if not name or info.is_dir(): continue
            (out / name).write_bytes(zf.read(info))
            print(out / name)
