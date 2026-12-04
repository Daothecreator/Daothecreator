"""Check content preservation, repository coverage, links and portable SVG assets."""
from pathlib import Path
from html.parser import HTMLParser
import json,re,sys,xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
records=json.loads((ROOT/'data/repos_snapshot.json').read_text())['repositories']
assert len({r['name'] for r in records})==len(records)==32
assert len({r['symbol'] for r in records})==len(records)
assert len({r['symbol_path'] for r in records})==len(records)
readme=(ROOT/'README.md').read_text()
statement=(ROOT/'data/original_statement.md').read_text().strip()
assert statement in readme, 'The original statement must remain complete.'
assert not re.search(r'<(?:script|iframe|style)\b',readme,re.I)
assert not re.search(r'[\u0400-\u04ff]',readme), 'Visible copy must be English.'
for r in records:
 assert r['description'] and r['description_source'].startswith('https://github.com/Daothecreator/')
 assert r['url']==f'https://github.com/Daothecreator/{r["name"]}'
 assert r['url'] in readme
 for suffix in ['', 'mobile/']:
  file=ROOT/f'assets/tiles/{suffix}{r["name"]}.svg'
  svg=ET.fromstring(file.read_text())
  ns={'s':'http://www.w3.org/2000/svg'}
  assert svg.find('s:title',ns).text==r['name']
  assert svg.find('s:desc',ns).text==r['description']
  assert not svg.findall('.//s:script',ns)
  assert not svg.findall('.//s:foreignObject',ns)
  assert r['symbol_path'] in file.read_text()
  assert not re.search(r'(?:href|src)="https?://',file.read_text())
  metrics=json.loads((ROOT/'data/text_metrics.json').read_text())
  w=float(svg.attrib['viewBox'].split()[2])
  for text in svg.findall('s:g/s:text',ns):
   size=float(text.attrib['font-size'])
   for span in text:
    end=float(span.attrib['x'])+sum(metrics.get(c,.6) for c in (span.text or ''))*size
    assert end<w-18, f'Overflow in {file.name}: {span.text}'
for src in re.findall(r'(?:src|srcset)="(\./[^\"]+)"',readme):
 assert (ROOT/src.split('?')[0]).is_file(),src
for path in ['assets/mercury-profile.svg', 'assets/mercury-profile-still.svg']:
 svg=ET.fromstring((ROOT/path).read_text())
 assert svg.attrib['viewBox']=='0 0 1440 480'
 assert not svg.findall('.//{http://www.w3.org/2000/svg}script')
 assert 'data:image/webp;base64,' in (ROOT/path).read_text()
 assert not re.search(r'(?:href|src)="https?://',(ROOT/path).read_text())
 assert all(word in (ROOT/'data/header_lettering.json').read_text() for word in ['Zero', 'Azimuth'])
print('PASS: 32 repositories, 32 unique sourced symbols, 64 SVG tiles, all local assets, English copy and complete statement.')
