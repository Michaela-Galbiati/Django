from pathlib import Path
from playwright.sync_api import sync_playwright, expect
import os

base = os.environ.get("BASE_URL", "http://127.0.0.1:8011").rstrip("/")
paths = ["/", "/artigos/", "/artigos/?page=2", "/categorias/",
         "/categorias/Engenharia/", "/categorias/Produto/", "/categorias/Qualidade/",
         "/arquivo/", "/arquivo/2026/", "/arquivo/2025/12/"] + [f"/artigos/{i}/" for i in range(1,13)]
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width":1440,"height":920}, reduced_motion="reduce")
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    for width in (1440,768,375,320):
        page.set_viewport_size({"width":width,"height":900})
        for route in paths:
            response = page.goto(base + route, wait_until="domcontentloaded")
            assert response.ok, (route, response.status)
            assert page.locator("h1").count() == 1, route
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (route,width)
            for image in page.locator("img").all():
                image.scroll_into_view_if_needed()
                expect(image).to_have_js_property("complete", True)
                assert image.evaluate("(img) => img.naturalWidth > 0"), (route,width)
            if route.startswith("/artigos/") and route[9:10].isdigit():
                assert page.locator(".source-note a").count() == 1
        page.goto(base + "/")
        expect(page.locator("[data-slide]")).to_have_count(3)
        expect(page.locator("[data-position]")).to_have_text("01 / 03")
        page.get_by_role("button",name="Próximo destaque").click()
        expect(page.locator("[data-position]")).to_have_text("02 / 03")
        page.locator(".carousel-track").focus()
        page.keyboard.press("End")
        expect(page.locator("[data-position]")).to_have_text("03 / 03")
        expect(page.get_by_role("button",name="Próximo destaque")).to_be_disabled()
        page.locator("[data-to='0']").click()
        expect(page.locator("[data-position]")).to_have_text("01 / 03")
        expect(page.locator("[data-prev]")).to_be_disabled()
    page.locator("#q").fill("protótipo")
    page.get_by_role("button",name="Filtrar").click()
    expect(page.locator(".result-count")).to_contain_text("1 publicação encontrada")
    page.goto(base+"/artigos/1/")
    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    expect(page.locator(".reading-progress")).to_have_attribute("style","transform: scaleX(1);")
    assert not errors, errors
    if os.getenv("SCREENSHOT_DIR"):
        d=Path(os.environ["SCREENSHOT_DIR"]);d.mkdir(exist_ok=True)
        for width in (1440,375):
            page.set_viewport_size({"width":width,"height":900})
            page.goto(base+"/")
            page.screenshot(path=str(d/f"home-{width}.png"),full_page=True)
    browser.close()
print(f"{len(paths)} rotas x 4 larguras, imagens e referências, teclado, carrossel, busca e progresso OK")
