import json,struct,sys
from pathlib import Path
path=Path(__file__).resolve().parent/'Rebuild'
data=(path/'Rem_Winter_v2.glb').read_bytes()
magic,version,total,n=struct.unpack_from('<4sIII',data)
assert magic==b'glTF' and version==2 and total==len(data)
j=json.loads(data[20:20+n])
print('Materials:',len(j['materials']),'Images',j.get('images',[]))
for m in j['materials']:
    if 'Soul orb' in m['name'] or 'Pajamas' in m['name']:print(m['name'],m['pbrMetallicRoughness'])
print('triangles:',sum(j['accessors'][p['indices']]['count']//3 for m in j['meshes'] for p in m['primitives']))
for i,n in enumerate(j['nodes']):
    print(i,n['name'],n.get('mesh','-'),n.get('children','-'),n.get('translation','-'),n.get('scale','-'))
for m in j['meshes']:
    print(m['name'],len(m['primitives']),str(m['primitives'][0]['attributes']))
assert not j.get('animations',None)
assert all('uri' not in im for im in j['images'])
