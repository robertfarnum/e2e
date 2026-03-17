import zipfile
from lxml import etree

P = 'http://schemas.openxmlformats.org/presentationml/2006/main'
A = 'http://schemas.openxmlformats.org/drawingml/2006/main'

with zipfile.ZipFile('../../Template.potx') as z:
    for i in range(1, 13):
        fname = f'ppt/slideLayouts/slideLayout{i}.xml'
        with z.open(fname) as f:
            root = etree.parse(f).getroot()
        cSld = root.find(f'{{{P}}}cSld')
        name = cSld.get('name') if cSld is not None else '(no name)'
        print(f'Layout {i}: {name}')
        for sp in root.findall(f'.//{{{P}}}sp'):
            ph = sp.find(f'.//{{{P}}}ph')
            if ph is not None:
                ph_type = ph.get('type', 'body')
                ph_idx = ph.get('idx', '0')
                txEl = sp.find(f'.//{{{A}}}t')
                tx = txEl.text if txEl is not None else ''
                print(f'  ph type={ph_type} idx={ph_idx} sample={repr(tx[:50]) if tx else ""}')
