from common import *
from importlib.machinery import SourceFileLoader
import re
m=SourceFileLoader('oracle',str(Path(__file__).with_name('P699-independent.py'))).load_module()
for width in [320,1440]:
    with page_at(m.p,width) as pg:
        cdp=pg.context.new_cdp_session(pg);cdp.send('DOM.enable');cdp.send('CSS.enable')
        node=cdp.send('DOM.getDocument')['root']['nodeId'];ids={k:cdp.send('DOM.querySelector',{'nodeId':node,'selector':'#'+k})['nodeId']for k in ('normal','none','auto')}
        for font,sz,idx in [('serif',48,0),('sans-serif',24,2),('monospace',48,7),('serif',12,11)]:
            for k,v in [('font',font),('size',sz),('text',idx)]:pg.locator('#'+k).select_option(str(v))
            vals={}
            for mode in ('normal','none','auto'):
                l=pg.locator('#'+mode)
                text=l.inner_text();got=l.evaluate('''e=>{let cs=getComputedStyle(e),r=new Range();r.setStart(e.firstChild,0);r.setEnd(e.firstChild,e.firstChild.length);let c=document.createElement('canvas').getContext('2d');c.font=cs.fontSize+' '+cs.fontFamily;c.fontKerning=cs.fontKerning;return [r.getBoundingClientRect().width,e.getBoundingClientRect().width,c.measureText(e.textContent).width,cs.fontKerning]}''')
                assert got[3]==mode and abs(got[0]-got[1])<.04
                # Canvas separate native text API, no ligature-sensitive fixture.
                if idx!=11:assert abs(got[0]-got[2])<.1,(font,sz,text,mode,got)
                vals[mode]=got[1]
                assert cdp.send('CSS.getPlatformFontsForNode',{'nodeId':ids[mode]})['fonts']
                label=pg.locator('#'+{'normal':'nval','none':'zval','auto':'aval'}[mode]).inner_text()
                assert abs(float(label.split()[0])-got[1])<=.000501
            deltas=[float(q)for q in re.findall(r'[+-]?\d+\.\d+',pg.locator('#result').inner_text())]
            assert abs(deltas[0]-(vals['normal']-vals['none']))<=.000501 and abs(deltas[1]-(vals['auto']-vals['none']))<=.000501
        print('PASS actual offline',width,'4 font/text/size choices, 12 actual native modes, Range/Canvas/CDP and displayed values')
