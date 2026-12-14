from pathlib import Path
import json, os
import pandas as pd
import streamlit as st
import plotly.express as px
from engine import plan
ROOT=Path(__file__).parent
st.set_page_config(page_title='DataOps AI',page_icon='📊',layout='wide')
st.title('DataOps AI | Sprint Planner')
st.caption('Planejamento auditável de Data & Analytics')
capacity=st.sidebar.number_input('Capacidade (story points)',0,300,30)
upload=st.sidebar.file_uploader('Importar backlog CSV',type='csv')
try:
    df=pd.read_csv(upload or ROOT/'backlog.csv',dtype=str).fillna('')
    df=st.data_editor(df,num_rows='dynamic',use_container_width=True)
    result=plan(df.to_dict('records'),int(capacity))
except Exception as e:
    st.error(f'Backlog inválido: {e}'); st.stop()
a,b,c,d=st.columns(4)
a.metric('Capacidade',capacity); b.metric('Selecionados',result['used']); c.metric('Saldo',result['remaining']); d.metric('Itens',len(result['selected']))
st.plotly_chart(px.bar(x=['Utilizados','Restantes'],y=[result['used'],result['remaining']],labels={'x':'Capacidade','y':'Story points'}),use_container_width=True)
for label,k in [('Sprint priorizada','selected'),('Fora da sprint','outside'),('Precisa de refinamento','refine')]:
    st.subheader(label); st.dataframe(pd.DataFrame(result[k]),use_container_width=True)
st.download_button('Exportar resultado JSON',json.dumps(result,ensure_ascii=False,indent=2),'resultado.json','application/json')
st.download_button('Exportar sprint CSV',pd.DataFrame(result['selected']).to_csv(index=False).encode('utf-8-sig'),'sprint.csv','text/csv')
st.subheader('Assistente OpenAI | Revisão inteligente')
st.caption('A revisão sugere classificações e dependências, mas não altera automaticamente o plano. Ao consultar, o backlog será enviado à OpenAI. Não envie dados confidenciais.')
from dotenv import load_dotenv
from ai import review
load_dotenv(ROOT / '.env')
key = os.getenv('OPENAI_API_KEY') or st.text_input('Chave API OpenAI', type='password')
model = st.text_input('Modelo OpenAI', value=os.getenv('OPENAI_MODEL', 'gpt-4.1-mini'))
if st.button('Analisar backlog com OpenAI', disabled=not(key and model.strip())):
    try:
        with st.spinner('Analisando backlog...'):
            answer = review(key, model.strip(), df.to_dict('records'), result, int(capacity))
        st.session_state['ai_review'] = answer
    except Exception as e:
        st.session_state.pop('ai_review', None)
        status = getattr(e, 'status_code', None)
        messages = {401:'Chave inválida ou expirada.', 403:'Sem permissão para este modelo.', 404:'Modelo indisponível na conta.', 429:'Limite de requisições ou saldo insuficiente.'}
        st.error(messages.get(status, 'Falha na consulta. Confira conexão, modelo e configuração da API.'))
if 'ai_review' in st.session_state:
    st.caption('Última análise gerada; execute novamente após editar o backlog.')
    st.markdown(st.session_state['ai_review'])
    st.download_button('Exportar análise IA', st.session_state['ai_review'], 'analise-ia.md', 'text/markdown')
