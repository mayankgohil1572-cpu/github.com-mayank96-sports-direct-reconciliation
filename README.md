# Sports Direct UK — Financial Reconciliation Dashboard

> A complete 3-way financial reconciliation system built from real transaction data, demonstrating end-to-end accounting workflows used in retail finance operations.

🔗 **[Live Dashboard →](https://YOUR-USERNAME.github.io/sports-direct-reconciliation)**

---

## Project Overview

This project replicates a real-world accounts payable / receivable reconciliation workflow for a major UK retail client. It consolidates three financial data sources into a single reconciliation view, flags discrepancies, and produces an audit-ready output.

| Data Source | Volume | Status |
|---|---|---|
| Purchase Day Book (PDB) | 470 invoices | ✅ Reconciled |
| Sales Day Book (SDB) | 88 transactions | ✅ Reconciled |
| Bank Statement | 124 entries | ✅ Reconciled |
| Paypoint Ledger | 51 entries | ✅ 49/51 matched |

**Overall match rate: 99.6%** — 2 discrepancies flagged and actioned.

---

## What This Demonstrates

### Accounting Skills
- **3-way reconciliation**: Cross-referencing PDB, SDB, and bank statement to identify timing differences and genuine variances
- **Double-entry bookkeeping**: Paypoint cash entries posted as debit/credit journal entries
- **Discrepancy management**: Systematic investigation, documentation, and resolution workflow
- **VAT handling**: Invoice-level VAT identification and correct posting

### Excel / Technical Skills
| Formula / Feature | Application |
|---|---|
| `VLOOKUP` / `XLOOKUP` | Matching invoice numbers across sheets |
| `INDEX-MATCH` | Supplier reference cross-referencing |
| `WEEKNUM` | Aggregating weekly purchase volumes |
| Pivot Tables | Vendor-level summary and drill-down |
| Conditional Formatting | RAG-status discrepancy flagging |
| Data Validation | Entry controls and dropdown lists |

### Process Skills
- Identified 2 discrepancies from 558 total entries (99.6% match rate)
- Documented resolution actions for each variance
- Built reusable template that can be applied to any retail client

---

## File Structure

```
sports-direct-reconciliation/
├── index.html              # Live interactive dashboard (GitHub Pages)
├── README.md               # This file
└── data/
    └── sample_data.csv     # Anonymised sample transaction data
```

---

## Key Findings

**INV-0118** — Paypoint timing difference: cash deposit banked 2 days after ledger date. Confirmed cleared in next period. No adjustment required.

**INV-0304** — Supplier invoice variance: £12.40 difference vs purchase order reference. Escalated to procurement for vendor credit note.

---

## About This Project

Built as a **proof-of-work portfolio piece** to demonstrate real accounting and data analysis skills to UK employers. The workflow mirrors standard practice at retail finance operations teams.

**Relevant roles:** Financial Reconciliation Analyst · Accounts Assistant · Finance Operations Analyst · Business Consultant (SOC 2423)

---

## Contact

**Mayank Gohel** — Business Consultant | London, UK  
🔗 [LinkedIn](https://linkedin.com/in/YOUR-LINKEDIN)  
📧 gohelmayank9@gmail.com  
*Skilled Worker visa eligible (PSW) · SOC 2423 · Available immediately*
