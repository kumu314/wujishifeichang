"""Blender 4.5 VSE: encode the original Godot frame buffer, no soundtrack."""
import bpy,sys
from pathlib import Path
src,dest=[Path(p).resolve() for p in sys.argv[sys.argv.index('--')+1:]]
frames=sorted(src.glob('*.jpg'))
assert len(frames)==1440
dest.parent.mkdir(exist_ok=True,parents=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.render.fps=24
s.render.resolution_x=1280
s.render.resolution_y=720
s.render.resolution_percentage=100
s.view_settings.view_transform='Standard'
s.frame_start=1;s.frame_end=len(frames)
s.render.image_settings.file_format='FFMPEG'
s.render.ffmpeg.format='MPEG4'
s.render.ffmpeg.codec='H264'
s.render.ffmpeg.constant_rate_factor='HIGH'
s.render.ffmpeg.ffmpeg_preset='GOOD'
s.render.ffmpeg.audio_codec='NONE'
s.render.filepath=str(dest)
editor=s.sequence_editor_create()
strip=editor.strips.new_image('In-engine replay',str(frames[0]),1,1)
for f in frames[1:]:strip.elements.append(f.name)
strip.frame_final_duration=len(frames)
bpy.ops.render.render(animation=True)
print('MP4',dest, dest.stat().st_size)

