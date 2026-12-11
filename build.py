from pathlib import Path
from html import escape
from shutil import copy2

out = Path('dist')
nav = [('Home','/'),('Care and treatment','/care/'),('Patient information','/patients/'),('Our clinic','/clinic/'),('Radcare Linx','/radcare/'),('Contact','/contact/')]
assets = {
 'advanced':'compassionate-care.webp',
 'patient':'compassionate-care.webp',
 'reception':'clinic-reception.webp',
 'treatment':'radiotherapy-room.webp',
 'hope':'family-support.webp',
 'radcare':'radiotherapy-room.webp',
 'real_treatment':'elekta-radiotherapy-treatment-room.jpg',
 'real_reception':'limpopo-oncology-clinic-reception-waiting-area.jpg',
 'patient_reception':'compassionate-cancer-care-reception.jpg',
}
asset_out = out / 'assets'
asset_out.mkdir(parents=True, exist_ok=True)
for name in ('site.css', 'site.js'):
    copy2(Path('assets') / name, asset_out / name)
for source in Path('assets/site-photography').glob('*.webp'):
    copy2(source, asset_out / source.name)
copy2(Path('assets/site-photography/favicon.png'), asset_out / 'favicon.png')
for source in Path('assets/branding/real-photos').glob('*.jpg'):
    copy2(source, asset_out / source.name)
for source in Path('assets/branding/doctors').glob('*.png'):
    copy2(source, asset_out / source.name)
for old in Path('assets/branding/website-highlights').glob('*.jpg'):
    (asset_out / old.name).unlink(missing_ok=True)
copy2(Path('assets/branding/website-highlights/compassionate-cancer-care-reception.jpg'), asset_out / assets['patient_reception'])

def art(name, alt, priority=False):
    width, height = {'real_treatment': (800, 565), 'real_reception': (480, 640), 'patient_reception': (1280, 721)}.get(name, (1672, 940))
    return f'<img src="/assets/{assets[name]}" alt="{escape(alt)}" width="{width}" height="{height}" {"fetchpriority=high" if priority else "loading=lazy"}>'

def button(label, href, quiet=False):
    return f'<a class="button {"quiet" if quiet else ""}" href="{href}">{label}</a>'

def page(slug, title, description, content):
    current = '/' if not slug else f'/{slug}/'
    links = ''.join(f'<a href="{url}"{(" aria-current=page" if url==current else "")}>{label}</a>' for label,url in nav)
    is_radcare = slug == 'radcare'
    brand_name = 'Radcare Linx Radiotherapy Centre' if is_radcare else 'Limpopo Oncology Clinic'
    brand_file = 'radcare-logo-original-white.webp' if is_radcare else 'clinic-logo-campaign.webp'
    brand_width, brand_height = (1280, 427) if is_radcare else (625, 170)
    brand_href = '/radcare/' if is_radcare else '/'
    footer_line = 'Radiotherapy care for Limpopo' if is_radcare else 'Cancer care for people across Limpopo'
    theme_color = '#fff2e9' if is_radcare else '#f8f5fb'
    body_class = ' class="radcare-page"' if is_radcare else ''
    html = f'''<!doctype html><html lang="en-ZA"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="{theme_color}"><link rel="icon" type="image/png" href="/assets/favicon.png"><title>{title} | Limpopo Oncology Clinic</title><meta name="description" content="{escape(description)}"><link rel="stylesheet" href="/assets/site.css"><script defer src="/assets/site.js"></script></head><body{body_class}><a class="skip" href="#main">Skip to content</a><header class="site-header"><div class="shell header-inner"><a class="site-name" href="{brand_href}" aria-label="{brand_name} home"><img src="/assets/{brand_file}" alt="{brand_name}" width="{brand_width}" height="{brand_height}"></a><button class="menu-toggle" type="button" aria-controls="primary-nav" aria-expanded="false">Menu <span aria-hidden="true">☰</span></button><nav id="primary-nav" aria-label="Primary">{links}</nav></div></header><main id="main">{content}</main><footer class="site-footer"><div class="shell footer-grid"><div><a class="site-name" href="{brand_href}"><img src="/assets/{brand_file}" alt="{brand_name}" width="{brand_width}" height="{brand_height}" loading="lazy"></a><p>{footer_line}</p></div><div><h2>Explore</h2><a href="/care/">Care and treatment</a><a href="/patients/">Patient information</a><a href="/radcare/">Radcare Linx</a></div><div><h2>Visit</h2><address>80 Burger Street<br>Polokwane Central<br>Limpopo</address><a href="tel:+27150040181">015 004 0181</a></div></div><div class="shell footer-bottom"><span>{brand_name}</span><span>Developed and maintained by <a href="https://khulanode.com/">KhulaNode</a></span></div></footer></body></html>'''
    folder = out / slug
    folder.mkdir(parents=True, exist_ok=True)
    (folder / 'index.html').write_text(html, encoding='utf-8')

def banner(name, alt, priority=False):
    if name == 'advanced':
        return f'''<section class="hero" aria-label="Welcome to Limpopo Oncology Clinic"><div class="hero-photos" data-fade-gallery>
        <img class="hero-slide is-active" src="/assets/compassionate-care.webp" alt="" width="1672" height="940" fetchpriority="high">
        <img class="hero-slide" src="/assets/clinic-reception.webp" alt="" width="1672" height="940">
        <img class="hero-slide" src="/assets/family-support.webp" alt="" width="1672" height="940">
        </div><div class="hero-wash"></div><div class="shell hero-inner"><div class="hero-copy"><p class="eyebrow">Limpopo Oncology Clinic</p><h1>Care close to home</h1><p>Thoughtful cancer care for people across Limpopo. Consultations and treatment at our Polokwane clinic.</p><div class="actions">{button('Explore care and treatment','/care/')}{button('Plan your visit','/patients/',True)}</div></div></div></section><div class="mobile-hero-intro"><div class="shell"><div class="actions">{button('Explore care and treatment','/care/')}{button('Plan your visit','/patients/',True)}</div></div></div>'''
    return f'<div class="art-banner">{art(name,alt,priority)}</div>'

def intro(eyebrow, heading, lead):
    return f'<div class="shell page-intro"><p class="eyebrow">{eyebrow}</p><h1>{heading}</h1><p class="lead">{lead}</p></div>'

page('', 'Cancer care for Limpopo', 'Cancer care for people across Limpopo, with consultations and treatment in Polokwane', f'''
{banner('advanced','A nurse supporting a patient in a welcoming treatment setting',True)}
<section class="shell opening"><div><p class="eyebrow">Welcome</p><h2>Here for the person behind the diagnosis</h2></div><div><p>From the first conversation through treatment, our team helps you understand your options and prepare for what comes next. Our Polokwane clinic welcomes people from across Limpopo for chemotherapy and radiotherapy.</p><div class="actions">{button('About our clinic','/clinic/')}{button('Contact the clinic','/contact/',True)}</div></div></section>
<section class="lavender section"><div class="shell split"><div><p class="eyebrow">For every step</p><h2>Care built around people</h2><p>Specialists, nurses, radiation therapists and support staff work together through your treatment journey. Your team can answer questions and help you know what to expect.</p>{button('About our clinic','/clinic/',True)}</div><figure>{art('patient','a nurse supporting a patient')}</figure></div></section>
<section class="shell section"><div class="section-head"><div><p class="eyebrow">Treatment</p><h2>Explore your care options</h2></div><a class="text-link" href="/care/">View all care information</a></div><div class="cards"><a href="/care/#chemotherapy"><span>Chemotherapy</span><p>Medicine-based cancer treatment and the support of the chemotherapy nursing team</p></a><a href="/care/#radiotherapy"><span>Radiotherapy</span><p>Carefully planned radiation treatment explained by your oncology team</p></a><a href="/radcare/"><span>Radcare Linx</span><p>Learn about the radiotherapy centre and its treatment technology</p></a></div></section>
<section class="shell image-callout"><figure>{art('hope','a grandfather hugging his granddaughter')}</figure><div><p class="eyebrow">Patient information</p><h2>Prepare for your first visit</h2><p>Find practical guidance on appointments, referrals and medical aid questions.</p>{button('Read the patient guide','/patients/')}</div></section>
''')

page('care','Care and treatment','Chemotherapy and radiotherapy information at Limpopo Oncology Clinic', f'''
{intro('Care and treatment','Understanding your treatment','Your team will explain the plan recommended for you and give you room to ask questions.')}
{banner('real_treatment','Elekta radiotherapy treatment room',True)}
<section class="shell section narrow"><article id="consultation"><p class="eyebrow">Your care plan</p><h2>A conversation comes first</h2><p>At a consultation, your oncology team reviews the information available about your cancer and discusses the purpose of treatment. The team can explain what each option involves and how you will be supported. Bring a list of questions and ask which details you should share before treatment starts.</p></article><article id="chemotherapy"><p class="eyebrow">Medicine-based treatment</p><h2>Chemotherapy</h2><p>Chemotherapy uses medicines to treat cancer. The medicines, schedule and route of treatment depend on your individual care plan. Ask your team how often you will visit, what side effects to watch for and which number to call if a concern arises between appointments.</p></article><article id="radiotherapy"><p class="eyebrow">Radiation treatment</p><h2>Radiotherapy</h2><p>Radiotherapy uses carefully controlled radiation to treat cancer. External-beam treatment directs radiation from a machine outside the body. Your team will explain how your treatment is planned, how many visits are expected and any instructions for each appointment.</p><a class="text-link" href="/radcare/">Explore Radcare Linx</a></article></section>
''')

page('patients','Patient information','First visit, referral and medical aid guidance for oncology patients',f'''
{intro('Patient information','A little clarity before your visit','Whether you live in Polokwane or travel from elsewhere in Limpopo, here is practical information to help you prepare.')}
{banner('patient','compassionate patient care',True)}

<section class="shell section"><div class="section-head"><div><p class="eyebrow">Getting started</p><h2>Plan your visit</h2></div></div><div class="cards"><div><span>Call reception</span><p>Ask about available appointments and whether a referral is needed for your visit.</p></div><div><span>Ask what to bring</span><p>Check whether you need your referral letter, test results, scans, medication list, ID and medical aid details.</p></div><div><span>Check your cover</span><p>Speak to your medical aid about oncology benefits, provider networks and authorisation requirements for your plan.</p></div></div></section>
<section class="lavender section"><div class="shell narrow"><p class="eyebrow">Common questions</p><h2>Before treatment starts</h2><div class="questions"><details><summary>Where is the clinic?</summary><p>80 Burger Street, Polokwane Central, Limpopo. Call reception if you need help finding the patient entrance.</p></details><details><summary>Will my medical aid cover treatment?</summary><p>Cover depends on your scheme and plan. Ask your medical aid to confirm benefits, network status and any authorisation required before treatment.</p></details><details><summary>Where will I go for radiotherapy?</summary><p>Your oncology team will confirm your treatment location, arrival time and any preparation instructions.</p></details><details><summary>Who should I call if I have a treatment question?</summary><p>Ask your care team for the right contact number and any instructions for concerns outside clinic hours.</p></details></div></div></section>
''')

page('clinic','Our clinic','Learn about Limpopo Oncology Clinic and its care for people across the province',f'''
{intro('Our clinic','A welcoming place for your care','Based in central Polokwane, our clinic welcomes people from across Limpopo for consultations, chemotherapy and radiotherapy.')}
{banner('real_reception','Limpopo Oncology Clinic reception and waiting area',True)}
<section class="shell section split"><div><p class="eyebrow">Our approach</p><h2>People behind the care</h2><p>Our published team profile names radiation oncologists Dr Tumelo Moyaba and Dr Ndivhuwo Dzivhani as clinic partners. The wider team includes chemotherapy nurses, radiation therapists and support staff.</p><p>We aim to make every step easier to understand, from discussing a care plan to preparing for treatment visits.</p></div><div class="soft-panel"><h3>Find us in Polokwane</h3><p>80 Burger Street<br>Polokwane Central, Limpopo</p>{button('Contact the clinic','/contact/')}</div></section>
<section class="lavender section"><div class="shell"><p class="eyebrow">Our specialists</p><h2>Meet the doctors</h2><div class="cards two doctor-cards"><div class="doctor-card"><img src="/assets/tumelo-moyaba.png" alt="Dr Tumelo Moyaba" width="678" height="760" loading="lazy"><span>Dr Tumelo Moyaba</span><p>Founder and radiation oncologist at Limpopo Oncology Clinic. He earned his medical degree from the University of KwaZulu-Natal in 2007 and completed specialist oncology training in 2014. Dr Moyaba is committed to personalised cancer care in a compassionate, supportive environment.</p></div><div class="doctor-card"><img src="/assets/ndivhuwo-dzivhani.png" alt="Dr Ndivhuwo Dzivhani" width="667" height="776" loading="lazy"><span>Dr Ndivhuwo Dzivhani</span><p>Radiation oncologist at Limpopo Oncology Clinic. She earned her medical degree from MEDUNSA in 2006, completed a Master's in Radiation Oncology at the University of Limpopo in 2020, and specialist training in 2019. She also completed introductory palliative care training at the University of Cape Town in 2021.</p></div><div class="doctor-card"><img src="/assets/thabang-legodi.png" alt="Dr Thabang Legodi" width="664" height="762" loading="lazy"><span>Dr Thabang Legodi</span><p>Medical doctor with an MBChB from the University of Limpopo. He has additional certifications in Paediatric Advanced Life Support and Advanced Cardiovascular Life Support and is committed to attentive, patient-centred care.</p></div></div></div></section>
''')

page('radcare','Radcare Linx Radiotherapy Centre','Radiotherapy care for people across Limpopo at Radcare Linx in Polokwane',f'''
{banner('radcare','Radiotherapy treatment room',True)}
<section class="shell opening radcare-opening"><div><img class="radcare-logo" src="/assets/radcare-logo-original-white.webp" alt="Radcare Linx Radiotherapy Centre" width="1280" height="427"><h1>Radiotherapy closer to home</h1></div><div><p>Radcare Linx Radiotherapy Centre welcomes people from across Limpopo to its radiotherapy centre in Polokwane. Your oncology team can explain whether radiotherapy is part of your care plan and what to expect at the centre.</p><div class="actions">{button('Read about radiotherapy','/care/#radiotherapy')}{button('Ask about an appointment','/contact/',True)}</div></div></section>
<section class="peach section"><div class="shell split"><div><p class="eyebrow orange">Treatment technology</p><h2>Elekta Harmony Pro</h2><p>The centre has launched an Elekta Harmony Pro linear accelerator for external-beam radiotherapy. A linear accelerator directs carefully controlled radiation toward the treatment area. Your team will explain how it is used in your individual plan.</p></div><div class="soft-panel"><h3>Before your first visit</h3><p>Ask your team to confirm the location, arrival time and any preparation instructions for your radiotherapy appointments.</p><a class="text-link" href="/patients/">Patient information</a></div></div></section>
''')

page('contact','Contact and appointments','Contact Limpopo Oncology Clinic in Polokwane',f'''
{intro('Contact','Let us help you take the next step','Call reception for appointment availability and practical information about visiting the clinic.')}
<section class="shell section split contact"><div><p class="eyebrow">Call the clinic</p><h2>015 004 0181</h2><p>Ask about appointments, referrals and what to bring to your first visit.</p><p class="contact-email">Email us: <a href="mailto:admin@limpopooncologyclinic.co.za">admin@limpopooncologyclinic.co.za</a></p>{button('Call 015 004 0181','tel:+27150040181')}</div><div class="soft-panel"><p class="eyebrow">Visit</p><h2>80 Burger Street</h2><address>Polokwane Central<br>Limpopo, South Africa</address><a class="text-link" href="https://www.google.com/maps/search/?api=1&amp;query=80+Burger+Street+Polokwane">Open directions</a></div></section>
''')
