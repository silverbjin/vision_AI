"""Run explicitly with python qa/test_simulations.py (requires installed Playwright+Chromium)."""
from pathlib import Path
import json,os
R=Path(__file__).resolve().parents[1]
def main():
 from playwright.sync_api import sync_playwright
 with sync_playwright() as p:
  browser=p.chromium.launch(**({'executable_path':os.environ['CHROMIUM_PATH']} if os.environ.get('CHROMIUM_PATH') else {}),args=['--no-sandbox'])
  c=browser.new_context(offline=True,accept_downloads=True)
  page=c.new_page(); errors=[]; requests=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
  f=R/'student/simulations/Vision_AI_Interactive_Lab_KO_R01.html'
  assert f.exists(),'simulation artifact missing'
  page.goto(f.as_uri())
  def sim(i,params):return page.evaluate('([i,p])=>simulate(i,p)',[i,params])
  checks=[
   ('SIM01',{'r':10,'g':20,'b':30,'swap':1},'chw',[30,20,10]),
   ('SIM02',{'pixel':255,'mean':.5,'std':.5},'normalized',1),
   ('SIM03',{'stride':1,'kernel':1},'output',[[12,16],[24,28]]),
   ('SIM04',{'a':1,'b':2,'c':3,'d':4,'mode':0},'pooled',4),
   ('SIM05',{'x':2,'y':3,'wx':2,'wy':1,'p':1,'q':2},'output',10),
   ('SIM06',{'x':-1,'kind':0},'gradient',0),
   ('SIM07',{'p':1,'y':1},'loss',0),
   ('SIM08',{'x':4,'lr':.5,'n':1},'x',0),
   ('SIM09',{'w':2,'g':3,'lr':.5,'freeze':1},'updated',2),
   ('SIM10',{'epoch':4},'train',.2),
   ('SIM11',{'leak':1},'valid',False),
   ('SIM12',{'x':1,'width':5,'flip':1},'output',3),
   ('SIM13',{'tp':0,'tn':0,'fp':0,'fn':0,'review':16,'error':0},'recall',None),
   ('SIM14',{'score':.6,'lo':.4,'hi':.6,'invalid':0},'decision','NG'),
   ('SIM15',{'dx':0},'iou',1),
   ('SIM16',{'threshold':.3,'shift':0},'kept',['A']),
   ('SIM17',{'score':.2,'valid':0},'decision','ERROR'),
   ('SIM18',{'shift':0,'noise':0},'scores',[.1,.2,.8,.9])]
  out=[]
  for i,params,key,want in checks:
   v=sim(i,params); assert v[key]==want,(i,v,want)
   page.locator('#sim').select_option(i)
   page.locator('#predict').fill('변경 결과 예측')
   for k,val in params.items(): page.locator('#p_'+k).fill(str(val))
   page.locator('#run').click(); observed=json.loads(page.locator('#result').inner_text());assert observed[key]==want,(i,observed,want)
   page.locator('#reset').click()
   with page.expect_download() as d: page.locator('#export').click()
   data=json.loads(Path(d.value.path()).read_text());assert data and data[-1]['id']==i and data[-1]['result'][key]==want
   out.append({'id':i,'model':'PASS','browser':'PASS','scope':'one literal calculation; input/run/reset/export'})
  for i,params in [('SIM15',{'dx':-1,'width':0}),('SIM14',{'score':.5,'lo':.8,'hi':.2,'invalid':0}),('SIM02',{'pixel':1,'mean':0,'std':0})]:
   assert sim(i,params)['status']=='ERROR'
  assert not errors,errors;assert not requests,requests
  page.locator('#level').select_option('advanced');page.locator('#resetAll').click()
  with page.expect_download() as d:page.locator('#export').click()
  assert json.loads(Path(d.value.path()).read_text())==[]
  (R/'qa/simulation_browser_qa.json').write_text(json.dumps({'browser':browser.version,'scope':'Linux Chromium offline, not Colab/Windows','tests':out,'external_requests':requests,'pageerrors':errors,'keyboard_accessibility':'NOT_RUN','full_size_human_review':'NOT_RUN'},ensure_ascii=False,indent=2))
  print((R/'qa/simulation_browser_qa.json').read_text())
  print('18/18 calculation and browser interaction; 3 invalid cases; zero remote requests',browser.version)
  browser.close()
if __name__=='__main__':main()
