# caching.py - Caching system for better performance

import streamlit as st
import hashlib
import json
from datetime import datetime, timedelta

@st.cache_data(ttl=3600)  # Cache for 1 hour
def cached_satellite_data(lat, lon):
    """
    Cached version of satellite data fetching
    Same location within 1 hour = instant results
    """
    from satellite_data import get_fused_satellite_data_safe
    return get_fused_satellite_data_safe(lat, lon)

@st.cache_data(ttl=3600)
def cached_ai_analysis(data_json):
    """
    Cache AI analysis results
    """
    from ai_analysis import analyze_satellite_location
    data = json.loads(data_json)
    return analyze_satellite_location(data)

@st.cache_data(ttl=3600)
def cached_image_analysis(image_hash):
    """
    Cache image analysis by file hash
    """
    # This would be called after image is saved
    pass

def get_location_hash(lat, lon, precision=2):
    """
    Create hash for location (rounded to precision)
    This allows nearby locations to share cache
    """
    rounded_lat = round(lat, precision)
    rounded_lon = round(lon, precision)
    location_str = f"{rounded_lat},{rounded_lon}"
    return hashlib.md5(location_str.encode()).hexdigest()

# Usage in app.py:
"""
# Instead of:
satellite_data = get_fused_satellite_data(lat, lon)

# Use:
from caching import cached_satellite_data
satellite_data = cached_satellite_data(lat, lon)
"""

# Session state management
def init_session_state():
    """Initialize all session state variables"""
    if 'analysis_history' not in st.session_state:
        st.session_state['analysis_history'] = []
    
    if 'current_analysis' not in st.session_state:
        st.session_state['current_analysis'] = None
    
    if 'user_preferences' not in st.session_state:
        st.session_state['user_preferences'] = {
            'default_zoom': 5,
            'preferred_satellite': 'all',
            'analysis_depth': 'standard'
        }

def add_to_history(analysis_type, location, result):
    """Add analysis to history"""
    entry = {
        'timestamp': datetime.now().isoformat(),
        'type': analysis_type,
        'location': location,
        'result_summary': str(result)[:200]  # Store short summary
    }
    
    if 'analysis_history' not in st.session_state:
        st.session_state['analysis_history'] = []
    
    st.session_state['analysis_history'].append(entry)
    
    # Keep only last 50 entries
    if len(st.session_state['analysis_history']) > 50:
        st.session_state['analysis_history'] = st.session_state['analysis_history'][-50:]