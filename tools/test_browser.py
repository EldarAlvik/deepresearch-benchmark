"""Optional headless offline integration tests. Requires Playwright and Chromium or Chrome."""
from pathlib import Path
import sys, argparse, json, shutil, io
from zipfile import ZipFile
from playwright.sync_api import sync_playwright
from verify import RELEASE, check, out_of_ten, F

ROOT=Path(__file__).resolve().parents[1]
def exercise(root,all_sizes=True):
    root=root.resolve()
    with ZipFile(root/"data"/RELEASE)as z:
        res=json.loads(z.read("Results.json"))
    errors=[]; requests=[];overflow=[]
    sizes=[1440,1024,868,768,650,390,320]if all_sizes else [1340,360]
    with sync_playwright()as pw:
        opts={"headless":True,"args":["--disable-background-networking","--disable-sync","--disable-gpu","--disable-component-update"]}
        if not Path(pw.chromium.executable_path).is_file():opts["channel"]="chrome"
        br=pw.chromium.launch(**opts)
        p=br.new_page(offline=True,viewport={"width":1360,"height":900},accept_downloads=True)
        p.set_default_timeout(6000)
        p.on("pageerror",lambda e:errors.append(repr(e)))
        p.on("console",lambda m:errors.append(m.text[:250]) if m.type=="error"else None)
        p.on("request",lambda r:requests.append(r.url[:200]) if not r.url.startswith(("file:","data:"))else None)
        def go(path):
            p.goto(root.as_uri()+"/"+path,wait_until="load")
            p.evaluate("document.fonts.ready")
            p.evaluate("()=>new Promise(ok=>requestAnimationFrame(()=>requestAnimationFrame(()=>ok(true))))")
        def screen(path,width):
            p.set_viewport_size({"width":width,"height":900})
            bad=p.evaluate("""()=>{
              const items=Array.from(document.querySelectorAll('body *')).filter(e=>{
                if(e.closest('.scroll, .article .scroll, .rankbox, .logo, .skip, .hero-band, .sr, .claim:not([open]) .excerpt, #file, .file-verifier label, .rail, table')||!e.getClientRects().length)return false;
                return e.getBoundingClientRect().right>innerWidth+1;
              }).slice(0,3).map(x=>x.tagName+'.'+x.className);
              const shifted=document.documentElement.scrollWidth-innerWidth;
              const box=document.querySelector('.rankbox');
              if(box&&box.scrollWidth-box.clientWidth>2)items.push('ranking '+(box.scrollWidth-box.clientWidth));
              if(![...document.images].every(x=>x.naturalWidth>0))items.push('image');
              return [shifted,items];
            }""")
            if bad[0]>1 or bad[1]:overflow.append((path,width,bad))
        def see(el):
            return p.locator(el).first.text_content().strip()
        def verify_state():
            check(not errors,"Page errors "+str(errors[:5]))
            check(not requests,"Unexpected network requests "+str(requests[:3]))
        examples=["index.html","overview.html","about.html","example.html","topics.html","topic-03.html","topic-06.html","topic-13.html","preference.html","openai.html","google.html","anthropic.html","verify.html","methods.html","study.html","reviewer-study.html","topic-guide.html","summary.html","advanced.html","report-EA7926F1.html#H31-C2","report-6D2CE654.html#O31-S1","report-7370676A.html#H32-grades"]
        if all_sizes:
            examples.extend(sorted(q.name for q in root.glob("*.html")if not any(a.startswith(q.name)for a in examples)))
        n=0
        for name in examples:
            go(name)
            for w in sizes if n<22 else [390,1280]:
                screen(name,w)
            n+=1
        print("Layout sweep",n,"page visits. Overflow issues",len(overflow),str(overflow[:9]),flush=True)
        verify_state()
        p.set_viewport_size({"width":390,"height":820})
        go("index.html")
        p.locator(".hamburger").click()
        check(p.locator("#nav").is_visible(),"Mobile nav")
        p.keyboard.press("Escape")
        check(not p.locator("#nav").is_visible(),"Close nav")
        p.set_viewport_size({"width":1280,"height":820})
        check(p.locator('main a[href="agent.json"]').count()>=1,"JSON discovery")
        p.locator('main a[href="overview.html"]').click()
        check(p.url.endswith("overview.html"),"Overview route")
        cuts={"primary":("overall","primary"),"secondary":("overall","secondary"),"combined":("overall","combined"),
              "all_individual":("overall","all_individual"),"reliability":("reliability","primary"),
              "no_citation":("no_citation","primary"),"practical":("practical","primary"),"equal":("equal","primary")}
        for tag in ("matched-15","shared-5"):
            p.locator('[data-panel="'+tag+'"]').click()
            for cut,(metric,view)in cuts.items():
                p.select_option("#measure",cut)
                rows=p.locator("#rank-view tbody tr").evaluate_all("rs=>rs.map(r=>[r.dataset.family,r.querySelector('.score b').textContent,r.querySelector('.impact').textContent])")
                pan=res["panels"][tag]["scores"]
                points=pan[metric][view]
                side=pan["overall" if metric=="reliability"else"reliability"][view]["mean"]
                expect=[[k,out_of_ten(F(points["mean"][k])),out_of_ten(F(side[k]))]for tier in points["ranking"]for k in tier]
                check(rows==expect,"Wrong ranking "+str((tag,cut,rows,expect)))
                screen(cut,380)
                p.set_viewport_size({"width":1280,"height":820})
        p.locator(".ranks .score").first.click()
        check(p.url.endswith("openai.html"),"Open profile")
        go("topics.html")
        p.select_option("#scope","shared")
        check(p.locator(".topic-line:visible").count()==5,"Matched topic filter")
        p.select_option("#scope","changed")
        check(p.locator(".topic-line:visible").count()==7,"Changed topic filter")
        p.fill("#topic-search","NO-HITS-EXPECTED")
        check(p.locator("#empty").is_visible(),"No matches")
        p.click("#clear-search")
        p.fill("#topic-search","7370676a")
        check(see("#match-count")=="1 topic · 3 reports","Topic find")
        p.locator(".topic-line:visible").click()
        check(p.url.endswith("topic-08.html"),"Topic route")
        p.locator('a[href="report-7370676A.html#H32"]').click()
        p.wait_for_selector("#H32[open]")
        p.locator("#H32-checks>summary").click()
        p.select_option("#H32-checks .kind","required")
        check(p.locator("#H32-checks .claim:visible").count()==15,"Required sample")
        p.fill("#H32-checks .claim-text","NO-HITS-EXPECTED")
        check(p.locator("#H32-checks .claim:visible").count()==0,"No hits")
        go("report-EA7926F1.html#H31-C2")
        check(p.locator("#H31-C2[open] .work").count()>=2,"Linked check")
        p.fill("#H31-checks .claim-text","90002-6")
        check(p.locator("#H31-C2").is_visible(),"Find DOI")
        go("preference.html")
        for k in ("adjusted","adjusted_third","raw"):
            p.click('[data-gap-mode="'+k+'"]')
            check(p.locator('[data-gap-panel="'+k+'"]:visible .gap-line').count()==6,"Preference controls")
        go("example.html")
        check(see("#precision")=="8.04%","Worked example")
        p.click('[data-density="5000"]')
        check(see("#precision")=="80.00%","Balanced test")
        p.evaluate("()=>{get('fpr').value='0';get('fpr').oninput()}")
        check(see("#precision")=="100.00%","False positive adjustment")
        p.click('[data-density="214"]')
        check(see("#precision")=="8.04%","Restore example")
        go("verify.html?provider=google&topic=06#trace")
        check(see("#trace-status").startswith("Matched all 222"),"Client ledger")
        check(p.input_value("#trace-provider")=="Google" and p.input_value("#trace-topic")=="06","Deep link")
        count=p.evaluate("""()=>{
           let c=0;
           for(const t of ['shared-5','matched-15']){
            const a=get('trace-panel');a.value=t;a.onchange();
            for(const p of Array.from(get('trace-provider').options,o=>o.value)){
             get('trace-provider').value=p;
             for(const cond of ['individual','comparative']){
              get('trace-cond').value=cond;
              for(const o of Array.from(get('trace-topic').options,x=>x.value)){
               get('trace-topic').value=o; get('trace-topic').onchange();
               if(get('math').querySelectorAll('tbody tr').length!==(o==='03'?52:26))throw Error('terms');
               if(get('math').querySelectorAll('button[aria-pressed=true]')[0].dataset.trace!==o)throw Error('trace');
               c++
              }
             }
            }
           }
           return c
        }""")
        check(count==90,"Trace coverage")
        p.set_input_files("#file",str(root/"data"/RELEASE))
        p.wait_for_selector("#hash-result.pass")
        p.set_input_files("#file",{"name":"modified.zip","mimeType":"application/zip","buffer":b"not the pinned release"})
        p.wait_for_selector("#hash-result.fail")
        with p.expect_download()as event:
            p.locator('a[href="data/StudyHarness-final.zip"]').first.click()
        d=event.value
        check(Path(d.path()).read_bytes()==(root/"data"/RELEASE).read_bytes(),"ZIP download")
        verify_state()
        br.close()
    check(not overflow,"Overflow "+str(overflow[:12]))
    print("Verified menus, 16 rankings, 90 score traces, citation lookup, deep links, calculator and filters.")
    print("Verified correct ZIP accepted, different file rejected, downloaded bytes identical. No network requests.")

if __name__=="__main__":
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument("directory",type=Path,nargs="?",default=ROOT/"docs")
    arg.add_argument("--quick",action="store_true")
    a=arg.parse_args()
    exercise(a.directory,not a.quick)
