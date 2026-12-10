# AML Portfolio Starter Kit

A weekend, three-case practice portfolio for people who want to move into anti-money-laundering (AML) and transaction-monitoring work in India. Everything here is invented. Use it to practise reading a ledger, writing a KYC baseline, running open-source checks and defending a one-page decision.

> **Synthetic data disclaimer.** Every name, account, amount, entity and date in this repository is fictitious and generated for training. Any resemblance to a real person, business or account is coincidence. The kit is educational. It is not legal advice, not a regulatory template, not an accredited certificate and not a substitute for your institution's own policies. Never paste real customer data, real alerts or employer material into this repository, a fork of it or any online tool.

## The 4-part weekend workflow

Do one case per sitting. Each case folder has the same four files.

| Part | File | What you do |
|------|------|-------------|
| 1. 30-Day Excel/CSV Statement | `01_statement_30d.csv` | Open in Excel. Add running totals, a pivot by channel and a daily credit chart. Mark what you would query. |
| 2. Mock KYC Baseline | `02_kyc_profile.md` | Write down expected activity from the profile before you look at actual activity. The gap is your story. |
| 3. OSINT Checks | `03_osint_checklist.md` | Work the MCA/RoC, regulator, court, sanctions and Boolean search log. Record what you looked up and when. |
| 4. 1-Page Decision Note + Print Binder | `04_decision_note_template.md` | Who, What, Where, When, Why, How, then Escalate STR or Close with a written reason. Print the three notes behind `PORTFOLIO_COVER_SHEET.md`. |

Run the sandbox first if you want to see what a monitoring rule would have flagged:

```
python3 sandbox/alert_engine.py
```

It uses only Python 3 built-in `csv` and `datetime` modules, so there is nothing to install.

## The cases

| Case | Folder | Theme |
|------|--------|-------|
| 1 | `cases/case-01-structuring/` | Cash deposits kept under INR 50,000, then one large RTGS out |
| 2 | `cases/case-02-mule-pass-through/` | Dormant student account used as a pass-through |
| 3 | `cases/case-03-income-mismatch/` | Salaried customer, inflows far above declared income |

## Interactive version

The browser lab at https://shoebhakim.com/aml-lab/ has the interactive Decision-Note Builder, a Google-verified Portfolio PDF export and a 15-question promotion self-test. The notes you write there stay in your browser.

## Marking yourself

`RUBRIC.md` is the checklist a hiring manager would use on your binder. `PORTFOLIO_COVER_SHEET.md` is the page that goes in front of it.

## Licence

MIT. See `LICENSE`.

Author: Shoeb Hakim (https://shoebhakim.com/).
