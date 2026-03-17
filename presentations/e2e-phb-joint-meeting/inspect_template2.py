import zipfile
from lxml import etree

P = 'http://schemas.openxmlformats.org/presentationml/2006/main'
A = 'http://schemas.openxmlformats.org/drawingml/2006/main'

potx_path = '../../docs/Template.potx'

with zipfile.ZipFile(potx_path) as z:
    print("Files:", [n for n in z.namelist() if 'Layout' in n or 'Slide' in n][:20])
    names = sorted([n for n in z.namelist() if n.startswith('ppt/slideLayouts/') and n.endswith('.xml')])
    print(f'Layouts found: {len(names)}')
    for i, fname in enumerate(names, 1):
        with z.open(fname) as f:
            root = etree.parse(f).getroot()
        cSld = root.find(f'{{{P}}}cSld')
        name = cSld.get('name') if cSld is not None else '(no name)'
        print(f'\nLayout {i} [{fname}]: {name}')
        for sp in root.findall(f'.//{{{P}}}sp'):
            ph = sp.find(f'.//{{{P}}}ph')
            if ph is not None:
                ph_type = ph.get('type', 'body')
                ph_idx = ph.get('idx', '0')
                txEl = sp.find(f'.//{{{A}}}t')
                tx = txEl.text if txEl is not None else ''
                print(f'  ph type={ph_type} idx={ph_idx} sample={repr(tx[:60]) if tx else ""}')
