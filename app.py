import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from textblob import TextBlob

# Configuração da página
st.set_page_config(page_title="Análise de Sentimentos - Play Store", layout="wide")

st.title("📊 Análise de Sentimentos: Nubank (Play Store)")
st.markdown("""
Esta aplicação realiza uma análise detalhada das avaliações do aplicativo **Nubank** na Google Play Store, 
utilizando as bibliotecas **VADER** e **TextBlob**.
""")

# Carregar dados
@st.cache_data
def load_data():
    df = pd.read_csv('nubank_reviews.csv')
    # Converter datas
    df['at'] = pd.to_datetime(df['at'])
    return df

df = load_data()

# Inicializar VADER
analyzer = SentimentIntensityAnalyzer()

def get_vader_sentiment(text):
    if not isinstance(text, str):
        return 0
    score = analyzer.polarity_scores(text)
    return score['compound']

def get_sentiment_label(score):
    if score >= 0.05:
        return 'Positivo'
    elif score <= -0.05:
        return 'Negativo'
    else:
        return 'Neutro'

# Processamento de Sentimento
df['vader_score'] = df['content'].apply(get_vader_sentiment)
df['sentiment'] = df['vader_score'].apply(get_sentiment_label)
df['review_len'] = df['content'].apply(lambda x: len(str(x)))

# --- Dashboard ---
col1, col2, col3 = st.columns(3)

with col1:
    total_reviews = len(df)
    st.metric("Total de Avaliações", total_reviews)

with col2:
    avg_score = df['score'].mean()
    st.metric("Nota Média", f"{avg_score:.2f} / 5")

with col3:
    pos_perc = (df['sentiment'] == 'Positivo').sum() / total_reviews * 100
    st.metric("% Positivas", f"{pos_perc:.1f}%")

# 1. Quantidade de avaliações por sentimento (Requisito Mínimo)
st.header("1. Distribuição de Sentimentos")
sentiment_counts = df['sentiment'].value_counts()
fig1, ax1 = plt.subplots(figsize=(10, 5))
sns.barplot(x=sentiment_counts.index, y=sentiment_counts.values, palette='viridis', ax=ax1)
ax1.set_title("Quantidade de Avaliações por Sentimento (VADER)")
ax1.set_ylabel("Contagem")
st.pyplot(fig1)

# Tabela de contagem
st.table(sentiment_counts)

# 2. Notas por Versão
st.header("2. Análise por Versão")
version_analysis = df.groupby('reviewCreatedVersion')['score'].mean().sort_values(ascending=False).head(10)
if not version_analysis.empty:
    fig2, ax2 = plt.subplots(figsize=(10, 5))
    version_analysis.plot(kind='bar', color='skyblue', ax=ax2)
    ax2.set_title("Nota Média das Últimas 10 Versões")
    ax2.set_ylabel("Nota Média")
    st.pyplot(fig2)
else:
    st.info("Dados de versão não disponíveis para todas as avaliações.")

# 3. Curtidas vs Nota
st.header("3. Relação entre Curtidas e Nota")
likes_by_score = df.groupby('score')['thumbsUpCount'].mean()
fig3, ax3 = plt.subplots(figsize=(10, 5))
sns.lineplot(x=likes_by_score.index, y=likes_by_score.values, marker='o', ax=ax3)
ax3.set_title("Média de Curtidas por Nota")
ax3.set_xlabel("Nota")
ax3.set_ylabel("Média de Curtidas")
st.pyplot(fig3)

# 4. Tamanho do Texto vs Nota
st.header("4. Tamanho do Texto vs Nota")
len_by_score = df.groupby('score')['review_len'].mean()
fig4, ax4 = plt.subplots(figsize=(10, 5))
sns.barplot(x=len_by_score.index, y=len_by_score.values, palette='magma', ax=ax4)
ax4.set_title("Tamanho Médio do Texto por Nota")
ax4.set_xlabel("Nota")
ax4.set_ylabel("Número de Caracteres")
st.pyplot(fig4)

# 5. Sentimento vs Nota
st.header("5. O Sentimento bate com a Nota?")
fig5, ax5 = plt.subplots(figsize=(10, 5))
sns.boxplot(x='score', y='vader_score', data=df, palette='coolwarm', ax=ax5)
ax5.set_title("Distribuição do Score de Sentimento por Nota")
ax5.set_xlabel("Nota")
ax5.set_ylabel("Score VADER (-1 a 1)")
st.pyplot(fig5)

st.markdown("""
**Conclusão da Análise:**
Geralmente, notas mais altas (4 e 5) apresentam scores de sentimento VADER positivos (acima de 0). 
Notas baixas (1 e 2) tendem a ter sentimentos negativos ou neutros, validando a eficácia da biblioteca.
""")

# Mostrar amostra dos dados
if st.checkbox("Mostrar amostra das avaliações"):
    st.dataframe(df[['content', 'score', 'sentiment', 'vader_score']].head(20))
