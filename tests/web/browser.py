"""Exercise the reader without contacting third-party websites."""
import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

from serve import serve


def round_trip(browser, url, shots):
    context = browser.new_context(viewport={'width':402,'height':700},locale='ja-JP',reduced_motion='reduce')
    page = context.new_page()
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.goto(url)
    expect(page).to_have_title('カメレオンを知るレオン')
    expect(page.locator('#resume')).to_be_hidden()
    button = page.get_by_role('link',name='第9章で読む')
    buttonbox = button.bounding_box()
    assert buttonbox['y'] + buttonbox['height'] <= 700
    assert buttonbox['height'] >= 44
    if shots:
        shots.mkdir(parents=True,exist_ok=True)
        page.screenshot(path=shots/'cover-portrait.png')
    eye = page.get_by_role('button',name='眼の接写')
    face = page.get_by_role('button',name='顔全体')
    page.route('**/face-*.webp',lambda route: route.abort())
    face.click()
    expect(page.locator('#retry')).to_be_visible()
    expect(eye).to_have_attribute('aria-pressed','true')
    page.unroute('**/face-*.webp')
    page.locator('#retry').click()
    expect(face).to_have_attribute('aria-pressed','true')
    # Rapid changes must leave the last choice in force.
    page.evaluate("document.querySelector('[data-view=eye]').click(); document.querySelector('[data-view=face]').click()")
    expect(face).to_have_attribute('aria-pressed','true')
    page.set_viewport_size({'width':874,'height':402})
    if shots:
        page.screenshot(path=shots/'cover-landscape.png')
    box = button.bounding_box()
    assert box['y'] + box['height'] <= 402
    page.set_viewport_size({'width':402,'height':700})
    button.click()
    page.wait_for_url('**/chapters/ch09/#para-ch09-p001')
    passage = page.locator('#para-ch09-p001')
    details = passage.locator('.sources')
    summary = details.locator(':scope > summary')
    summary.focus(); page.keyboard.press('Enter')
    expect(details).to_have_attribute('open','')
    assert details.locator('[data-source]').evaluate_all('(items)=>items.map(x=>x.dataset.source)') == ['S-B04-005','S-B04-010']
    assert details.get_by_text('要旨',exact=False).count() >= 2
    if shots:
        summary.scroll_into_view_if_needed()
        page.screenshot(path=shots/'chapter-sources.png')
    external = details.get_by_text('原資料を開く',exact=False).first
    destination = external.get_attribute('href')
    page.route(destination,lambda r:r.fulfill(content_type='text/html',body='<title>source</title>'))
    external.click(); page.wait_for_url(destination); page.go_back()
    expect(details).to_have_attribute('open','')
    details.locator('.close-note').click()
    expect(summary).to_be_focused()
    passage.evaluate("e=>e.scrollIntoView({block:'center'})")
    page.wait_for_function("JSON.parse(localStorage.getItem('chameleon-library.reading.v1')||'{}').id === 'para-ch09-p001'")
    page.go_back()
    expect(face).to_have_attribute('aria-pressed','true')
    expect(page.locator('#resume a')).to_contain_text('眼の向きとピント')
    page.locator('#resume button').click()
    expect(page.locator('#resume')).to_be_hidden()
    page.get_by_role('link',name='問いを探す',exact=True).click()
    query = page.locator('#query')
    query.fill('眼')
    row = page.locator('#find-Q09-01')
    expect(row).to_be_visible()
    count = page.locator('#count').inner_text()
    query.fill('目')
    expect(page.locator('#count')).to_have_text(count)
    query.dispatch_event('compositionstart')
    query.evaluate("e=>{e.value='検索の途中';e.dispatchEvent(new Event('input'))}")
    expect(page.locator('#count')).to_have_text(count)
    query.dispatch_event('compositionend')
    expect(page.locator('#count')).to_have_text('0件の問い')
    query.fill('<本文>');expect(page.locator('#empty p')).to_contain_text('<本文>')
    page.locator('#clear').click()
    expect(page.locator('#count')).to_have_text('150件の問い')
    query.fill('目')
    page.locator('#part').select_option('2')
    row.locator('a').click(); page.wait_for_url('**/chapters/ch09/#para-ch09-p001'); page.go_back()
    expect(query).to_have_value('目')
    expect(page.locator('#part')).to_have_value('2')
    expect(row).to_be_in_viewport()
    page.goto(url+'questions/?part=999')
    expect(page.locator('#part')).to_have_value('')
    assert 'part=' not in page.url
    page.goto(url+'chapters/ch20/#para-p-ch20-t0162-001')
    page.wait_for_url('**/#para-p-ch20-t0162-006')
    page.goto(url+'chapters/ch09/#para-old-missing')
    expect(page.locator('#link-status')).to_contain_text('章頭')
    page.goto(url+'contents/#toc-ch20')
    expect(page.locator('#toc-ch20')).to_have_attribute('open','')
    page.locator('#toc-ch20 .chapter-link').click(); page.wait_for_url('**/chapters/ch20/'); page.go_back()
    expect(page.locator('#toc-ch20')).to_have_attribute('open','')
    expect(page.locator('#toc-ch20 > summary')).to_be_in_viewport()
    page.goto(url+'chapters/ch20/')
    expect(page.locator('table tbody tr')).to_have_count(30)
    page.set_viewport_size({'width':320,'height':600})
    for route in ('','contents/','questions/','chapters/ch20/','chapters/ch22/','chapters/ch30/'):
        page.goto(url+route)
        page.evaluate("document.documentElement.style.fontSize='200%'")
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), route
    assert not errors, errors
    context.close()

    page = browser.new_page()
    page.add_init_script("localStorage.setItem('chameleon-library.reading.v1','broken-json')")
    page.route('**/eye-*.webp', lambda route: route.abort())
    page.goto(url)
    expect(page.locator('#retry')).to_be_visible()
    expect(page.locator('#resume')).to_be_hidden()
    page.locator('.primary').click()
    page.wait_for_url('**/chapters/ch09/#para-ch09-p001')
    page.close()

    page = browser.new_page(java_script_enabled=False)
    page.goto(url)
    page.get_by_role('link', name='第10章 舌が獲物に届く瞬間').click()
    figure = page.locator('figure:target')
    expect(figure).to_be_in_viewport()
    assert figure.locator('img').evaluate('img => img.decode().then(() => img.naturalWidth > 0)')
    expect(figure.get_by_role('link', name='画像の出典')).to_have_attribute(
        'href', 'https://commons.wikimedia.org/wiki/File:Chameleon-Stage_03.jpg')
    expect(figure.get_by_role('link', name='CC BY-SA 4.0')).to_be_visible()
    page.goto(url+'contents/')
    page.locator('#part-2 > summary').click()
    page.locator('#toc-ch09 > summary').click()
    page.locator('#toc-ch09 .question').first.click()
    page.locator('#sources-para-ch09-p001 > summary').click()
    expect(page.locator('#sources-para-ch09-p001 a').first).to_be_visible()
    page.goto(url+'questions/')
    expect(page.locator('[data-search]')).to_have_count(150)
    page.close()

    page = browser.new_page()
    page.add_init_script("Storage.prototype.getItem = Storage.prototype.setItem = () => { throw Error('disabled') }")
    page.goto(url+'chapters/ch09/#para-ch09-p001')
    expect(page.locator('#para-ch09-p001')).to_be_in_viewport()
    page.goto(url)
    expect(page.locator('#resume')).to_be_hidden()
    page.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--browser',choices=['chromium','webkit'],required=True)
    parser.add_argument('--screenshots',type=Path)
    args = parser.parse_args()
    with serve() as url, sync_playwright() as pw:
        browser = getattr(pw,args.browser).launch()
        round_trip(browser,url,args.screenshots)
        print(f'{args.browser} {browser.version}: reader checks passed')
        browser.close()
