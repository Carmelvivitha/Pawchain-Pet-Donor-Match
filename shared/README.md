# Sample data

- **Excel (detailed):** [`pawchain_sample_data_detailed.xlsx`](pawchain_sample_data_detailed.xlsx)
  - Clinics/sites, companion + equine + zoo/wildlife donors, biological products (blood/organ/tissue), requests, full tracking events, legends, data dictionary
- **Events JSON (ingestion feed):** [`sample_events.json`](sample_events.json)
- **Regenerate both:**

```bash
pip install openpyxl
python generate_sample_workbook.py
```
