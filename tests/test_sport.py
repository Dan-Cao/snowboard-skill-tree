# Sport switch (☰ → Sport): ski tree, separate ski progress, old saves, backup round-trip, layout at both screen sizes.
import pathlib, asyncio
from playwright.async_api import async_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent
URL=(ROOT/"index.html").as_uri()
OUT=str(ROOT/"tests"/"out"); pathlib.Path(OUT).mkdir(exist_ok=True)
OVERLAP="""(()=>{const r=[...document.querySelectorAll('.node,.lanehead')].map(e=>e.getBoundingClientRect());let n=0;for(let i=0;i<r.length;i++)for(let j=i+1;j<r.length;j++){const a=r[i],b=r[j];if(a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1)n++}return n})()"""
SMALL="[...document.querySelectorAll('button')].filter(b=>b.offsetParent&&b.getBoundingClientRect().height<44).length"
def check(ok,msg):
  print(("PASS " if ok else "FAIL ")+msg)
  if not ok: raise SystemExit(1)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for name,w,h in [("cover",390,860),("inner",700,840)]:
      ctx=await b.new_context(viewport={"width":w,"height":h},device_scale_factor=2); pg=await ctx.new_page()
      errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
      await pg.goto(URL)
      # a save from before the ski tree existed
      await pg.evaluate("localStorage.setItem('sbtree.v1',JSON.stringify({v:1,status:{T1:'done',T3:'done',T2:'learning'},notes:{T2:[{d:'2026-11-18',t:'old note'}]},branches:{trunk:true,carving:true}}))"); await pg.reload()
      check(await pg.evaluate("S.sport==='board'&&S.status.T3==='done'&&S.notes.T2[0].t==='old note'&&S.ski.status.KT1==='done'&&S.ski.status.KS1==='done'"),f"{name}: old save loads as snowboard, ski defaults added")
      check(await pg.evaluate("!!document.querySelector('[data-id=\"T1\"]')&&!document.querySelector('[data-id=\"KT1\"]')"),f"{name}: snowboard tree shown")
      # switch to ski from the menu
      await pg.click("#menuBtn"); await pg.click('[data-sport="ski"]')
      check(await pg.evaluate("document.querySelector('[data-sport=\"ski\"]').classList.contains('on')"),f"{name}: ski button on")
      await pg.click("#menuSheet [data-close]")
      ids=await pg.evaluate("[...document.querySelectorAll('#tree .node')].map(n=>n.dataset.id)")
      check(len(ids)>0 and all(i.startswith("K") for i in ids),f"{name}: ski tree only ({len(ids)} cards)")
      check("Ski" in await pg.text_content("header h1"),f"{name}: header says Ski")
      check("Core skiing" in await pg.text_content("#progress"),f"{name}: progress tiles are ski branches")
      check(await pg.evaluate("S.ski.status.KT3")=="learning" and await pg.evaluate("S.ski.status.KT4")=="learning",f"{name}: sideslip and skating start as learning")
      # mark a ski skill done; snowboard progress untouched
      await pg.click('[data-id="KT13"]'); await pg.click('#fbar [data-s="done"]'); await pg.click("#fbar #fx")
      check(await pg.evaluate("S.ski.status.KT13==='done'&&!S.status.KT13&&S.status.T3==='done'"),f"{name}: ski status saved separately")
      await pg.click('[data-id="KT5"]'); await pg.click('[data-id="KT5"]')
      await pg.fill("#noteIn","pole touch late"); await pg.click("#noteSave"); await pg.click("#sheet [data-close]")
      check(await pg.evaluate("S.ski.notes.KT5[0].t==='pole touch late'&&!S.notes.KT5"),f"{name}: ski note saved separately")
      # all ski branches on, then layout checks
      await pg.click("#brEdit")
      for br in ["found","moguls","park","gates","touring"]: await pg.click(f'[data-b="{br}"]')
      await pg.screenshot(path=f"{OUT}/K_{name}_branches.png"); await pg.click("#brSheet [data-close]")
      check(await pg.evaluate("!document.documentElement.scrollWidth||document.documentElement.scrollWidth<=innerWidth"),f"{name}: no sideways overflow")
      check(await pg.evaluate(OVERLAP)==0,f"{name}: no overlapping cards")
      check(await pg.evaluate(SMALL)==0,f"{name}: tap targets ≥ 44 px")
      check(await pg.evaluate("SKI_SKILLS.every(s=>document.querySelector(`[data-id=\"${s.id}\"]`))"),f"{name}: every ski skill is on the tree")
      await pg.screenshot(path=f"{OUT}/K_{name}_full.png",full_page=True)
      check("moguls" not in await pg.evaluate("JSON.stringify(S.branches)"),f"{name}: snowboard branch switches untouched")
      # plans use ski skills and ski text
      await pg.click("#planBtn"); await pg.click('[data-t="solo"]')
      items=await pg.evaluate("S.ski.plan.items.map(i=>i.id)")
      check(len(items)==3 and all(i.startswith("K") for i in items) and await pg.evaluate("S.plan===null||!S.plan||S.plan.items.every(i=>!i.id.startsWith('K'))"),f"{name}: solo plan picks ski skills {items}")
      await pg.click('[data-t="lesson"]'); brief=await pg.text_content("#plan .brief")
      check("skier" in brief and "Goofy" not in brief,f"{name}: instructor brief is the ski one")
      await pg.screenshot(path=f"{OUT}/K_{name}_lesson.png")
      await pg.click("#planSheet [data-close]")
      # stays on ski after reopening
      await pg.reload()
      check(await pg.evaluate("S.sport==='ski'&&!!document.querySelector('[data-id=\"KT1\"]')"),f"{name}: ski stays selected after reopening")
      # backup -> reset -> restore keeps both sports
      bk=await pg.evaluate("backupText()")
      await pg.evaluate("S=fresh();bindSport();save(false);renderTree()")
      check(await pg.evaluate("S.ski.status.KT13")!="done",f"{name}: reset cleared ski")
      await pg.evaluate("t=>importText(t)",bk)
      check(await pg.evaluate("S.sport==='ski'&&S.ski.status.KT13==='done'&&S.status.T3==='done'"),f"{name}: backup restores both sports")
      # back to snowboard: tree and focus follow
      await pg.click('[data-id="KT1"]')
      await pg.click("#menuBtn"); await pg.click('[data-sport="board"]'); await pg.click("#menuSheet [data-close]")
      check(await pg.evaluate("focus===null&&!!document.querySelector('[data-id=\"T1\"]')&&!document.querySelector('[data-id=\"KT1\"]')&&document.querySelector('header h1').textContent.indexOf('Ski')<0"),f"{name}: back to snowboard")
      check(errs==[],f"{name}: no JS errors {errs}")
      await ctx.close()
    await b.close()
asyncio.run(main())
