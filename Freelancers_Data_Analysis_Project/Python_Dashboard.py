import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

warnings.filterwarnings('ignore')

st.set_page_config(
    page_title="Freelancer Dashboard Pro",
    layout="wide",
    initial_sidebar_state="expanded"
)

@st.cache_data
def load_data():
    try:
        df = pd.read_excel('Cleaned_Data.xlsx')
    except:
        df = pd.read_csv('Cleaned_Data.xlsx', encoding='ISO-8859-1')
    return df

df = load_data()

plt.style.use('seaborn-v0_8-muted')
sns.set_palette("husl")

view_option = st.sidebar.radio("Select View:", ["Dashboard", "Full Data"])

st.sidebar.markdown("---")

selected_skill = st.sidebar.multiselect(
    "Select Skills:", 
    df['primary_skill'].unique(), 
    default=list(df['primary_skill'].unique())
)

filtered_df = df[df['primary_skill'].isin(selected_skill)]

if view_option == "Dashboard":
    st.subheader("KPIs")
    k1, k2, k3, k4 = st.columns(4)
    
    k1.metric("Total Freelancers", len(filtered_df))
    k2.metric("Avg Hourly Rate", f"${filtered_df['hourly_rate$'].mean():.0f}")
    k3.metric("Average Rating", f"{filtered_df['rating'].mean():.2f}/5")
    
    if not filtered_df.empty:
        k4.metric("Top Region", filtered_df['country_region'].mode()[0])

    st.markdown("---")

    
    row1_col1, row1_col2 = st.columns(2)
    
    with row1_col1:
        st.write("#### Age Histogram")
        fig, ax = plt.subplots(figsize=(10, 6))
        sns.histplot(filtered_df['age'], bins=20, color='#4ECDC4', ax=ax)
        ax.set_title("Age Distribution")
        st.pyplot(fig)

    with row1_col2:
        st.write("#### Top Seller Status")
        fig, ax = plt.subplots(figsize=(10, 6))
        status_counts = filtered_df['seller_status'].value_counts()
        ax.pie(status_counts, labels=status_counts.index, autopct='%1.1f%%', 
               startangle=140, colors=sns.color_palette("pastel"), 
               wedgeprops={'edgecolor': 'black', 'linewidth': 1, 'antialiased': True})
        ax.axis('equal')  
        st.pyplot(fig)

    row2_col1, row2_col2 = st.columns(2)
    
    with row2_col1:
        st.write("#### Heatmap (Correlations)")
        numeric_cols = filtered_df.select_dtypes(include=[np.number]).columns.tolist()
        important_cols = [c for c in ['years_of_experience', 'hourly_rate$', 'rating', 'age'] if c in numeric_cols]
        corr = filtered_df[important_cols].corr()
        fig, ax = plt.subplots(figsize=(10, 6))
        sns.heatmap(corr, annot=True, cmap='RdBu_r', center=0, ax=ax)
        st.pyplot(fig)

    with row2_col2:
        st.write("#### Salary by Experience")
        fig, ax = plt.subplots(figsize=(10, 6))
        sns.boxplot(data=filtered_df, x='experience_category', y='hourly_rate$', palette="Set2", ax=ax)
        plt.xticks(rotation=45)
        st.pyplot(fig)

    st.markdown("---")
    st.write("#### Top 10 Countries by Freelancers")
    fig, ax = plt.subplots(figsize=(16, 5))
    top_countries = filtered_df['country'].value_counts().head(10)
    sns.barplot(x=top_countries.index, y=top_countries.values, palette="viridis", ax=ax)
    for i, v in enumerate(top_countries.values):
        ax.text(i, v + 0.5, str(v), ha='center', fontweight='bold')
    st.pyplot(fig)

elif view_option == "Full Data":
    st.write("### Raw Data Explorer")
    st.dataframe(filtered_df)