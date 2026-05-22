import streamlit as st

def apply_custom_styles():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

        html, body, [class*="css"]  {
            font-family: 'Inter', sans-serif;
        }

        /* Main container styling */
        .main {
            background-color: #f8f9fa;
        }
        
        /* Card-like containers for sections */
        div[data-testid="column"] {
            background-color: #ffffff;
            padding: 20px;
            border-radius: 12px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.02);
            border: 1px solid #f0f0f0;
            margin-bottom: 20px;
        }
        
        /* Metric styling */
        [data-testid="stMetricValue"] {
            font-size: 2.5rem;
            font-weight: 700;
            color: #1f77b4;
            letter-spacing: -0.02em;
        }
        
        [data-testid="stMetricLabel"] {
            font-weight: 500;
            color: #666;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }
        
        /* Tab styling */
        .stTabs [data-baseweb="tab-list"] {
            gap: 15px;
            padding: 10px 0;
            background-color: transparent;
        }
        
        .stTabs [data-baseweb="tab"] {
            height: 48px;
            background-color: #ffffff;
            border-radius: 8px;
            padding: 0 24px;
            color: #666;
            font-weight: 500;
            border: 1px solid #eee;
            transition: all 0.2s ease;
        }
        
        .stTabs [aria-selected="true"] {
            background-color: #1f77b4 !important;
            color: #ffffff !important;
            border-color: #1f77b4;
            box-shadow: 0 4px 12px rgba(31, 119, 180, 0.2);
        }
        
        /* Sidebar styling */
        section[data-testid="stSidebar"] {
            background-color: #ffffff;
            border-right: 1px solid #eee;
        }
        
        /* Button styling */
        .stButton > button {
            background-color: #1f77b4;
            color: white;
            border-radius: 8px;
            font-weight: 600;
            padding: 10px 24px;
            border: none;
            transition: all 0.2s ease;
            width: 100%;
        }
        
        .stButton > button:hover {
            background-color: #155a8a;
            box-shadow: 0 4px 12px rgba(31, 119, 180, 0.2);
        }

        /* Input styling */
        .stTextInput input, .stNumberInput input, .stSelectbox select {
            border-radius: 8px !important;
            border: 1px solid #eee !important;
        }

        /* Mobile Optimization */
        @media (max-width: 768px) {
            [data-testid="stMetricValue"] {
                font-size: 1.8rem !important;
            }
            
            div[data-testid="column"] {
                padding: 15px !important;
                margin-bottom: 10px !important;
                width: 100% !important;
                flex: 1 1 100% !important;
            }

            .stTabs [data-baseweb="tab"] {
                padding: 0 12px !important;
                font-size: 0.8rem !important;
            }
            
            h1 {
                font-size: 1.5rem !important;
            }
            
            h2 {
                font-size: 1.2rem !important;
            }
        }
        </style>
    """, unsafe_allow_html=True)
