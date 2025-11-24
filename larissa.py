import streamlit as st
import pandas as pd
import io
from datetime import datetime

# Configuração da página
st.set_page_config(
    page_title="Análise de Fluxo de Caixa",
    page_icon="📊",
    layout="wide"
)

def criar_dados_exemplo():
    """Cria dados de exemplo para fallback"""
    dados_exemplo = {
        'fornecedor': ['Fornecedor A', 'Fornecedor B', 'Fornecedor C', 'Fornecedor A', 'Fornecedor B'],
        'tipo': ['Serviço de TI', 'Consultoria', 'Marketing', 'Serviço de TI', 'Consultoria'],
        'NF': ['001', '002', '003', '004', '005'],
        'valor da nf': [5000.00, 3000.00, 2500.00, 4500.00, 3500.00],
        'difal': [250.00, 150.00, 125.00, 225.00, 175.00],
        'total nfe': [5250.00, 3150.00, 2625.00, 4725.00, 3675.00],
        'data de emissão': ['2025-01-15', '2025-02-10', '2025-03-05', '2025-04-20', '2025-05-15'],
        'data de vencimento': ['2025-02-15', '2025-03-10', '2025-04-05', '2025-05-20', '2025-06-15'],
        'ano': [2025, 2025, 2025, 2025, 2025],
        'mês': ['janeiro', 'fevereiro', 'março', 'abril', 'maio']
    }
    return pd.DataFrame(dados_exemplo)

def normalizar_mes(mes):
    """Normaliza os nomes dos meses para o formato padrão"""
    meses_map = {
        'janeiro': 'janeiro', 'jan': 'janeiro',
        'fevereiro': 'fevereiro', 'fev': 'fevereiro',
        'março': 'março', 'mar': 'março',
        'abril': 'abril', 'abr': 'abril',
        'maio': 'maio', 'mai': 'maio',
        'junho': 'junho', 'jun': 'junho',
        'julho': 'julho', 'jul': 'julho',
        'agosto': 'agosto', 'ago': 'agosto',
        'setembro': 'setembro', 'set': 'setembro',
        'outubro': 'outubro', 'out': 'outubro',
        'novembro': 'novembro', 'nov': 'novembro',
        'dezembro': 'dezembro', 'dez': 'dezembro'
    }
    return meses_map.get(str(mes).lower().strip(), mes)

def criar_fluxo_caixa(df):
    """Cria a tabela de fluxo de caixa a partir dos dados de notas emitidas"""
    
    # Normalizar os nomes dos meses
    df['mês'] = df['mês'].apply(normalizar_mes)
    
    # Lista de meses na ordem correta
    meses = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho',
             'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro']
    
    # Filtrar apenas dados de 2025
    df_2025 = df[df['ano'] == 2025].copy()
    
    # Criar estrutura base do fluxo de caixa
    fornecedores = sorted(df_2025['fornecedor'].unique())
    
    # Inicializar dicionário para armazenar os dados
    fluxo_data = {'Fase intermediária': []}
    
    # Criar colunas para cada mês
    for i, mes in enumerate(meses):
        mes_abrev = ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 
                     'jul', 'ago', 'set', 'out', 'nov', 'dez'][i]
        fluxo_data[f'{mes_abrev}_2025'] = []
    
    fluxo_data['total 2025'] = []
    
    # Preencher dados para cada fornecedor
    for fornecedor in fornecedores:
        fluxo_data['Fase intermediária'].append(fornecedor)
        
        df_fornecedor = df_2025[df_2025['fornecedor'] == fornecedor]
        total_fornecedor = 0
        
        for i, mes in enumerate(meses):
            mes_abrev = ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 
                         'jul', 'ago', 'set', 'out', 'nov', 'dez'][i]
            
            # Somar valores do mês para o fornecedor
            valor_mes = df_fornecedor[df_fornecedor['mês'] == mes]['valor da nf'].sum()
            fluxo_data[f'{mes_abrev}_2025'].append(valor_mes)
            total_fornecedor += valor_mes
        
        fluxo_data['total 2025'].append(total_fornecedor)
    
    # Criar DataFrame
    fluxo_df = pd.DataFrame(fluxo_data)
    
    # Adicionar linha de Subtotal
    subtotal_row = {'Fase intermediária': 'SUBTOTAL'}
    for col in fluxo_df.columns:
        if col != 'Fase intermediária':
            subtotal_row[col] = fluxo_df[col].sum()
    
    fluxo_df = pd.concat([fluxo_df, pd.DataFrame([subtotal_row])], ignore_index=True)
    
    return fluxo_df

def formatar_moeda(valor):
    """Formata valor como moeda brasileira"""
    if pd.isna(valor) or valor == 0:
        return '-'
    return f'R$ {valor:,.2f}'.replace(',', '_').replace('.', ',').replace('_', '.')

def criar_excel(df):
    """Cria arquivo Excel formatado"""
    output = io.BytesIO()
    
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Fluxo de Caixa')
        
        # Obter a planilha para formatação
        workbook = writer.book
        worksheet = writer.sheets['Fluxo de Caixa']
        
        # Ajustar largura das colunas
        for column in worksheet.columns:
            max_length = 0
            column = [cell for cell in column]
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            worksheet.column_dimensions[column[0].column_letter].width = adjusted_width
    
    output.seek(0)
    return output

# Interface principal
st.title("📊 Análise de Fluxo de Caixa")
st.markdown("### Sistema de Gestão de Notas Fiscais e Fluxo de Caixa 2025")

# Sidebar com instruções
with st.sidebar:
    st.header("ℹ️ Instruções")
    st.markdown("""
    **Como usar:**
    1. Faça upload do arquivo CSV com as notas emitidas
    2. Visualize o fluxo de caixa gerado automaticamente
    3. Faça download da planilha em formato Excel
    
    **Formato esperado do CSV:**
    - fornecedor
    - tipo
    - NF
    - valor da nf
    - difal
    - total nfe
    - data de emissão
    - data de vencimento
    - ano
    - mês
    
    **Observação:** Se nenhum arquivo for carregado, 
    o sistema utilizará dados de exemplo.
    """)

# Upload do arquivo
st.subheader("📁 Upload do Arquivo")
uploaded_file = st.file_uploader(
    "Selecione o arquivo 'notas emitidas.csv'",
    type=['csv'],
    help="Faça upload do arquivo CSV com as notas fiscais emitidas"
)

# Processar dados
if uploaded_file is not None:
    try:
        df_notas = pd.read_csv(uploaded_file)
        st.success("✅ Arquivo carregado com sucesso!")
        usar_exemplo = False
    except Exception as e:
        st.error(f"❌ Erro ao carregar o arquivo: {str(e)}")
        st.info("📋 Utilizando dados de exemplo...")
        df_notas = criar_dados_exemplo()
        usar_exemplo = True
else:
    st.info("📋 Nenhum arquivo carregado. Utilizando dados de exemplo para demonstração.")
    df_notas = criar_dados_exemplo()
    usar_exemplo = True

# Criar fluxo de caixa
try:
    fluxo_caixa = criar_fluxo_caixa(df_notas)
    
    # Exibir informações gerais
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total de Fornecedores", len(df_notas['fornecedor'].unique()))
    with col2:
        st.metric("Total de Notas", len(df_notas))
    with col3:
        total_valor = df_notas['valor da nf'].sum()
        st.metric("Valor Total", f"R$ {total_valor:,.2f}".replace(',', '_').replace('.', ',').replace('_', '.'))
    
    st.markdown("---")
    
    # Exibir tabela de fluxo de caixa
    st.subheader("💰 Fluxo de Caixa 2025")
    
    # Formatar valores para exibição
    fluxo_display = fluxo_caixa.copy()
    for col in fluxo_display.columns:
        if col != 'Fase intermediária':
            fluxo_display[col] = fluxo_display[col].apply(formatar_moeda)
    
    # Destacar linha de subtotal
    def highlight_subtotal(row):
        if row['Fase intermediária'] == 'SUBTOTAL':
            return ['background-color: #f0f0f0; font-weight: bold'] * len(row)
        return [''] * len(row)
    
    st.dataframe(
        fluxo_display.style.apply(highlight_subtotal, axis=1),
        use_container_width=True,
        height=400
    )
    
    # Botão de download
    st.markdown("---")
    st.subheader("📥 Download")
    
    excel_file = criar_excel(fluxo_caixa)
    
    st.download_button(
        label="⬇️ Download Planilha Excel",
        data=excel_file,
        file_name=f"fluxo_caixa_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        help="Clique para baixar a planilha em formato Excel"
    )
    
    # Visualização adicional
    st.markdown("---")
    st.subheader("📈 Análise Visual")
    
    # Gráfico de barras por fornecedor
    if len(fluxo_caixa) > 1:  # Excluir linha de subtotal
        grafico_data = fluxo_caixa[fluxo_caixa['Fase intermediária'] != 'SUBTOTAL'].copy()
        grafico_data = grafico_data.set_index('Fase intermediária')
        
        st.bar_chart(grafico_data['total 2025'])
    
    if usar_exemplo:
        st.warning("⚠️ Você está visualizando dados de exemplo. Faça upload do seu arquivo CSV para ver seus dados reais.")

except Exception as e:
    st.error(f"❌ Erro ao processar os dados: {str(e)}")
    st.info("Por favor, verifique se o arquivo está no formato correto.")

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666;'>
        <p>Desenvolvido para análise de fluxo de caixa empresarial | © 2025</p>
    </div>
    """,
    unsafe_allow_html=True
)