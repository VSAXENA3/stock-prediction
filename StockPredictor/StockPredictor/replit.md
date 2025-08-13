# Stock Analysis Application

## Overview

This is a comprehensive Streamlit-based stock analysis platform with user authentication, portfolio tracking, and advanced financial reporting capabilities. The application provides personalized stock portfolios with price alerts, detailed technical analysis, comprehensive financial reports, and intelligent stock predictions. Users can create free accounts, track up to 5 stocks with custom price targets, receive notifications when targets are reached, and access detailed quarterly/annual financial statements.

## User Preferences

Preferred communication style: Simple, everyday language.

## Recent Major Updates (August 2025)

### Authentication System
- Implemented complete user registration and login system
- Free account creation with username/email validation
- Secure password hashing using bcrypt
- Session management for user authentication

### Portfolio Management
- Personal stock portfolio with up to 5 stocks per user
- Custom price target setting for each stock
- Real-time price alerts (red dot indicators when targets are reached)
- Portfolio overview with current prices and target tracking

### Financial Reports Integration
- Complete quarterly and annual financial statements
- Income statement with revenue trend visualizations
- Balance sheet with assets vs liabilities charts
- Cash flow statement with operating cash flow analysis
- Interactive charts and formatted financial data tables

### Enhanced News System
- Company-specific news articles with excerpts
- Clickable "Read More" links to full articles
- Article thumbnails and publication timestamps
- Better error handling for news availability

## System Architecture

### Authentication & Database Layer
- **Database**: PostgreSQL with SQLAlchemy ORM
- **User Management**: Custom user authentication with bcrypt password hashing
- **Data Models**: User accounts, stock watchlists, price targets, and alert tracking
- **Session Management**: Streamlit session state for user authentication

### Frontend Architecture
- **Framework**: Streamlit with multi-page navigation
- **Authentication UI**: Login/signup forms with validation
- **Portfolio Interface**: Interactive stock cards with price alerts and management
- **Analysis Interface**: Comprehensive stock analysis with optional financial reports
- **Visualization**: Plotly for interactive charts and graphs

### Data Processing Layer
- **Stock Data**: yfinance library for real-time and historical data
- **Financial Reports**: Quarterly and annual financial statements processing
- **Price Monitoring**: Automatic price updates and target alert checking
- **Data Formatting**: Smart formatting for large financial numbers (B/M/K suffixes)

### Technical Analysis Engine
- **Analysis Method**: Advanced technical analysis (replaced OpenAI dependency)
- **Indicators**: Moving averages, volatility calculations, price momentum
- **Recommendations**: Buy/Hold/Sell recommendations with confidence scores
- **Risk Assessment**: Comprehensive risk factor analysis

### Configuration Management
- **Environment Variables**: Database credentials and configuration
- **Database Initialization**: Automatic table creation and schema management
- **Error Handling**: Comprehensive error handling for database and API operations

## External Dependencies

### Database & Authentication
- **PostgreSQL**: Primary database for user data and portfolios
- **SQLAlchemy**: ORM for database operations
- **bcrypt**: Secure password hashing
- **streamlit-authenticator**: Authentication components

### APIs and Services
- **Yahoo Finance (yfinance)**: Stock prices, financial statements, company information, and news
- **PostgreSQL Database**: User accounts, stock portfolios, and price alerts

### Python Libraries
- **streamlit**: Web application framework
- **yfinance**: Yahoo Finance data interface
- **pandas**: Data manipulation and analysis
- **plotly**: Interactive visualization library
- **sqlalchemy**: Database ORM
- **bcrypt**: Password hashing
- **requests**: HTTP requests for additional data sources

### Data Sources
- **Yahoo Finance**: Real-time stock prices, historical data, financial statements, news
- **PostgreSQL Database**: User portfolios, price targets, and alert status
- **Technical Analysis Engine**: Custom algorithms for stock predictions and recommendations