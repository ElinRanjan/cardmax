import urllib.request, xml.etree.ElementTree as ET, json, datetime
url='https://www.doctorofcredit.com/feed/'
req=urllib.request.Request(url,headers={'User-Agent':'CardMax personal RSS reader/1.0'})
with urllib.request.urlopen(req,timeout=30) as r:
    root=ET.fromstring(r.read(3000000))
items=[{'title':x.findtext('title',''),'url':x.findtext('link',''),'date':x.findtext('pubDate','')} for x in root.findall('./channel/item')]
if not items: raise RuntimeError('No RSS items returned; preserving existing feed')
with open('offers.json','w') as f: json.dump({'updated':datetime.datetime.now(datetime.timezone.utc).isoformat(),'items':items},f,indent=2)
