import yfinance as yf
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

def get_financial_statements(symbol):
    """Get financial statements for a stock"""
    try:
        stock = yf.Ticker(symbol)
        
        # Get financial statements
        financials = stock.financials
        balance_sheet = stock.balance_sheet
        cashflow = stock.cashflow
        quarterly_financials = stock.quarterly_financials
        quarterly_balance_sheet = stock.quarterly_balance_sheet
        quarterly_cashflow = stock.quarterly_cashflow
        
        return {
            'annual_financials': financials,
            'quarterly_financials': quarterly_financials,
            'annual_balance_sheet': balance_sheet,
            'quarterly_balance_sheet': quarterly_balance_sheet,
            'annual_cashflow': cashflow,
            'quarterly_cashflow': quarterly_cashflow
        }
    except Exception as e:
        st.error(f"Error fetching financial data: {str(e)}")
        return None

def display_income_statement(financials, quarterly_financials, symbol):
    """Display income statement"""
    st.subheader("📊 Income Statement")
    
    tab1, tab2 = st.tabs(["Annual", "Quarterly"])
    
    with tab1:
        if not financials.empty:
            # Key metrics from income statement
            st.subheader("Key Financial Metrics (Annual)")
            
            # Revenue growth chart
            if 'Total Revenue' in financials.index:
                revenue_data = financials.loc['Total Revenue'].dropna()
                fig = go.Figure()
                fig.add_trace(go.Scatter(
                    x=revenue_data.index,
                    y=revenue_data.values / 1e9,  # Convert to billions
                    mode='lines+markers',
                    name='Revenue (Billions)',
                    line=dict(color='blue', width=3)
                ))
                fig.update_layout(
                    title=f"{symbol} Annual Revenue Trend",
                    xaxis_title="Year",
                    yaxis_title="Revenue (Billions USD)",
                    height=400
                )
                st.plotly_chart(fig, use_container_width=True)
            
            # Display full income statement
            st.subheader("Complete Income Statement (Annual)")
            # Format large numbers for better readability
            formatted_financials = financials.copy()
            for col in formatted_financials.columns:
                formatted_financials[col] = formatted_financials[col].apply(
                    lambda x: f"${x/1e9:.2f}B" if pd.notna(x) and abs(x) >= 1e9 
                    else f"${x/1e6:.2f}M" if pd.notna(x) and abs(x) >= 1e6
                    else f"${x:,.0f}" if pd.notna(x)
                    else "N/A"
                )
            st.dataframe(formatted_financials, use_container_width=True)
        else:
            st.info("No annual financial data available.")
    
    with tab2:
        if not quarterly_financials.empty:
            # Quarterly revenue chart
            if 'Total Revenue' in quarterly_financials.index:
                revenue_data = quarterly_financials.loc['Total Revenue'].dropna()
                fig = go.Figure()
                fig.add_trace(go.Bar(
                    x=revenue_data.index,
                    y=revenue_data.values / 1e9,
                    name='Quarterly Revenue (Billions)',
                    marker_color='lightblue'
                ))
                fig.update_layout(
                    title=f"{symbol} Quarterly Revenue",
                    xaxis_title="Quarter",
                    yaxis_title="Revenue (Billions USD)",
                    height=400
                )
                st.plotly_chart(fig, use_container_width=True)
            
            # Display quarterly data
            st.subheader("Quarterly Income Statement")
            formatted_quarterly = quarterly_financials.copy()
            for col in formatted_quarterly.columns:
                formatted_quarterly[col] = formatted_quarterly[col].apply(
                    lambda x: f"${x/1e9:.2f}B" if pd.notna(x) and abs(x) >= 1e9 
                    else f"${x/1e6:.2f}M" if pd.notna(x) and abs(x) >= 1e6
                    else f"${x:,.0f}" if pd.notna(x)
                    else "N/A"
                )
            st.dataframe(formatted_quarterly, use_container_width=True)
        else:
            st.info("No quarterly financial data available.")

def display_balance_sheet(balance_sheet, quarterly_balance_sheet, symbol):
    """Display balance sheet"""
    st.subheader("🏦 Balance Sheet")
    
    tab1, tab2 = st.tabs(["Annual", "Quarterly"])
    
    with tab1:
        if not balance_sheet.empty:
            # Assets vs Liabilities chart
            if 'Total Assets' in balance_sheet.index and 'Total Liab' in balance_sheet.index:
                assets = balance_sheet.loc['Total Assets'].dropna()
                liabilities = balance_sheet.loc['Total Liab'].dropna()
                
                fig = go.Figure()
                fig.add_trace(go.Scatter(
                    x=assets.index,
                    y=assets.values / 1e9,
                    mode='lines+markers',
                    name='Total Assets',
                    line=dict(color='green', width=3)
                ))
                fig.add_trace(go.Scatter(
                    x=liabilities.index,
                    y=liabilities.values / 1e9,
                    mode='lines+markers',
                    name='Total Liabilities',
                    line=dict(color='red', width=3)
                ))
                fig.update_layout(
                    title=f"{symbol} Assets vs Liabilities",
                    xaxis_title="Year",
                    yaxis_title="Amount (Billions USD)",
                    height=400
                )
                st.plotly_chart(fig, use_container_width=True)
            
            # Display balance sheet
            formatted_balance_sheet = balance_sheet.copy()
            for col in formatted_balance_sheet.columns:
                formatted_balance_sheet[col] = formatted_balance_sheet[col].apply(
                    lambda x: f"${x/1e9:.2f}B" if pd.notna(x) and abs(x) >= 1e9 
                    else f"${x/1e6:.2f}M" if pd.notna(x) and abs(x) >= 1e6
                    else f"${x:,.0f}" if pd.notna(x)
                    else "N/A"
                )
            st.dataframe(formatted_balance_sheet, use_container_width=True)
        else:
            st.info("No annual balance sheet data available.")
    
    with tab2:
        if not quarterly_balance_sheet.empty:
            formatted_quarterly_bs = quarterly_balance_sheet.copy()
            for col in formatted_quarterly_bs.columns:
                formatted_quarterly_bs[col] = formatted_quarterly_bs[col].apply(
                    lambda x: f"${x/1e9:.2f}B" if pd.notna(x) and abs(x) >= 1e9 
                    else f"${x/1e6:.2f}M" if pd.notna(x) and abs(x) >= 1e6
                    else f"${x:,.0f}" if pd.notna(x)
                    else "N/A"
                )
            st.dataframe(formatted_quarterly_bs, use_container_width=True)
        else:
            st.info("No quarterly balance sheet data available.")

def display_cashflow_statement(cashflow, quarterly_cashflow, symbol):
    """Display cash flow statement"""
    st.subheader("💰 Cash Flow Statement")
    
    tab1, tab2 = st.tabs(["Annual", "Quarterly"])
    
    with tab1:
        if not cashflow.empty:
            # Operating cash flow chart
            if 'Total Cash From Operating Activities' in cashflow.index:
                operating_cf = cashflow.loc['Total Cash From Operating Activities'].dropna()
                fig = go.Figure()
                fig.add_trace(go.Bar(
                    x=operating_cf.index,
                    y=operating_cf.values / 1e9,
                    name='Operating Cash Flow (Billions)',
                    marker_color='lightgreen'
                ))
                fig.update_layout(
                    title=f"{symbol} Annual Operating Cash Flow",
                    xaxis_title="Year",
                    yaxis_title="Cash Flow (Billions USD)",
                    height=400
                )
                st.plotly_chart(fig, use_container_width=True)
            
            # Display cash flow statement
            formatted_cashflow = cashflow.copy()
            for col in formatted_cashflow.columns:
                formatted_cashflow[col] = formatted_cashflow[col].apply(
                    lambda x: f"${x/1e9:.2f}B" if pd.notna(x) and abs(x) >= 1e9 
                    else f"${x/1e6:.2f}M" if pd.notna(x) and abs(x) >= 1e6
                    else f"${x:,.0f}" if pd.notna(x)
                    else "N/A"
                )
            st.dataframe(formatted_cashflow, use_container_width=True)
        else:
            st.info("No annual cash flow data available.")
    
    with tab2:
        if not quarterly_cashflow.empty:
            formatted_quarterly_cf = quarterly_cashflow.copy()
            for col in formatted_quarterly_cf.columns:
                formatted_quarterly_cf[col] = formatted_quarterly_cf[col].apply(
                    lambda x: f"${x/1e9:.2f}B" if pd.notna(x) and abs(x) >= 1e9 
                    else f"${x/1e6:.2f}M" if pd.notna(x) and abs(x) >= 1e6
                    else f"${x:,.0f}" if pd.notna(x)
                    else "N/A"
                )
            st.dataframe(formatted_quarterly_cf, use_container_width=True)
        else:
            st.info("No quarterly cash flow data available.")

def display_financial_reports(symbol):
    """Main function to display all financial reports"""
    with st.spinner("Loading financial reports..."):
        financial_data = get_financial_statements(symbol)
    
    if financial_data:
        st.header(f"📈 Financial Reports for {symbol}")
        
        tab1, tab2, tab3 = st.tabs(["Income Statement", "Balance Sheet", "Cash Flow"])
        
        with tab1:
            display_income_statement(
                financial_data['annual_financials'],
                financial_data['quarterly_financials'],
                symbol
            )
        
        with tab2:
            display_balance_sheet(
                financial_data['annual_balance_sheet'],
                financial_data['quarterly_balance_sheet'],
                symbol
            )
        
        with tab3:
            display_cashflow_statement(
                financial_data['annual_cashflow'],
                financial_data['quarterly_cashflow'],
                symbol
            )
    else:
        st.error("Unable to load financial reports for this stock.")