"""Actual offline Chromium UI; call explicitly in CI; no synthetic browser claim."""
from pathlib import Path
import json,os,sys
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R.parent/'r02/qa'))
from test_examples import same,CASES,compute
def main():
 from playwright.sync_api import sync_playwright
 with sync_playwright() as p:
  browser=p.chromium.launch(**({'executable_path':os.environ['CHROMIUM_PATH']} if os.environ.get('CHROMIUM_PATH') else {}),args=['--no-sandbox'])
  page=browser.new_context(offline=True,accept_downloads=True).new_page(); errors=[];requests=[]
  page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((R/'student/simulations/Vision_AI_Interactive_Lab_KO_R03.html').as_uri())
  assert page.locator('#sim option').count()==23
  assert page.locator('#period option').count()==25
  checks=[]
  for c in CASES:
   page.select_option('#period',c['period']);page.fill('#predict','교육용 사전 예측')
   assert c['evidence'] in page.locator('#caseTask').inner_text()
   page.locator('#run').focus();page.keyboard.press('Enter')
   a=json.loads(page.locator('#result').inner_text());assert same(a[c['observe']],c['worked_expected'])
   assert '일치' in page.locator('#verdict').inner_text() and '불일치' not in page.locator('#verdict').inner_text()
   for key,val in c['change'].items():page.fill('#p_'+key,str(val))
   page.click('#run');q=json.loads(page.locator('#result').inner_text())
   b=compute(c['sim'],{**c['params'],**c['change']})
   assert same(q.get(c['observe']),b.get(c['observe'])) and q['status']==b['status']
   assert page.locator('#traceSteps .trace-item').count()>0
   page.fill('#interpret','관측 원인 확인');page.locator('#interpret').press('Tab')
   page.click('#reset');page.click('#run')
   assert same(json.loads(page.locator('#result').inner_text())[c['observe']],c['worked_expected'])
   checks.append(dict(period=c['period'],case=c['case'],baseline='PASS',mutation='PASS',restore='PASS',keyboard_run='PASS'))
  # Confirm all 23 direct selectors and model outputs render without script error.
  for n in range(1,24):
   page.select_option('#sim',f'SIM{n:02}');page.click('#run');assert page.locator('#traceSteps .trace-item').count()>0
   assert page.locator('#stageCode').inner_text().startswith('1 / ')
   if page.locator('#stageNext').is_enabled():
    page.click('#stageNext');assert page.locator('#stageCode').inner_text().startswith('2 / ')
    page.click('#stagePrev');assert page.locator('#stageCode').inner_text().startswith('1 / ')
  page.select_option('#sim','SIM19');page.click('#stageAuto');page.wait_for_function("document.getElementById('stageCode').textContent.startsWith('2 / ')");page.click('#stageAuto')
  with page.expect_download() as e:page.click('#export')
  records=json.loads(Path(e.value.path()).read_text());assert len(records)==24*3+23
  assert records[0]['period']=='P01' and records[0]['evidence']=='E01'
  assert records[1]['interpretation']=='관측 원인 확인'
  page.click('#resetAll')
  with page.expect_download() as e:page.click('#export')
  assert json.loads(Path(e.value.path()).read_text())==[]
  assert not errors,errors;assert not requests,requests
  out=dict(browser=browser.version,scope='Linux Chromium offline; no manufacturing/Windows',checks=checks,direct_sim_checks=23,step_controls=23,autoplay='PASS',external_requests=requests,pageerrors=errors,export_records=len(records),reset_all='PASS',keyboard='Enter operational; not full accessibility audit')
  (R/'qa/R03_P04_BROWSER_EVIDENCE.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print('24 baseline/mutation/restore + 23 direct + export/reset + keyboard PASS',browser.version)
  browser.close()
if __name__=='__main__':main()
