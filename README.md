# 📊 Análise de Sentimentos: Play Store (Nubank)

Este projeto realiza uma análise de sentimentos automatizada das avaliações do aplicativo **Nubank** na Google Play Store, utilizando técnicas de Processamento de Linguagem Natural (PLN).

## 🚀 Funcionalidades
- **Extração de Dados**: Coleta em tempo real das últimas avaliações via `google-play-scraper`.
- **Análise de Sentimentos**: Classificação em Positivo, Negativo e Neutro usando a biblioteca **VADER**.
- **Visualizações Interativas**: Gráficos desenvolvidos com **Streamlit**, **Matplotlib** e **Seaborn**.
- **Análise de Correlação**: Relação entre notas (estrelas), tamanho do texto, curtidas e sentimentos.

## 🛠️ Tecnologias Utilizadas
- **Linguagem**: Python 3.11
- **Dashboard**: [Streamlit](https://streamlit.io/)
- **PLN**: [VADER Sentiment](https://github.com/cjhutto/vaderSentiment)
- **Data Science**: Pandas, Matplotlib, Seaborn

## 📈 Insights Gerados
1. **Distribuição de Sentimentos**: Quantidade exata de avaliações positivas, negativas e neutras.
2. **Desempenho por Versão**: Comparação das notas médias entre as versões do aplicativo.
3. **Comportamento do Usuário**: Análise se o tamanho do comentário ou o número de curtidas varia conforme a nota dada.
4. **Validação**: Verificação se o sentimento detectado pela IA condiz com a nota de estrelas atribuída pelo usuário.

## ⚙️ Como Executar
1. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
2. Execute a aplicação Streamlit:
   ```bash
   streamlit run app.py
   ```

---
*Projeto desenvolvido para fins acadêmicos.*
