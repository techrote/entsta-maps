import bpy as b
from pathlib import Path
s=b.context.scene
assert len(s.view_layers)==2
s.use_nodes=False;s.view_layers['Distant limb'].use=False
s.render.film_transparent=True
for cam,n in [('01 Crosswind broadside','hero'),('02 Port watch oblique','watch')]:
 s.camera=b.data.objects[cam];s.render.filepath=str(Path(n+'-foreground.png').resolve());b.ops.render.render(write_still=True)
