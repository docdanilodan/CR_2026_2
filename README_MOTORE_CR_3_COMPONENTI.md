# FinancePlus CR - Motore a 3 componenti

1. `financeplus_cr_engine/parser.py`: parser prudenziale CR Banca d'Italia.
2. `financeplus_cr_engine/engine.py`: aggregazioni, scoring, ranking e audit.
3. `financeplus_cr_engine/pdf_generator.py`: report A4 professionale di 45 pagine.

## Streamlit
`streamlit run app_streamlit_cr.py`

## CLI
`python main.py centrale_rischi.pdf -o REPORT_CR.pdf --audit-json audit_result.json`

La generazione viene bloccata se l'audit rileva dati incoerenti.
