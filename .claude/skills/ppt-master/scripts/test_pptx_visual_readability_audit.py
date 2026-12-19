from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from pptx_visual_readability_audit import inspect
xml = '''<p:sld xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><p:sp>
<p:txBody><a:bodyPr><a:normAutofit/></a:bodyPr><a:lstStyle><a:lvl2pPr><a:defRPr sz="2200"/></a:lvl2pPr></a:lstStyle>
<a:p><a:pPr><a:defRPr sz="1700"/></a:pPr><a:r><a:rPr sz="3000"/><a:t>Title</a:t></a:r><a:r><a:t>Small body</a:t></a:r></a:p>
<a:p><a:pPr lvl="1"/><a:r><a:t>List body</a:t></a:r></a:p><a:p><a:r><a:t>Unknown</a:t></a:r></a:p></p:txBody></p:sp>
<p:sp><p:nvSpPr><p:nvPr><p:ph type="ftr"/></p:nvPr></p:nvSpPr><p:txBody><a:p><a:fld><a:rPr sz="1000"/><a:t>Footer</a:t></a:fld></a:p></p:txBody></p:sp>
<a:tc><a:txBody><a:p><a:r><a:rPr sz="1800"/><a:t>Table</a:t></a:r></a:p></a:txBody></a:tc></p:sld>'''
with TemporaryDirectory() as temp:
    path = Path(temp) / "fixture.pptx"
    with ZipFile(path, "w") as pack:
        pack.writestr("ppt/slides/slide10.xml", xml)
        pack.writestr("ppt/slides/slide2.xml", xml)
    r = inspect(path, 21)
    assert [x["slide_part"] for x in r["slides"]] == [2, 10]
    x = r["slides"][0]
    assert (x["content_runs"], x["below_target"], x["below_18pt"],
            x["unresolved"], x["autofit_bodies"], x["secondary_runs"],
            x["min_resolved_pt"]) == (5, 2, 1, 1, 1, 1, 17), x
    assert inspect(path, 30)["slides"][0]["below_target"] == 3
    assert "Small body" not in str(r)
print("PASS: main text, table, footer, defaults, unknown, autofit, target, ordering and no text output")
