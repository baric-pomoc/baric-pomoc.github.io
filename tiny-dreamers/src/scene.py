"""Render setup shared by everything."""
from lib import *
import addon_utils
def reset(w=1080,h=1920,spp=12,scale=100):
    bpy.ops.wm.read_factory_settings(use_empty=True);addon_utils.enable('cycles')
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=spp;c.use_adaptive_sampling=False
    c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.denoising_prefilter='FAST'
    c.max_bounces=5;c.diffuse_bounces=2;c.glossy_bounces=2;c.transmission_bounces=2;c.transparent_max_bounces=6;c.sample_clamp_indirect=3;c.sample_clamp_direct=8
    c.use_fast_gi=True;c.fast_gi_method='REPLACE';c.ao_bounces_render=1;c.caustics_reflective=False;c.caustics_refractive=False;s.cycles_curves.shape='RIBBONS';s.cycles_curves.subdivisions=2
    s.render.use_persistent_data=True;s.render.resolution_x=w;s.render.resolution_y=h;s.render.resolution_percentage=scale;s.render.fps=30
    s.view_settings.view_transform='Khronos PBR Neutral';s.view_settings.exposure=.22
    s.render.image_settings.file_format='PNG'
    if s.world is None: s.world=bpy.data.worlds.new('W')
    s.world.light_settings.distance=1.5
    cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));s.collection.objects.link(cam);s.camera=cam;cam.data.sensor_fit='VERTICAL';cam.data.sensor_height=24
    return s,cam
def aim(cam,pos,tgt,fov=28,roll=0,focus=None,fstop=None):
    cam.location=pos;d=Vector(tgt)-Vector(pos);q=d.to_track_quat('-Z','Y');cam.rotation_euler=(q.to_matrix()@Matrix.Rotation(roll,3,'Z')).to_euler()
    cam.data.lens=12/math.tan(math.radians(fov)/2)
    cam.data.dof.use_dof=fstop is not None
    if fstop: cam.data.dof.focus_distance=(Vector(focus if focus is not None else tgt)-Vector(pos)).length;cam.data.dof.aperture_fstop=fstop
def light(kind,loc,energy,col=(1,1,1),size=1,rot=None,tgt=None):
    l=bpy.data.lights.new('l',kind);l.energy=energy;l.color=col
    if kind=='SUN': l.angle=size
    elif kind=='AREA': l.size=size
    o=bpy.data.objects.new('l',l);bpy.context.scene.collection.objects.link(o);o.location=loc
    if tgt is not None: o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    return o
def studio(s):
    N=s.world.node_tree.nodes if s.world.use_nodes or True else None
    s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.75,.82,.92,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.55
    light('SUN',(0,0,3),3.2,(1,.93,.82),.15,tgt=None,loc=(0,0,3)) if False else None
    light('SUN',(-1.5,-2.5,3),3.0,(1,.93,.82),.2,tgt=(0,0,.5));light('AREA',(1.5,1.2,1.8),25,(1,.9,.75),.8,tgt=(0,0,.7))
    g=mesh_obj('g',[(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)],mat('gr','#c9ccd0',rough=.9))
