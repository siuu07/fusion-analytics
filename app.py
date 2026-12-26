import streamlit as st
import src.data_loader as data_loader
import src.analytics as analytics
import plotly.express as px

st.set_page_config(
    page_title="Fusion Analytics",
    layout="wide"
)

uploaded_file = st.sidebar.file_uploader(
    "Upload Sales Data",
    type=["csv"]
)

if uploaded_file is not None:
    try:
        df = data_loader.load_sales_data(uploaded_file)
        data_loader.validate_data(df)
    except ValueError as e:
        st.error(f"Error loading or validating data: {e}")
        st.stop()
    st.sidebar.markdown("### Data Source: Uploaded File")
else:
    df = data_loader.load_sales_data("data/sales.csv")
    st.sidebar.markdown("### Data Source: Sample Data")

st.title("Fusion Analytics")
st.subheader("Sales & Profitability Dashboard")

selected_categories = st.sidebar.multiselect("Filter Data", options=df["category"].unique(), default=df["category"].unique())
if selected_categories:
    df = df[df["category"].isin(selected_categories)]
    
    
col1, col2, col3, col4 = st.columns(4)

df = analytics.calculate_financials(df)
kpis = analytics.calculate_kpis(df)

col1.metric("Total Revenue", f"₹{kpis['total_revenue']:,.2f}")
col2.metric("Total Gross Profit", f"₹{kpis['total_gross_profit']:,.2f}")
col3.metric("Overall Gross Margin", f"{kpis['overall_gross_margin']:.2f}%")
col4.metric("Total Units Sold", f"{kpis['total_units_sold']:,}")

st.write("### Sales Data")
st.dataframe(df)

product_data = analytics.get_product_summary(df)
category_data = analytics.get_category_summary(df)
revenue_data = analytics.get_daily_revenue(df)

st.write("### Product Summary")
st.dataframe(product_data)

st.write("### Category Summary")
st.dataframe(category_data)

st.write("### Daily Revenue")
st.dataframe(revenue_data)

col1, col2, col3, col4 = st.columns(4)
#bar chart for revenue by product sorted in descending
#sort product data  in descending
product_data = product_data.sort_values(by='revenue', ascending=False)
fig1 = px.bar(product_data, x='product', y='revenue', title='Revenue by Product',labels={'revenue':'Revenue (₹)','product':'Product'})
col1.plotly_chart(fig1)
fig2 = px.bar(product_data, x='product', y='gross_margin', title='Gross Margin by Product',labels={'gross_margin':'Gross Margin (%)','product':'Product'})
col2.plotly_chart(fig2)
fig3 = px.pie(product_data, values='revenue_contribution', names='product', title='Revenue Contribution by Product')
col3.plotly_chart(fig3)

#grouped bar chart for total cost, revenue, gross profit

fig4 = px.bar(category_data, barmode='group', x='category', y=['revenue', 'total_cost', 'gross_profit'], title='Revenue, Cost and Gross Profit by Category',labels={'value':'Amount (₹)','category':'Category','variable':'Metric'})
col4.plotly_chart(fig4)

fig5 = px.line(revenue_data, x='date', y='revenue', title='Daily Revenue Over Time',labels={'revenue':'Revenue (₹)','date':'Date'})
st.plotly_chart(fig5)

