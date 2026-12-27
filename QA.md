# Mockup QA

Screenshot blocker: local Chrome headless blocked by Hatch WebGL domain policy; no Playwright/Firefox/wkhtmltoimage installed. HTML QA below; visual screenshot QA still required before sending/deploy.

|Folder|Title|Bytes|HTML QA|
|---|---|---:|---|
|01-equity-accounting|Equity Accounting — Design Concept|4444|PASS|
|02-integrated-accounting-and-tax-solutions|Integrated Accounting and Tax Solutions — Design Concept|4589|PASS|
|03-baitz-audiology|Baitz Audiology — Design Concept|4397|PASS|
|04-wilson-s-roofing|Wilson&#x27;s Roofing — Design Concept|4409|PASS|
|05-cheryl-etherington-cpa|Cheryl Etherington CPA — Design Concept|4406|PASS|
|06-jaytech-plumbing|Jaytech Plumbing — Design Concept|4358|PASS|
|07-adam-goodman-law|Adam Goodman Law — Design Concept|4352|PASS|
|08-feeney-roofing|Feeney Roofing — Design Concept|4343|PASS|
|09-we-got-moves|We Got Moves — Design Concept|4343|PASS|
|10-eshel-law-firm|Eshel Law Firm — Design Concept|4358|PASS|
|11-della-dwyer|Della Dwyer — Design Concept|4324|PASS|
|12-m-paradis-cpa|M. Paradis CPA — Design Concept|4362|PASS|
|13-gladstone-medical-clinic|Gladstone Medical Clinic — Design Concept|4461|PASS|
|14-mahin-law|Mahin Law — Design Concept|4312|PASS|
|15-dentistry-of-richmond|Dentistry of Richmond — Design Concept|4452|PASS|
|16-mitch-mclean-wealth-creation|Mitch McLean Wealth Creation — Design Concept|4474|PASS|
|17-elway-electric|Elway Electric — Design Concept|4333|PASS|
|18-fleischauer-brothers-landscaping|Fleischauer Brothers Landscaping — Design Concept|4510|PASS|
|19-university-ave-dental|University Ave Dental — Design Concept|4405|PASS|
|20-lipdoctor|LipDoctor — Design Concept|4350|PASS|
|21-health-bound-health-network|Health Bound Health Network — Design Concept|4468|PASS|
|22-precision-physiotherapy|Precision Physiotherapy — Design Concept|4401|PASS|
|23-tecumseh-gold-exchange|Tecumseh Gold Exchange — Design Concept|4412|PASS|
|24-arax-jewellery|Arax Jewellery — Design Concept|4335|PASS|
|25-intouch-care|Intouch Care — Design Concept|4424|PASS|
|26-godfrey-roofing|Godfrey Roofing — Design Concept|4310|PASS|
|27-skytop-roofing|Skytop Roofing — Design Concept|4364|PASS|
|28-clean-comfort-home-improvements|Clean Comfort Home Improvements — Design Concept|4457|PASS|
|29-willow-cakes-pastries|Willow Cakes &amp; Pastries — Design Concept|4487|PASS|
|30-warder-law|Warder Law — Design Concept|4314|PASS|

Total 30, HTML QA fails 0. Lorem ipsum appears only in fix descriptions for 4 leads, not as page copy.

## Screenshot QA Dec 27 2026
Chrome headless still blocked (Hatch WebGL policy). Rendered all 30 via WeasyPrint PDF->PNG, page 1 each, in screenshots-qa/ (30 PNG + 30 PDF), visually inspected all 30 in 5 contact sheets.
Issues found+fixed in generate.py, regenerated all 30, re-rendered: h1 line-height 1.02->1.08/max-width 13->17ch (tight/overlapping headline lines); hero CTA contrast outline (Adam Goodman dark-on-dark); identical hero paragraph + identical service-card copy personalized per business/city.
Remaining quality caveat: still one template, no photos/reviews/real hours; service blurbs generic. Disclaimer bar + footer present 30/30, noindex, Lorem only in fix descriptions.
