# 📊 Aplicativo de Análise de Fluxo de Caixa

Sistema completo para gestão de notas fiscais e geração automática de fluxo de caixa mensal.

## 🚀 Funcionalidades

- ✅ Upload de arquivo CSV com notas fiscais
- ✅ Geração automática de fluxo de caixa por fornecedor
- ✅ Organização alfabética dos fornecedores
- ✅ Cálculo de subtotais automáticos
- ✅ Visualização gráfica dos dados
- ✅ Download em formato Excel (.xlsx)
- ✅ Fallback com dados de exemplo
- ✅ Interface responsiva e intuitiva

## 📋 Pré-requisitos

Certifique-se de ter Python 3.7+ instalado no seu sistema.

## 🔧 Instalação

1. Instale as dependências necessárias:

```bash
pip install streamlit pandas openpyxl
```

## ▶️ Como Executar

1. Navegue até o diretório do projeto
2. Execute o comando:

```bash
streamlit run fluxo_caixa_app.py
```

3. O aplicativo abrirá automaticamente no seu navegador padrão

## 📁 Formato do Arquivo CSV

O arquivo "notas emitidas.csv" deve conter as seguintes colunas:

| Coluna | Descrição |
|--------|-----------|
| fornecedor | Nome do fornecedor |
| tipo | Tipo de serviço prestado |
| NF | Número da nota fiscal |
| valor da nf | Valor da nota fiscal |
| difal | Valor do imposto DIFAL |
| total nfe | Valor total (valor da nf + difal) |
| data de emissão | Data de emissão da nota |
| data de vencimento | Data de vencimento |
| ano | Ano de referência (2025) |
| mês | Mês de referência (janeiro, fevereiro, etc.) |

### Exemplo de CSV:

```csv
fornecedor,tipo,NF,valor da nf,difal,total nfe,data de emissão,data de vencimento,ano,mês
Acme Corporation,Consultoria,001,5000.00,250.00,5250.00,2025-01-15,2025-02-15,2025,janeiro
Beta Solutions,Serviço de TI,002,3000.00,150.00,3150.00,2025-02-10,2025-03-10,2025,fevereiro
```

## 📊 Estrutura da Tabela de Fluxo de Caixa

A tabela gerada contém:

- **Fase intermediária**: Nome do fornecedor
- **jan_2025 a dez_2025**: Valores mensais de notas fiscais
- **total 2025**: Soma anual por fornecedor
- **SUBTOTAL**: Linha final com totais de cada coluna

## 🎯 Funcionalidades Detalhadas

### 1. Upload de Arquivo
- Suporta arquivos CSV
- Validação automática de formato
- Tratamento de erros

### 2. Processamento de Dados
- Normalização de nomes de meses
- Agrupamento por fornecedor
- Ordenação alfabética
- Cálculo automático de totais

### 3. Visualização
- Tabela formatada com destaque para subtotais
- Gráfico de barras por fornecedor
- Métricas resumidas (total de fornecedores, notas e valores)

### 4. Download
- Exportação para Excel (.xlsx)
- Formatação automática de células
- Ajuste automático de largura de colunas
- Nome de arquivo com timestamp

### 5. Fallback
- Dados de exemplo são carregados automaticamente
- Permite testar o sistema sem arquivo próprio
- Aviso claro quando está usando dados de exemplo

## 🛠️ Tecnologias Utilizadas

- **Streamlit**: Framework para interface web
- **Pandas**: Manipulação e análise de dados
- **OpenPyXL**: Geração de arquivos Excel

## 💡 Dicas de Uso

1. **Primeira vez**: Execute sem upload para ver os dados de exemplo
2. **Validação**: Verifique se seu CSV tem todas as colunas necessárias
3. **Meses**: Use nomes completos (janeiro, fevereiro) ou abreviados (jan, fev)
4. **Ano**: O sistema está configurado para processar dados de 2025

## 🔍 Resolução de Problemas

### Erro ao carregar arquivo
- Verifique se o arquivo é um CSV válido
- Confirme se todas as colunas estão presentes
- Verifique a codificação do arquivo (UTF-8 recomendado)

### Valores não aparecem
- Confirme se o ano está correto (2025)
- Verifique os nomes dos meses
- Certifique-se de que os valores são numéricos

### Download não funciona
- Verifique se tem permissões de escrita
- Tente outro navegador
- Limpe o cache do navegador

## 📝 Notas Adicionais

- O sistema calcula apenas o "valor da nf", não incluindo o DIFAL no fluxo de caixa
- Fornecedores são ordenados alfabeticamente
- A linha de SUBTOTAL é destacada visualmente
- Valores zero ou nulos são exibidos como "-"

## 🤝 Suporte

Para dúvidas ou problemas:
1. Verifique este README
2. Consulte os exemplos incluídos
3. Revise o formato do arquivo CSV

## 📄 Licença

Este projeto foi desenvolvido para fins educacionais e de produtividade empresarial.

---

**Desenvolvido para análise de fluxo de caixa empresarial | © 2025**
