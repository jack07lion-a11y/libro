"""python3 finish_lib.py a.blend ... : turns the exported libraries into ordinary files that open on their own scene"""
import bpy,sys,os
for f in sys.argv[1:]:
    n=os.path.basename(f)[:-6]; bpy.ops.wm.read_factory_settings(use_empty=True)
    with bpy.data.libraries.load(f) as (a,b): b.scenes=[n]
    s=bpy.data.scenes[n]; print(bpy.context.window, end=' ')
    if bpy.context.window: bpy.context.window.scene=s
    [bpy.data.scenes.remove(x) for x in list(bpy.data.scenes) if x!=s]
    g=f+'.m.blend'; bpy.ops.wm.save_as_mainfile(filepath=g,compress=True); os.replace(g,f); 
    bpy.ops.wm.open_mainfile(filepath=f); print(n,bpy.context.scene.name,len(bpy.context.scene.objects),[c.asset_data is not None for c in bpy.data.collections][:2],[i.name for i in bpy.data.images if i.source=='FILE' and not i.packed_file],round(os.path.getsize(f)/1e6,1),flush=True)
