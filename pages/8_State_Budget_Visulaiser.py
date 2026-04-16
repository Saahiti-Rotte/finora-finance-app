import streamlit as st
import pandas as pd
from geopy.geocoders import Nominatim
import pydeck as pdk
import plotly.express as px
import plotly.graph_objects as go
import requests
import time
import re
import numpy as np

# Set page config
st.set_page_config(
    page_title="Indian State Budget Visualizer",
    page_icon="📊",
    layout="wide"
)

# App title
st.title("📊 Indian State Budget Visualizer (2025)")
st.markdown("---")

# Initialize session state
if 'df_processed' not in st.session_state:
    st.session_state.df_processed = None
if 'geocoding_done' not in st.session_state:
    st.session_state.geocoding_done = False

# Load CSV file
uploaded_file = st.file_uploader("Upload your budget CSV file", type=["csv"])

if uploaded_file is not None:
    try:
        # Read CSV with different encodings
        encodings = ['utf-8', 'latin-1', 'cp1252', 'iso-8859-1']
        df = None
        
        for encoding in encodings:
            try:
                df = pd.read_csv(uploaded_file, encoding=encoding)
                st.success(f"✅ File loaded successfully with {encoding} encoding")
                break
            except:
                continue
        
        if df is None:
            st.error("❌ Could not read the CSV file. Please check the file format.")
            st.stop()

        # Clean column names
        df.columns = df.columns.str.strip().str.replace('\n', '').str.replace('\r', '')
        
        st.write("🔍 *Available Columns:*", df.columns.tolist())
        st.write("📊 *Data Shape:*", df.shape)

        # Show preview
        with st.expander("👀 Preview Raw Data"):
            st.dataframe(df.head())

        # Column selection
        st.subheader("📋 Select Your Columns")
        col1, col2 = st.columns(2)
        
        # Auto-detect state columns
        state_candidates = [col for col in df.columns if any(word in col.lower() for word in ['state', 'province', 'region', 'area'])]
        budget_candidates = [col for col in df.columns if any(word in col.lower() for word in ['budget', 'amount', 'allocation', 'fund', 'crore', 'money'])]
        
        with col1:
            if state_candidates:
                state_col = st.selectbox("Select State Column:", state_candidates, index=0)
            else:
                state_col = st.selectbox("Select State Column:", df.columns.tolist())
        
        with col2:
            if budget_candidates:
                budget_col = st.selectbox("Select Budget Column:", budget_candidates, index=0)
            else:
                budget_col = st.selectbox("Select Budget Column:", df.columns.tolist())

        if state_col and budget_col:
            # Process data button
            if st.button("🔄 Process Data"):
                with st.spinner("Processing data..."):
                    # Create working dataframe
                    work_df = df[[state_col, budget_col]].copy()
                    work_df.columns = ['State', 'Budget_Original']
                    
                    # Remove empty rows
                    work_df = work_df.dropna().reset_index(drop=True)
                    
                    # Extract budget values
                    def extract_budget_value(budget_str):
                        if pd.isna(budget_str):
                            return None
                        
                        budget_str = str(budget_str).strip()
                        budget_str = re.sub(r'[₹$,]', '', budget_str)
                        budget_str = re.sub(r'\s+', ' ', budget_str)
                        
                        patterns = [
                            (r'(\d+(?:\.\d+)?)\s*(?:thousand\s*)?crore', 1),
                            (r'(\d+(?:\.\d+)?)\s*lakh', 0.01),
                            (r'(\d+(?:\.\d+)?)\s*billion', 100),
                            (r'(\d+(?:\.\d+)?)\s*million', 0.1),
                            (r'(\d+(?:\.\d+)?)\s*k', 0.001),
                            (r'(\d+(?:\.\d+)?)(?:\s*crore)?$', 1),
                        ]
                        
                        for pattern, multiplier in patterns:
                            match = re.search(pattern, budget_str.lower())
                            if match:
                                try:
                                    number = float(match.group(1)) * multiplier
                                    if 'thousand crore' in budget_str.lower():
                                        number *= 1000
                                    return number
                                except ValueError:
                                    continue
                        
                        # Extract first number if no pattern matches
                        numbers = re.findall(r'(\d+(?:\.\d+)?)', budget_str)
                        if numbers:
                            return float(numbers[0])
                        
                        return None

                    # Clean state names
                    def clean_state_name(state_name):
                        if pd.isna(state_name):
                            return state_name
                        
                        state_str = str(state_name).strip()
                        state_str = re.sub(r'₹[\d,]+', '', state_str)
                        state_str = re.sub(r'\d+\s*crore.*', '', state_str)
                        state_str = re.sub(r'\(.*\)', '', state_str)
                        state_str = re.sub(r'\s+', ' ', state_str).strip()
                        
                        return state_str

                    # Apply cleaning
                    work_df['Budget_Crore'] = work_df['Budget_Original'].apply(extract_budget_value)
                    work_df['State'] = work_df['State'].apply(clean_state_name)
                    
                    # Filter valid data
                    work_df = work_df.dropna(subset=['Budget_Crore'])
                    work_df = work_df[work_df['Budget_Crore'] > 0]
                    work_df = work_df[work_df['State'].str.len() > 2]
                    
                    if len(work_df) == 0:
                        st.error("❌ No valid budget data found. Please check your data format.")
                        st.stop()
                    
                    # Store in session state
                    st.session_state.df_processed = work_df
                    st.success(f"✅ Successfully processed {len(work_df)} records")

            # Show processed data if available
            if st.session_state.df_processed is not None:
                work_df = st.session_state.df_processed
                
                st.subheader("🧹 Processed Data")
                st.dataframe(work_df.head(10))
                
                # Geocoding section
                st.subheader("📍 Geographic Mapping")
                
                if not st.session_state.geocoding_done:
                    st.info("💡 Click below to add geographic coordinates for mapping")
                    
                    if st.button("🌍 Start Geocoding (This may take a few minutes)"):
                        with st.spinner("Geocoding states... Please wait..."):
                            geolocator = Nominatim(user_agent="budget_app_2025", timeout=15)
                            
                            def geocode_state(state_name):
                                try:
                                    state_clean = str(state_name).strip()
                                    search_queries = [
                                        f"{state_clean}, India",
                                        f"{state_clean} state, India",
                                        f"{state_clean} India"
                                    ]
                                    
                                    for query in search_queries:
                                        try:
                                            location = geolocator.geocode(query, timeout=15)
                                            if location:
                                                return location.latitude, location.longitude
                                            time.sleep(1)  # Rate limiting
                                        except:
                                            continue
                                    
                                    return None, None
                                except:
                                    return None, None

                            # Progress tracking
                            progress = st.progress(0)
                            status = st.empty()
                            
                            coords = []
                            for i, state in enumerate(work_df['State']):
                                status.text(f"Geocoding: {state} ({i+1}/{len(work_df)})")
                                lat, lon = geocode_state(state)
                                coords.append({'lat': lat, 'lon': lon})
                                progress.progress((i + 1) / len(work_df))
                                time.sleep(0.5)
                            
                            # Add coordinates
                            coords_df = pd.DataFrame(coords)
                            work_df = pd.concat([work_df.reset_index(drop=True), coords_df], axis=1)
                            
                            # Update session state
                            st.session_state.df_processed = work_df
                            st.session_state.geocoding_done = True
                            
                            progress.empty()
                            status.empty()
                            st.success("✅ Geocoding completed!")
                            st.rerun()

                # Show maps and analysis if geocoding is done
                if st.session_state.geocoding_done:
                    work_df = st.session_state.df_processed
                    
                    # Filter data with valid coordinates
                    valid_coords = work_df.dropna(subset=['lat', 'lon']).copy()
                    
                    if len(valid_coords) == 0:
                        st.error("❌ No valid coordinates found. Please try geocoding again.")
                    else:
                        st.success(f"✅ {len(valid_coords)} states successfully mapped")
                        
                        # Create maps and visualizations
                        st.markdown("---")
                        st.header("🗺 Interactive Maps & Analysis")
                        
                        # Simple map - THIS IS THE FIXED VERSION
                        st.subheader("📍 State Locations")
                        # Only pass the exact columns st.map expects
                        map_data = valid_coords[['lat', 'lon']].copy()
                        st.map(map_data)
                        
                        # Enhanced PyDeck map
                        st.subheader("🎯 Budget Visualization Map")
                        
                        # Calculate circle sizes based on budget
                        max_budget = valid_coords['Budget_Crore'].max()
                        min_budget = valid_coords['Budget_Crore'].min()
                        
                        if max_budget != min_budget:
                            valid_coords['radius'] = 10000 + (valid_coords['Budget_Crore'] - min_budget) / (max_budget - min_budget) * 90000
                        else:
                            valid_coords['radius'] = 50000
                        
                        # Color coding
                        valid_coords['color_r'] = 255 - ((valid_coords['Budget_Crore'] - min_budget) / (max_budget - min_budget) * 100).fillna(0)
                        valid_coords['color_g'] = ((valid_coords['Budget_Crore'] - min_budget) / (max_budget - min_budget) * 200).fillna(100)
                        valid_coords['color_b'] = 50
                        
                        # PyDeck layer
                        layer = pdk.Layer(
                            "ScatterplotLayer",
                            data=valid_coords,
                            get_position='[lon, lat]',
                            get_radius='radius',
                            get_fill_color='[color_r, color_g, color_b, 180]',
                            pickable=True,
                            auto_highlight=True,
                        )
                        
                        # View state
                        view_state = pdk.ViewState(
                            latitude=valid_coords['lat'].mean(),
                            longitude=valid_coords['lon'].mean(),
                            zoom=4.5,
                            pitch=20,
                        )
                        
                        # Render deck
                        st.pydeck_chart(pdk.Deck(
                            layers=[layer],
                            initial_view_state=view_state,
                            tooltip={
                                'html': '<b>{State}</b><br/>Budget: ₹{Budget_Crore} Crore',
                                'style': {
                                    'backgroundColor': 'steelblue',
                                    'color': 'white',
                                    'fontSize': '14px',
                                    'padding': '10px'
                                }
                            }
                        ))
                        
                        # Charts section
                        st.markdown("---")
                        st.header("📊 Budget Analysis")
                        
                        col1, col2 = st.columns(2)
                        
                        # Bar chart
                        with col1:
                            st.subheader("🏆 Top 15 States")
                            top_15 = valid_coords.nlargest(15, 'Budget_Crore').sort_values('Budget_Crore')
                            
                            fig_bar = px.bar(
                                top_15,
                                x='Budget_Crore',
                                y='State',
                                orientation='h',
                                title='Budget Comparison (₹ Crore)',
                                color='Budget_Crore',
                                color_continuous_scale='viridis'
                            )
                            fig_bar.update_layout(height=500, showlegend=False)
                            st.plotly_chart(fig_bar, use_container_width=True)
                        
                        # Pie chart
                        with col2:
                            st.subheader("🥧 Budget Distribution")
                            top_10 = valid_coords.nlargest(10, 'Budget_Crore')
                            
                            fig_pie = px.pie(
                                top_10,
                                values='Budget_Crore',
                                names='State',
                                title='Top 10 States Budget Share'
                            )
                            fig_pie.update_layout(height=500)
                            st.plotly_chart(fig_pie, use_container_width=True)
                        
                        # Statistics
                        st.subheader("📈 Summary Statistics")
                        
                        col1, col2, col3, col4 = st.columns(4)
                        with col1:
                            st.metric("Total States", len(valid_coords))
                        with col2:
                            st.metric("Total Budget", f"₹{valid_coords['Budget_Crore'].sum():,.0f} Cr")
                        with col3:
                            st.metric("Average Budget", f"₹{valid_coords['Budget_Crore'].mean():,.0f} Cr")
                        with col4:
                            st.metric("Highest Budget", f"₹{valid_coords['Budget_Crore'].max():,.0f} Cr")
                        
                        # Data table
                        st.subheader("📋 Complete Data")
                        display_df = valid_coords[['State', 'Budget_Crore', 'Budget_Original']].sort_values('Budget_Crore', ascending=False)
                        display_df['Rank'] = range(1, len(display_df) + 1)
                        display_df = display_df[['Rank', 'State', 'Budget_Crore', 'Budget_Original']]
                        st.dataframe(display_df, use_container_width=True)
                        
                        # Download option
                        csv = display_df.to_csv(index=False)
                        st.download_button(
                            label="📥 Download Processed Data",
                            data=csv,
                            file_name="indian_state_budgets_processed.csv",
                            mime="text/csv"
                        )

    except Exception as e:
        st.error(f"❌ Error: {str(e)}")
        st.info("Please check your CSV file format and try again.")

else:
    st.info("📁 Please upload a CSV file to get started!")
    
    st.markdown("""
    ### 📋 Expected CSV Format:
    Your CSV should contain:
    - *State Column*: Names of Indian states
    - *Budget Column*: Budget values in various formats
    
    ### 💰 Supported Budget Formats:
    - 279 crore
    - ₹500 lakh 
    - 2.5 thousand crore
    - 33 billion
    - 330 million
    - Plain numbers (assumed as crores)
    
    ### 🚀 How to Use:
    1. Upload your CSV file
    2. Select the correct State and Budget columns
    3. Click "Process Data" to clean the data
    4. Click "Start Geocoding" to add map coordinates
    5. Explore the interactive maps and charts
    """)
    
    # Sample data
    with st.expander("📊 Sample CSV Format"):
        sample_data = pd.DataFrame({
            'State': ['Andhra Pradesh', 'Assam', 'Bihar', 'Gujarat', 'Karnataka'],
            'Budget': ['279 crore', '263000 crore', '261885 crore', '₹500 lakh', '150 thousand crore']
        })
        st.dataframe(sample_data)
