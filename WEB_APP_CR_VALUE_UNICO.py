
from pathlib import Path
import tempfile, json
import streamlit as st
from financeplus_cr_engine import parse_file, analyze, generate_pdf
st.set_page_config(page_title='FinancePlus CR Value',layout='wide',page_icon='📊')
st.title('FinancePlus - Analisi CR Value')
st.caption('Motore a tre componenti: Parser CR, Motore di calcolo, Generatore PDF professionale a 45 pagine')
up=st.file_uploader('Carica Centrale Rischi Banca d’Italia',type=['pdf','txt','csv','xlsx','xls','json'])
if up:
    with tempfile.TemporaryDirectory() as td:
        p=Path(td)/up.name; p.write_bytes(up.getvalue())
        parsed=parse_file(p); analysis=analyze(parsed)
        c1,c2,c3,c4=st.columns(4); latest=analysis.monthly[-1] if analysis.monthly else {}
        c1.metric('Score',f'{analysis.score}/100'); c2.metric('Rating',analysis.rating); c3.metric('PD',f'{analysis.pd:.2f}%'); c4.metric('Audit','OK' if analysis.audit.valid else 'BLOCCATO')
        if analysis.audit.errors: st.error('\n'.join(analysis.audit.errors))
        if analysis.audit.warnings: st.warning('\n'.join(analysis.audit.warnings))
        st.subheader('Serie storica ordinata'); st.dataframe(analysis.monthly,use_container_width=True)
        st.subheader('Ranking banche'); st.dataframe(analysis.bank_ranking['used'],use_container_width=True)
        audit=json.dumps(analysis.to_dict(),ensure_ascii=False,indent=2).encode()
        st.download_button('Scarica audit JSON',audit,'audit_result.json','application/json')
        if analysis.audit.valid:
            out=Path(td)/f'REPORT_CR_{analysis.subject.replace(" ","_")}.pdf'; generate_pdf(analysis,out)
            st.download_button('Genera e scarica report PDF 45 pagine',out.read_bytes(),out.name,'application/pdf',type='primary')
        else: st.info('Il PDF professionale non viene generato finche il controllo di congruita non e superato.')
