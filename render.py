"""Python 3.12. Install with python3 -m pip install cadquery==2.7.0 plotly==7.3.0
Run python3 render.py ZOD-M1.step (optionally append more aligned STEP files).
Writes a standalone HTML viewer alongside the first STEP file.
"""
import sys
from pathlib import Path
import cadquery as cq
import plotly.graph_objects as go
paths = list(map(Path,sys.argv[1:] or ['ZOD-M1.step']))
fig=go.Figure()
groups=[]
for path in paths:
    for shape,name,loc,color in cq.Assembly.load(str(path)):
        bits=name.split('/')
        key=bits[min(1,len(bits)-1)]
        group={'Front':'Front housing','Rear':'Rear cover','ZOD-TouchDisplay2-5in':'5-inch display','ZOD-CameraModule3-Standard':'Camera','Pi5':'Raspberry Pi 5','ActiveCooler':'Active cooler','AI_HAT_Plus_2':'AI HAT+ 2','HAT_Heatsink':'HAT heatsink'}.get(key,key)
        if len(paths)>1:group=path.stem+' / '+group
        v,t=shape.moved(loc).tessellate(.035,.16)
        if not t:continue
        x,y,z=zip(*[(p.z,p.x,-p.y) for p in v])
        i,j,k=zip(*t)
        rgb=color.toTuple() if color else (.60,.66,.71)
        paint='#%02x%02x%02x'%tuple(round(a*255) for a in rgb[:3])
        if not color and 'land' in name.lower():paint='#d3a14c'
        fig.add_trace(go.Mesh3d(x=x,y=y,z=z,i=i,j=j,k=k,color=paint,
            name=group,legendgroup=group,showlegend=group not in groups,
            visible='legendonly' if key=='Rear' else True,
            hovertemplate=bits[-1]+'<extra></extra>',flatshading=True,
            lighting=dict(ambient=.64,diffuse=.8,specular=.21)))
        groups.append(group)
print(len(groups),list(dict.fromkeys(groups)))
def preset(label,eye,hide):
    return dict(label=label,method='update',args=[dict(visible=['legendonly' if any(g.endswith(h) for h in hide) else True for g in groups]),{'scene.camera.eye':dict(zip('xyz',eye))}])
fig.update_layout(title='Local CAD     ·     Assembly inspection',font=dict(family='Arial',color='#183d40'),
    margin=dict(l=8,r=10,b=40,t=105),paper_bgcolor='#f5f7f6',
    scene=dict(aspectmode='data',xaxis=dict(visible=False),yaxis=dict(visible=False),zaxis=dict(visible=False),
    camera=dict(eye=dict(x=.65,y=1.65,z=.64),projection=dict(type='orthographic'))),
    legend=dict(title_text='Click a module to toggle',groupclick='togglegroup',itemsizing='constant',y=.9),
    updatemenus=[dict(type='buttons',direction='right',x=0,y=1.08,xanchor='left',buttons=[
    preset('Inside',(.65,1.65,.64),['Rear cover']),preset('Front',(0,-1.8,0),[]),
    preset('Closed',(-1.1,-1.45,.6),[]),preset('Electronics',(.75,1.6,.8),['Rear cover','Front housing'])])],
    annotations=[dict(text='Drag to rotate   /   Scroll to zoom   /   Camera icon saves PNG',showarrow=False,xref='paper',yref='paper',x=0,y=-.045)])
target=paths[0].with_name(paths[0].stem+"-Viewer.html")
print(target)
fig.write_html(target,include_plotlyjs=True,config=dict(displaylogo=False,scrollZoom=True,toImageButtonOptions=dict(scale=2)))
