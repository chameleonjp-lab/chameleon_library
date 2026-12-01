"""Cold-cache mobile lab measurements of the exact compressed release files."""
import json
from statistics import median
from playwright.sync_api import sync_playwright

from serve import serve

with serve() as url, sync_playwright() as p:
    browser = p.chromium.launch()
    results = {}
    for route in ('','chapters/ch09/','questions/'):
        runs = []
        for _ in range(3):
            context = browser.new_context(viewport={'width':402,'height':700},device_scale_factor=3)
            page = context.new_page()
            cdp = context.new_cdp_session(page)
            cdp.send('Network.enable')
            cdp.send('Network.emulateNetworkConditions',dict(offline=False,latency=150,
                     downloadThroughput=200000,uploadThroughput=93750))
            page.add_init_script("""new PerformanceObserver(list => {
               window.lastLCP = list.getEntries().at(-1).startTime
            }).observe({type:'largest-contentful-paint', buffered:true});""")
            page.goto(url+route)
            page.wait_for_function('window.lastLCP > 0')
            page.wait_for_timeout(700)
            sample=page.evaluate("""() => ({lcp_ms: Math.round(window.lastLCP),
              load_ms: Math.round(performance.getEntriesByType('navigation')[0].loadEventEnd),
              bytes: [...performance.getEntriesByType('navigation'),...performance.getEntriesByType('resource')]
                     .reduce((sum,e)=>sum+e.transferSize,0)})""")
            runs.append(sample)
            context.close()
        results[route or '/'] = dict(runs=runs,median={k:median(r[k] for r in runs) for k in runs[0]})
    print(json.dumps(dict(engine=browser.version,results=results),ensure_ascii=False,indent=2))
    browser.close()
