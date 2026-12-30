from pathlib import Path
from playwright.sync_api import sync_playwright
import os,math,sys,xml.etree.ElementTree as ET
root=Path(sys.argv[1]).resolve()
ns={'s':'http://www.w3.org/2000/svg'}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN'),args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
 errors=[];external=[]
 pg.on('pageerror',lambda e:errors.append(str(e)))
 pg.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
 pg.goto((root/'index.html').as_uri())
 pg.locator('#n').select_option('3');pg.locator('#mirror').check();pg.locator('#repeat').select_option('4');pg.locator('#undo').click();assert pg.locator('#repeat').input_value()=='1';assert pg.locator('#preview polygon').count()==6;pg.locator('#repeat').select_option('4')
 assert pg.locator('#preview polygon').count()==96
 pg.locator('#angle').fill('');pg.locator('#radius').fill('0.4');before=pg.locator('#preview').inner_html()
 pg.locator('#apply').click();assert '坐标须' in pg.locator('#msg').inner_text();assert pg.locator('#preview').inner_html()==before
 # exact endpoint of half sector, radius 1: at angle pi/n. Geometry independent.
 pg.locator('#angle').fill('1');pg.locator('#radius').fill('1');pg.locator('#apply').click()
 point=pg.locator('#preview polygon').first.get_attribute('points').split()[0]
 x,y=map(float,point.split(','));assert abs(x-50)<1e-4 and abs(y-50*math.sqrt(3))<1e-4,(x,y)
 # repeat export contains sixteen tiles, each three rotation pairs, first polar coordinate.
 with pg.expect_download() as d:pg.locator('#export').click()
 svg=ET.parse(d.value.path()).getroot();tiles=svg.findall('s:g',ns);assert len(tiles)==16 and svg.attrib['viewBox']=='0 0 960 960'
 assert len(svg.findall('.//s:polygon',ns))==96
 one=tiles[0];groups=one.findall('s:g',ns);assert len(groups)==6
 assert {g.attrib['transform'] for g in groups}=={'rotate(0)','rotate(0) scale(1 -1)','rotate(120)','rotate(120) scale(1 -1)','rotate(240)','rotate(240) scale(1 -1)'}
 assert tiles[-1].attrib['transform']=='translate(840 840)'
 pg.locator('#mirror').uncheck();assert pg.locator('#preview polygon').count()==48
 for _ in range(20):
  if pg.locator('#del').is_enabled():pg.locator('#del').click()
 assert pg.locator('#edit circle').count()==3 and pg.locator('#del').is_disabled()
 assert not external,external;assert not errors,errors
 assert pg.evaluate('document.documentElement.scrollWidth===innerWidth')
 pg.screenshot(path=str(Path(__file__).resolve().parent/'p40-independent-mobile.png'),full_page=True)
 b.close()
print('P40 independent browser: D3 4x4 (96 polygons), C3 4x4 (48), 60deg endpoint coordinate, XML transforms, last tile translation, blank rejection, min vertex and mobile/no network PASS')
