"""Regression for numbered footers on hidden, reordered and dark slides."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Inches

from pptx_progress_footer import MARK, counter_arg, insert


def build(path):
    p=Presentation()
    p.slide_width=Inches(13.333)
    p.slide_height=Inches(7.5)
    for index in range(1,5):
        s=p.slides.add_slide(p.slide_layouts[6])
        if index==2:
            s._element.set('show','0')
        if index==4:
            s.background.fill.solid()
            s.background.fill.fore_color.rgb=RGBColor.from_string('102846')
        s.shapes.add_textbox(Inches(1), Inches(1), Inches(2), Inches(1)).text=f'Content {index}'
        s.shapes.add_textbox(Inches(12.18), Inches(7.18), Inches(.33), Inches(.20)).text=f'{index:02}'
        s.shapes.add_textbox(Inches(10.0), Inches(7.10), Inches(.25), Inches(.20)).text='25'
    order=p.slides._sldIdLst
    order.insert(1,order[-1])
    p.save(path)


class ProgressFooterRegression(unittest.TestCase):
    def test_reorder_hidden_dark_and_nonfooter(self):
        with TemporaryDirectory() as d:
            src,out,out2=(Path(d)/name for name in ('source.pptx','out.pptx','out2.pptx'))
            build(src)
            before=sha256(src.read_bytes()).digest()
            with self.assertRaisesRegex(ValueError,'overlaps existing slide text on visible slide 2'):
                insert(src,out,replace_legacy=True,light_pages=(2,))
            self.assertFalse(out.exists())
            selectors=tuple(counter_arg(f'slide{i}.xml:3={i:02}') for i in range(1,5))
            with self.assertRaisesRegex(ValueError,'not uniquely identified'):
                insert(src,out,legacy_counters=selectors[:3]+(counter_arg('slide4.xml:3=05'),))
            self.assertFalse(out.exists())
            with self.assertRaisesRegex(ValueError,'not uniquely identified'):
                insert(src,out,legacy_counters=selectors[:3]+(counter_arg('slide4.xml:2=04'),))
            self.assertFalse(out.exists())
            self.assertEqual(insert(src,out,light_pages=(2,),legacy_counters=selectors),(3,4))
            deck=Presentation(out)
            for slide,old,label in zip(deck.slides,(1,4,2,3),('1/3','2/3',None,'3/3')):
                self.assertEqual([s.text for s in slide.shapes if s.name!=MARK],
                                 [f'Content {old}','25'])
                foot=[s for s in slide.shapes if s.name==MARK]
                self.assertEqual([s.text for s in foot],[label] if label else [])
                if foot:
                    rgb=foot[0].text_frame.paragraphs[0].runs[0].font.color.rgb
                    self.assertEqual(str(rgb),'FFFFFF' if old==4 else '314963')
            self.assertEqual(deck.slides[2]._element.get('show'),'0')
            self.assertEqual(insert(out,out2,light_pages=(2,)),(3,0))
            self.assertEqual(sha256(src.read_bytes()).digest(),before)


if __name__=='__main__':
    unittest.main()
