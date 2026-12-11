import sys, json, base64, subprocess, time, os
HERE = os.path.dirname(os.path.abspath(__file__))
from playwright.sync_api import sync_playwright
srv = subprocess.Popen([sys.executable,'-m','http.server','8765','--bind','127.0.0.1'],cwd=HERE,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
time.sleep(1)
CASES = {
 'default':      {},
 'atmo_logo':    {'logoOptions':'atmosphere','firmware':'18.1.0','emmc':'64G','sd':'512G'},
 'es_atmo':      {'logoOptions':'energyStarAtmosphere','firmware':'20.5.0','onboot':'L','firstTime':'now'},
 'nologo_nohold':{'logoOptions':'noLogo','hold':False,'type':'sxos','sd':'No','emmc':'No'},
 'reinx_custom': {'type':'reinx','boottool':'custom','boottool_text':'My_Loader_X','onboot':'VOL UP'},
 'custom_cfw':   {'type':'custom','type_text':'Zebra_BIOS_x','copy_text':'Foo & Bar Inc.','logoOptions':'atmosphere'},
 'rajnx_unknownsd': {'type':'rajnx','sd':'Unknown','emmc':'64G'},
}
JS_SET = """
(c)=>{
  const $=window.$;
  for (const [k,v] of Object.entries(c)) {
    if (k==='hold') $('input[name=hold]').prop('checked', v);
    else if (k==='boottool_text') $('input[name=boottool]').val(v);
    else if (k==='type_text') $('input[name=type]').val(v);
    else if (k==='copy_text') $('input[name=typecopyright]').val(v);
    else $('select[name='+k+']').val(v);
  }
  redrawCanvas();
  return document.getElementById('bootPreview').toDataURL('image/png');
}
"""
with sync_playwright() as p:
    b = p.chromium.launch(args=['--font-render-hinting=none'])
    pg = b.new_page(viewport={'width':1400,'height':900})
    errs=[]
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('http://127.0.0.1:8765/index.html'); pg.wait_for_load_state('networkidle')
    pg.evaluate("document.fonts.ready.then(()=>1)")
    pg.wait_for_function("document.fonts.check('32px PerfectDOSVGA437Win')")
    os.makedirs(HERE+'/out',exist_ok=True)
    for name,c in CASES.items():
        # fresh page per case so no form state leaks between cases
        pg.goto('http://127.0.0.1:8765/index.html'); pg.wait_for_load_state('networkidle')
        pg.wait_for_function("document.fonts.check('32px PerfectDOSVGA437Win')")
        url = pg.evaluate(JS_SET, c)
        open(f'{HERE}/out/{name}.png','wb').write(base64.b64decode(url.split(',')[1]))
        print('ok',name)
    print('errors:',errs)
    b.close()
srv.terminate()
