import easyocr
reader = None

def _get_reader():
    global reader
    if reader is None:
        reader = easyocr.Reader(['en'], gpu=False)
    return reader


def read_text(image_path):
    r = _get_reader()
    res = r.readtext(image_path, detail=1)
    if not res:
        return ('', 0.0)
    best = max(res, key=lambda x: x[2])
    text = best[1]
    conf = best[2]
    return (text.strip(), float(conf))
