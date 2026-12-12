import json,struct
from pathlib import Path
p=Path('port-film-unjoined.glb').read_bytes()
jn,s=struct.unpack_from('<II',p,12)
assert s==0x4e4f534a and p[:4]==b'glTF'
j=json.loads(p[20:20+jn]);rest=p[20+jn:]
assert len(j['animations'])==3
out=dict(name='PortFilmDeployment',channels=[],samplers=[])
for a in j['animations']:
 assert len(a['channels'])==1
 u=a['channels'][0].copy();u['sampler']+=len(out['samplers']);out['channels'].append(u);out['samplers']+=a['samplers']
assert {x['target']['path'] for x in out['channels']}=={'translation','weights'}
j['animations']=[out]
z=json.dumps(j,separators=(',',':')).encode();z+=b' '*((-len(z))%4)
Path('test/port-film.glb').write_bytes(b'glTF'+struct.pack('<IIII',2,20+len(z)+len(rest),len(z),s)+z+rest)
