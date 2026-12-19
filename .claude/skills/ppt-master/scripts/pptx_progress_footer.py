"""Create a separate PPTX with editable current/total footers in visible order."""
import argparse
import hashlib
import posixpath
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

NS={"p":"http://schemas.openxmlformats.org/presentationml/2006/main","a":"http://schemas.openxmlformats.org/drawingml/2006/main","r":"http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
for k,v in NS.items(): ET.register_namespace(k,v)
Q=lambda q:"{"+NS[q.partition(":")[0]]+"}"+q.partition(":")[2]
MARK="SlideMaster Progress Footer"
def footer(i,x,y,w,h,label,pt=11, light=False):
 color = 'FFFFFF' if light else '314963'
 return ET.fromstring(f'''<p:sp xmlns:p="{NS['p']}" xmlns:a="{NS['a']}">
 <p:nvSpPr><p:cNvPr id="{i}" name="{MARK}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>
 <p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{w}" cy="{h}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/><a:ln><a:noFill/></a:ln></p:spPr>
 <p:txBody><a:bodyPr lIns="0" rIns="0" tIns="0" bIns="0" anchor="ctr" wrap="none"/><a:lstStyle/>
 <a:p><a:pPr algn="r"/><a:r><a:rPr lang="en-US" sz="{pt*100}" b="1"><a:solidFill><a:srgbClr val="{color}"/></a:solidFill><a:latin typeface="Arial"/></a:rPr><a:t>{label}</a:t></a:r></a:p></p:txBody></p:sp>''')
def text(shape): return "".join(t.text or "" for t in shape.findall(".//a:t",NS))
def rect(shape):
 t=shape.find("p:spPr/a:xfrm",NS)
 if t is None:return None
 a,b=t.find("a:off",NS),t.find("a:ext",NS)
 if a is None or b is None:return None
 return (int(a.attrib["x"]),int(a.attrib["y"]),int(b.attrib["cx"]),int(b.attrib["cy"]))
def insert(source,dest,replace_legacy=False,light_pages=(),legacy_counters=()):
 if source.resolve()==dest.resolve() or dest.exists():
  raise ValueError("Select a different, nonexistent output file")
 explicit=dict(legacy_counters)
 if len(explicit)!=len(legacy_counters) or (explicit and replace_legacy):
  raise ValueError('Use unique explicit legacy counters or legacy auto-match, not both')
 old=hashlib.sha256(source.read_bytes()).hexdigest()
 with ZipFile(source) as zin:
  pres=ET.fromstring(zin.read("ppt/presentation.xml"))
  rels=ET.fromstring(zin.read("ppt/_rels/presentation.xml.rels"))
  targets={r.get("Id"):r.get("Target") for r in rels if (r.get("Type") or "").endswith("/slide") and r.get("TargetMode")!="External"}
  paths=[posixpath.normpath(posixpath.join("ppt",targets[x.attrib[Q("r:id")]])) for x in pres.findall("p:sldIdLst/p:sldId",NS)]
  if len(set(paths))!=len(paths) or any(not p.startswith("ppt/slides/") for p in paths):raise ValueError("Unexpected slide path set")
  missing=set(explicit)-{posixpath.basename(p) for p in paths}
  if missing:raise ValueError('Explicit legacy counter names a slide not in the presentation')
  roots=[(p,ET.fromstring(zin.read(p))) for p in paths]
  visible=sum(r.get("show") not in ("0","false") for _,r in roots)
  if not visible:raise ValueError("No visible slides")
  if any(p<1 or p>visible for p in light_pages):raise ValueError("Light footer slide index is outside the visible sequence")
  dims=pres.find("p:sldSz",NS)
  sw,sh=int(dims.attrib["cx"]),int(dims.attrib["cy"])
  if min(sw,sh)<300*12700:raise ValueError("Unsupported unusually small slide")
  x,y,w,h=(round(sw*.855),round(sh*.950),round(sw*.098),round(sh*.032))
  changes={};n=0;previous=0
  for path,r in roots:
   shown=r.get("show") not in ("0","false")
   n+=shown
   st=r.find("p:cSld/p:spTree",NS)
   if st is None:raise ValueError(f"No shape tree: {path}")
   desired=explicit.get(posixpath.basename(path))
   exact=[]
   remove=[]
   for s in st.findall("p:sp",NS):
    cp=s.find("p:nvSpPr/p:cNvPr",NS)
    if cp is not None and cp.get("name")==MARK:remove.append(s); continue
    q=rect(s); t=text(s).strip()
    if not (q and q[0]>=sw*.90 and q[1]>=sh*.93 and q[2]<=sw*.05):continue
    if desired is not None and cp is not None and (cp.get('id'),t)==desired:exact.append(s)
    elif replace_legacy and shown and t in {str(n),str(n).zfill(2)}:exact.append(s)
   if (desired is not None and len(exact)!=1) or len(exact)>1:
    raise ValueError(f'Legacy counter not uniquely identified: {path}')
   remove.extend(exact);previous+=len(exact)
   if not shown and not remove:continue
   for s in remove:st.remove(s)
   if shown:
    for s in st.findall("p:sp",NS):
     q=rect(s)
     if q and text(s).strip() and q[0]<x+w and q[0]+q[2]>x and q[1]<y+h and q[1]+q[3]>y:
      raise ValueError(f"Proposed footer overlaps existing slide text on visible slide {n}")
    i=1+max((int(k.get("id","0")) for k in st.iter(Q("p:cNvPr"))),default=0)
    shape=footer(i,x,y,w,h,f"{n}/{visible}",light=n in light_pages)
    ext=st.find("p:extLst",NS)
    if ext is None:st.append(shape)
    else:st.insert(list(st).index(ext),shape)
   changes[path]=ET.tostring(r,encoding="utf-8",xml_declaration=True)
  with ZipFile(dest,"x") as zout:
   for info in zin.infolist():zout.writestr(info,changes[info.filename] if info.filename in changes else zin.read(info))
 with ZipFile(dest) as z:
  pieces=[ET.fromstring(z.read(p)) for p in paths]
  seen=[text(s) for r in pieces for s in r.findall("p:cSld/p:spTree/p:sp",NS)
        if (k:=s.find("p:nvSpPr/p:cNvPr",NS)) is not None and k.get("name")==MARK]
 assert seen==[f"{j}/{visible}" for j in range(1,visible+1)]
 assert old==hashlib.sha256(source.read_bytes()).hexdigest()
 return visible,previous
def counter_arg(value):
 m=re.fullmatch(r'(slide[0-9]+\.xml):([1-9][0-9]*)=([0-9]+)',value)
 if m is None:raise argparse.ArgumentTypeError('Expected slide4.xml:17=04')
 slide,shape,label=m.groups()
 return slide,(shape,label)

if __name__=="__main__":
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument("source",type=Path);parser.add_argument("output",type=Path)
 parser.add_argument("--replace-legacy-counters",action="store_true",help="For known masters with simple numeric bottom-right slide labels only")
 parser.add_argument('--light-on-slide',type=int,action='append',default=[],help='Visible page with a dark footer background; repeat as needed')
 parser.add_argument('--legacy-counter',type=counter_arg,action='append',default=[],help='Exact slide part, shape ID and old label (e.g. slide4.xml:17=04); repeat as needed')
 a=parser.parse_args(); n,k=insert(a.source,a.output,a.replace_legacy_counters,a.light_on_slide,a.legacy_counter)
 print(f"Verified {n} editable footers; {k} legacy counters replaced; source unchanged.")
