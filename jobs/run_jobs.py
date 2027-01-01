import json,sys
from pathlib import Path
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R.parent/'scraper'))
from src.contact_scraper import scrape_contacts
ds=[l.strip() for l in (R/'domains.txt').read_text().splitlines() if l.strip() and not l.startswith('#')]
out=[]
for d in ds:
    try: out.append(scrape_contacts([d]))
    except Exception as e: out.append({'domain':d,'error':str(e)})
(R/'out').mkdir(exist_ok=True)
(R/'out'/'contacts.json').write_text(json.dumps(out,indent=1))
print('wrote',len(out))
