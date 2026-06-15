import json

data = {
    'PREVENTIVE & DIAGNOSTICS': [
        ('Initial consultation', '400'),
        ('OPG / panoramic X-ray', '600'),
        ('CBCT scan', '2,500'),
        ('Scaling & polishing', '1,200'),
    ],
    'ROOT CANAL TREATMENT (RCT)': [
        ('Anterior RCT', '4,000'),
        ('Posterior / molar RCT', '6,500'),
        ('Single-sitting RCT', '7,500'),
    ],
    'CROWNS, CAPS & BRIDGES': [
        ('PFM crown', '5,000'),
        ('All-ceramic / E-max crown', '8,500'),
        ('Zirconia crown / bridge', '12,000'),
    ],
    'DENTAL IMPLANTS': [
        ('Single implant (Indian)', '20,000'),
        ('Single implant (Imported)', '35,000'),
        ('All-on-4 (per arch)', '2,75,000'),
        ('All-on-6 (per arch)', '3,75,000'),
    ],
    'COSMETIC DENTISTRY': [
        ('Composite veneer', '5,000'),
        ('Porcelain / ceramic veneer', '10,000'),
        ('In-office laser whitening', '5,500'),
        ('Smile makeover package', '35,000'),
    ],
    'ORTHODONTICS': [
        ('Metal braces', '35,000'),
        ('Ceramic braces', '50,000'),
        ('Invisalign / clear aligners', '1,20,000'),
    ],
    'FULL MOUTH REHABILITATION': [
        ('Crown-based FMR', '1,25,000'),
        ('Implant-based FMR', '2,75,000'),
    ]
}

icons = {
    'PREVENTIVE & DIAGNOSTICS': 'fa-stethoscope',
    'ROOT CANAL TREATMENT (RCT)': 'fa-house-medical',
    'CROWNS, CAPS & BRIDGES': 'fa-crown',
    'DENTAL IMPLANTS': 'fa-tooth',
    'COSMETIC DENTISTRY': 'fa-wand-magic-sparkles',
    'ORTHODONTICS': 'fa-grip-lines-vertical',
    'FULL MOUTH REHABILITATION': 'fa-circle-nodes'
}

tabs_html = ''
content_html = ''

for i, (category, items) in enumerate(data.items()):
    active_class = 'active' if i == 0 else ''
    show_class = 'show active' if i == 0 else ''
    cat_id = category.replace(' ', '-').replace('&', 'and').replace(',', '').replace('(', '').replace(')', '').lower()
    
    tabs_html += f'''            <li class=\"mb-2 me-3 nav-item\">
              <a class=\"border border-1 border-green-3 me-1 nav-link px-4 {active_class}\" data-bs-target=\"#pill-pkg-{cat_id}\"
                data-bs-toggle=\"pill\" role=\"tab\" type=\"button\">{category}</a>
            </li>
'''

    cards_html = ''
    for name, price in items:
        cards_html += f'''                    <div class=\"col-lg-3 my-2\">
                      <div class=\"bg-white h-100 p-3 rounded-4 shadow-sm text-center d-flex flex-column\">
                        <div class=\"bg-icon d-inline-block p-2 rounded-4 shadow-sm text-center mx-auto mb-3\">
                          <i class=\"fa-solid {icons[category]} text-green-3 fs-3\"></i>
                        </div>
                        <h5 class=\"card-title text-black fw-bold fs-6 mb-auto\">{name}</h5>
                        <p class=\"mb-0 mt-3 text-green-3 fw-bold small\">
                          Starting <span class=\"currency-code small\">INR</span><span class=\"currency-amount\"> {price}</span>
                        </p>
                      </div>
                    </div>
'''

    content_html += f'''            <div class=\"fade tab-pane {show_class}\" id=\"pill-pkg-{cat_id}\" role=\"tabpanel\" tabindex=\"0\">
              <div class=\"d-flex procedure-list px-0 px-lg-3 px-md-3\">
                <div class=\"col-9 col-lg-12 col-md-12 mb-2\">
                  <div class=\"px-3 row d-flex align-items-stretch\">
{cards_html}                  </div>
                </div>
              </div>
            </div>
'''

print('<div class="mb-3 row">')
print('  <div class="col-12 col-md-12 col-xl-12">')
print('    <ul class="flex-nowrap flex-row ms-1 nav nav-justified nav-pills overflow-auto">')
print(tabs_html.rstrip())
print('    </ul>')
print('  </div>')
print('</div>')
print('<div class="row">')
print('  <div class="col">')
print('    <div class="tab-content" id="package-pills-tabContent">')
print(content_html.rstrip())
print('    </div>')
print('  </div>')
print('</div>')
