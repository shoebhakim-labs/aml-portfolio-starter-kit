# OSINT Checklist: case-02-mule-pass-through

*Synthetic case. The names are invented, so these checks are a drill: record the method and what you would look for. In a live file, record what you found and the time you looked.*

## 1. MCA / RoC
- [ ] Company or LLP master data: status, incorporation date, registered address, directors or partners
- [ ] Charges and filings; same address or directors across linked entities
- [ ] Notes: ______________________

## 2. Regulator and licence
- [ ] RBI, SEBI, IRDAI or relevant sector registry (does the business need a licence?)
- [ ] GST registration status and trade name versus bank record
- [ ] Notes: ______________________

## 3. Court and enforcement
- [ ] eCourts case-status search by party name
- [ ] Public orders or press notes of enforcement agencies
- [ ] Notes: ______________________

## 4. Sanctions and watchlists
- [ ] UN, OFAC, UAPA and your institution's screening list
- [ ] Record the match score and your reason for clearing or escalating a hit
- [ ] Notes: ______________________

## 5. Boolean search log

| Time | Search string | Source | Result | Relevant? |
|------|---------------|--------|--------|-----------|
|      | "<name>" AND (fraud OR complaint OR arrested) |  |  |  |
|      | "<entity>" AND (shell OR "no office" OR notice) |  |  |  |
|      | "<name>" AND "<city>" AND (mule OR "cyber fraud") |  |  |  |

Rule: report what a source says, name the source and the time, and do not state a conclusion the source does not support.
