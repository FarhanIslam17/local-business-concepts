import html, os, re
OUT=os.path.dirname(os.path.abspath(__file__))
# name,city,cat,score,email,fix,services,hero,cta,palette
D=[
("Equity Accounting","Thunder Bay","Accounting",78,"ryan@equityaccounting.ca","Template labels and duplicated contact blocks removed; one clear contact path.","Personal tax|Small business accounting|Bookkeeping support","Tax season help, explained in plain language.","Book a consultation","#14532d,#f0fdf4"),
("Integrated Accounting and Tax Solutions","Hamilton","Accounting & tax",77,"reception@integratedaccounting.co","Current tax information and one consistent set of hours.","Personal & corporate tax|Accounting|Tax planning","Hamilton accounting with clear next steps.","Request an appointment","#1e3a5f,#eff6ff"),
("Baitz Audiology","Thornhill","Audiology",77,"josh@baitzaudiology.ca","One hours block, updated for the season, with clean contact lines.","Hearing assessments|Hearing aids|Follow-up care","Hearing care in Thornhill, without the confusion.","Book a hearing test","#0f766e,#f0fdfa"),
("Wilson's Roofing","Oshawa","Roofing",77,"info@wilsonsroofing.ca","Lorem ipsum and zero counters gone; real services up front.","Roof replacement|Roof repair|Inspections & estimates","Oshawa roofing with a clear quote path.","Get a roofing quote","#9a3412,#fff7ed"),
("Cheryl Etherington CPA","Oakville","Accounting",76,"cheryl@cherylcga.ca","One contact block instead of three, on the current domain.","Personal tax|Small business tax|Accounting support","Oakville and Mississauga tax help, made simple.","Contact Cheryl","#581c87,#faf5ff"),
("Jaytech Plumbing","Guelph","Plumbing",76,"mike@jaytechplumbing.com","Correct postal code, fresh content, fast mobile pages.","Plumbing repairs|Installations|Drain services","Guelph plumbing help, one tap to call.","Request service","#075985,#f0f9ff"),
("Adam Goodman Law","Toronto","Law",76,"adam@aglaw.ca","Lorem ipsum and duplicated sections replaced with practice areas.","Legal advice|Representation|Consultations","Toronto legal help with a clear first step.","Request a consultation","#111827,#f9fafb"),
("Feeney Roofing","Peterborough","Roofing",75,"office@feeneyincorp.ca","Real FAQ answers instead of placeholder text.","Roofing|Repairs|Estimates","Peterborough roofing, explained before you call.","Get an estimate","#7c2d12,#fff7ed"),
("We Got Moves","Sudbury","Moving",75,"wegotmovescanada@gmail.com","Zero counters and wrong-name testimonial removed.","Local moving|Long-distance moving|Packing help","Sudbury moves with an upfront quote.","Get a moving quote","#b45309,#fffbeb"),
("Eshel Law Firm","Markham","Personal injury law",74,"info@eshellaw.ca","Markham-focused copy; no Lorem ipsum or Los Angeles text.","Personal injury|Accident claims|Consultations","Markham personal injury guidance.","Book a consultation","#312e81,#eef2ff"),
("Della Dwyer","Barrie","Mortgages",73,"delladwyer@invis.ca","Modern mortgage page with one consistent address.","Mortgage pre-approval|Refinancing|First-time buyers","Barrie mortgage advice, step by step.","Start pre-approval","#831843,#fdf2f8"),
("M. Paradis CPA","Ottawa","Accounting",73,"mp.cpa@accountingimpots.ca","Full contact page with services and clear enquiry path.","Accounting|Tax returns|Business support","Ottawa accounting in English and French.","Contact the office","#134e4a,#f0fdfa"),
("Gladstone Medical Clinic","Toronto","Medical clinic",73,"gladstoneclinic@pharmabest.ca","Standalone clinic site ready before booking opens Jan 15, 2027.","Medical care|Appointments|Clinic information","A clear home for Gladstone Medical Clinic.","Booking information","#0369a1,#f0f9ff"),
("Mahin Law","Pickering","Law",73,"info@mahinlaw.ca","Real headings and contact details, no placeholders.","Legal services|Consultations|Representation","Pickering legal help, clearly presented.","Request a consultation","#3b0764,#faf5ff"),
("Dentistry of Richmond","Richmond Hill","Dental",72,"DentistryofRichmond@gmail.com","Hours added, phone/fax separated, current information.","General dentistry|Emergency care|Invisalign information","Richmond Hill dentistry for new patients.","Book an appointment","#0e7490,#ecfeff"),
("Mitch McLean Wealth Creation","Ottawa","Financial services",72,"TeamMcLean@Mandevillepc.com","One consistent experience claim; current credentials first.","Financial planning|Wealth services|Client support","Ottawa financial guidance with a clear process.","Book a meeting","#14532d,#f0fdf4"),
("Elway Electric","London","Electrical",72,"elwayelectric@gmail.com","One contact block and one set of hours.","Electrical repairs|Installations|Service calls","London electrical help, easy to reach.","Request service","#a16207,#fefce8"),
("Fleischauer Brothers Landscaping","Breslau","Landscaping & snow",72,"office@fleischauerbros.com","Complete text and working icons for snow and landscape services.","Landscaping|Snow & ice control|Property maintenance","Breslau landscaping and winter care.","Request a quote","#166534,#f0fdf4"),
("University Ave Dental","Toronto","Dental",72,"info@universityavedentalclinic.ca","Real FAQ answers instead of Lorem ipsum.","General dentistry|Preventive care|Appointments","Downtown Toronto dental care.","Book an appointment","#155e75,#ecfeff"),
("LipDoctor","Mississauga","Medical aesthetics",72,"info@lipdoctor.ca","Real contact details; no placeholder email or phone.","Consultations|Treatments|Aftercare information","Mississauga care with clear booking steps.","Book a consultation","#9d174d,#fdf2f8"),
("Health Bound Health Network","Hamilton","Physio & chiropractic",71,"info@healthbound.ca","One address, one Saturday-hours answer, one contact block.","Physiotherapy|Chiropractic|Rehabilitation","Hamilton rehab care, easy to find and book.","Book an appointment","#065f46,#ecfdf5"),
("Precision Physiotherapy","Hamilton","Physiotherapy",71,"info@precisionphysio.ca","Clean location list and correct page titles.","Physiotherapy|Rehabilitation|Clinic locations","Hamilton physiotherapy across locations.","Find a clinic","#1d4ed8,#eff6ff"),
("Tecumseh Gold Exchange","Windsor","Gold & jewellery",71,"info@tecumsehgold.com","One contact form, no visible errors, formatted phone.","Gold buying|Estate jewellery|In-store service","Windsor gold and estate service.","Contact the store","#854d0e,#fefce8"),
("Arax Jewellery","Toronto","Jewellery",71,"info@araxjewellery.ca","Current hours and no stale closure notice.","Fine jewellery|In-store shopping|Customer care","Toronto jewellery, presented beautifully.","Visit the store","#701a2e,#fff1f2"),
("Intouch Care","Toronto","Physio & rehab",71,"intouchcarephysioandrehab@gmail.com","Correct spelling, clean testimonials, tidy contact lines.","Physiotherapy|Rehabilitation|Direct billing information","Toronto physio and rehab, including Saturdays.","Book an appointment","#0f766e,#f0fdfa"),
("Godfrey Roofing","Ottawa","Roofing",71,"info@godfreyroofing.com","Consistent hours; call and quote actions first.","Roofing|Repairs|Estimates","Ottawa roofing with a simple quote path.","Get a quote","#7f1d1d,#fef2f2"),
("Skytop Roofing","Port Hope","Roofing",71,"info@skytoproofing.ca","Typo fixed, zero counters removed, services clear.","Residential roofing|Commercial roofing|Repairs","Port Hope roofing, residential and commercial.","Request an estimate","#164e63,#ecfeff"),
("Clean Comfort Home Improvements","Kingston","Roofing & renovations",71,"info@cleanrenos.com","One brand, one domain story, logos that link correctly.","Roofing|Home improvements|Renovations","Kingston roofing and home improvements.","Get a quote","#365314,#f7fee7"),
("Willow Cakes & Pastries","Niagara-on-the-Lake","Bakery",70,"willowordering@gmail.com","Online ordering path instead of repeated price-list downloads.","Wedding cakes|Pastries|Custom orders","Wedding cakes worth planning ahead for.","Start a cake enquiry","#9d4e6b,#fff7f9"),
("Warder Law","Kingston","Law",70,"hwarder@warderlaw.ca","Stale COVID notice removed; current team and contact info.","Legal services|Our team|Consultations","Kingston legal help, current and clear.","Contact the office","#1f2937,#f9fafb"),
]
def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
for i,(name,city,cat,score,email,fix,services,hero,cta,pal) in enumerate(D,1):
    accent,bg=pal.split(','); sv=services.split('|')
    blurbs=[f"What {name} offers, who it is for, and how to get started in {city}.","Straightforward details up front, so visitors can decide without calling around.","The next step is one tap away, with contact details that match everywhere on the site."]
    cards=''.join(f'<article><span>0{j}</span><h3>{html.escape(s)}</h3><p>{html.escape(blurbs[j-1])}</p></article>' for j,s in enumerate(sv,1))
    variant=i%3
    page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>{html.escape(name)} — Design Concept</title><style>
*{{box-sizing:border-box}}body{{margin:0;font-family:Inter,system-ui,sans-serif;color:#17202a;background:{bg};line-height:1.55}}
.bar{{background:#111827;color:#fde68a;text-align:center;padding:9px;font-size:13px}}header{{display:flex;justify-content:space-between;align-items:center;padding:18px 6%;background:#fff;position:sticky;top:0;box-shadow:0 2px 14px #0001;z-index:2}}
.logo{{font-weight:850;font-size:20px}}.logo small{{display:block;color:#64748b;font-weight:600;font-size:12px;letter-spacing:.12em;text-transform:uppercase}}
.btn{{display:inline-block;background:{accent};color:#fff;padding:13px 20px;border-radius:10px;text-decoration:none;font-weight:800}}.ghost{{background:transparent;border:2px solid #fff}}
.hero{{padding:76px 6%;color:#fff;background:linear-gradient({120+variant*25}deg,#111827,{accent})}}.hero .k{{letter-spacing:.16em;text-transform:uppercase;font-weight:800;opacity:.85}}
h1{{font-size:clamp(38px,6vw,68px);line-height:1.08;max-width:17ch;margin:14px 0}}.hero p{{max-width:58ch;font-size:19px;color:#e5e7eb}}
.fix{{margin:26px 6%;background:#fff;border-left:6px solid {accent};padding:20px 24px;border-radius:12px;box-shadow:0 4px 20px #0001}}section{{padding:44px 6%}}h2{{font-size:34px;margin:0 0 22px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px}}article{{background:#fff;padding:26px;border-radius:16px;box-shadow:0 4px 20px #0001}}article span{{color:{accent};font-weight:900}}article p{{color:#5b6b7a}}
.steps{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}}.steps div{{padding:24px;background:#111827;color:#fff;border-radius:16px}}
.contact{{background:#fff;border-radius:18px;padding:30px;display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;align-items:center}}footer{{padding:34px 6%;background:#111827;color:#cbd5e1;font-size:14px}}
@media(max-width:640px){{header .btn{{display:none}}.hero{{padding:54px 6%}}}}
</style></head><body>
<div class="bar">Design concept only — not the official {html.escape(name)} website. Nothing here can be booked or bought.</div>
<header><div class="logo">{html.escape(name)}<small>{html.escape(cat)} · {html.escape(city)}, Ontario</small></div><a class="btn" href="mailto:{html.escape(email)}">{html.escape(cta)}</a></header>
<div class="hero"><div class="k">{html.escape(city)} · {html.escape(cat)}</div><h1>{html.escape(hero)}</h1><p>{html.escape(name)} in {html.escape(city)}: services, trust signals, and one clear way to reach out, built for how customers actually browse on mobile.</p><a class="btn" href="#contact">{html.escape(cta)}</a> <a class="btn ghost" href="#services">View services</a></div>
<div class="fix"><strong>What this concept fixes:</strong> {html.escape(fix)}</div>
<section id="services"><h2>Services</h2><div class="grid">{cards}</div></section>
<section><h2>How it works</h2><div class="steps"><div><h3>1. Reach out</h3><p>Call or email with what you need.</p></div><div><h3>2. Get clear next steps</h3><p>Know timing, options, and what happens next.</p></div><div><h3>3. Book with confidence</h3><p>One consistent source for hours and contact details.</p></div></div></section>
<section id="contact"><div class="contact"><div><h2>Ready to talk?</h2><p>{html.escape(name)} · {html.escape(city)}, Ontario<br>{html.escape(email)}</p></div><a class="btn" href="mailto:{html.escape(email)}">{html.escape(cta)}</a></div></section>
<footer><strong>{html.escape(name)}</strong> · {html.escape(city)}, Ontario<p>Unofficial design concept for illustration only. Not affiliated with or endorsed by {html.escape(name)}. No reviews, prices, hours, or credentials are claimed here; details to be confirmed with the business before any real site is published.</p></footer>
</body></html>'''
    d=os.path.join(OUT,f"{i:02d}-{slug(name)}"); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,"index.html"),"w").write(page)
print(len(D))
