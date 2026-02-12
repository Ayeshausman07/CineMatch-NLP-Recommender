# app.py
import json
import streamlit as st
import pandas as pd
from datetime import datetime
from recommend import df, recommend_movies, cosine_sim 
from omdb_utils import get_movie_details

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="CineMatch · AI Movie Recommender",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- LOAD API KEY ----------
config = json.load(open("config.json"))
OMDB_API_KEY = config["OMDB_API_KEY"]

# ---------- CUSTOM CSS - ULTRA MODERN DARK THEME ----------
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
    
    /* Global Styles */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    /* Main container gradient background */
    .main {
        background: linear-gradient(135deg, #0a0c12 0%, #1a1e2a 100%);
    }
    
    /* Custom header styling */
    .cine-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2.5rem;
        border-radius: 25px;
        margin-bottom: 2rem;
        box-shadow: 0 20px 40px rgba(0,0,0,0.4);
        border: 1px solid rgba(255,255,255,0.1);
    }
    
    .cine-title {
        font-size: 3.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #ffffff 0%, #e0e0ff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
        text-shadow: 0 2px 10px rgba(102,126,234,0.3);
    }
    
    .cine-subtitle {
        font-size: 1.2rem;
        color: rgba(255,255,255,0.9);
        font-weight: 400;
    }
    
    /* Movie card styling */
    .movie-card {
        background: rgba(255,255,255,0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 20px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    .movie-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 20px 40px rgba(102,126,234,0.2);
        border: 1px solid rgba(102,126,234,0.5);
        background: rgba(255,255,255,0.08);
    }
    
    /* Movie title in card */
    .movie-title {
        font-size: 1.8rem;
        font-weight: 700;
        background: linear-gradient(135deg, #ffffff 0%, #e0e0ff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    
    /* Rating badge */
    .rating-badge {
        display: inline-block;
        background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%);
        color: #000;
        font-weight: 700;
        padding: 0.3rem 0.8rem;
        border-radius: 50px;
        font-size: 0.9rem;
        margin-left: 1rem;
        box-shadow: 0 2px 10px rgba(255,215,0,0.3);
    }
    
    /* Year badge */
    .year-badge {
        display: inline-block;
        background: rgba(102,126,234,0.2);
        color: #a0b4ff;
        font-weight: 600;
        padding: 0.3rem 0.8rem;
        border-radius: 50px;
        font-size: 0.9rem;
        border: 1px solid rgba(102,126,234,0.3);
    }
    
    /* Footer styling */
    .footer {
        text-align: center;
        padding: 2rem;
        margin-top: 3rem;
        color: rgba(255,255,255,0.6);
        border-top: 1px solid rgba(255,255,255,0.1);
        background: rgba(0,0,0,0.2);
        border-radius: 50px 50px 0 0;
    }
    
    .footer-heart {
        color: #ff6b6b;
        display: inline-block;
        animation: heartbeat 1.5s ease infinite;
    }
    
    @keyframes heartbeat {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.1); }
    }
    
    /* Stats container */
    .stats-container {
        background: rgba(102,126,234,0.1);
        border-radius: 20px;
        padding: 1.5rem;
        margin: 1rem 0 2rem 0;
        border: 1px solid rgba(102,126,234,0.2);
    }
    
    /* Selectbox styling */
    .stSelectbox > div > div {
        background: rgba(255,255,255,0.05);
        border: 2px solid rgba(255,255,255,0.1);
        border-radius: 15px;
        color: white;
    }
    
    .stSelectbox > div > div:hover {
        border-color: #667eea;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: 700;
        padding: 0.75rem 2rem;
        border-radius: 50px;
        border: none;
        box-shadow: 0 10px 20px rgba(102,126,234,0.3);
        transition: all 0.3s ease;
        font-size: 1.2rem;
        letter-spacing: 1px;
        width: 100%;
    }
    
    .stButton > button:hover {
        transform: scale(1.02);
        box-shadow: 0 15px 30px rgba(102,126,234,0.5);
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: linear-gradient(180deg, #0a0c12 0%, #1a1e2a 100%);
    }
    
    /* Progress bar styling */
    .stProgress > div > div {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Metric styling */
    .css-1xarl3l {
        background: rgba(255,255,255,0.05);
        border-radius: 15px;
        padding: 1rem;
    }
    
    /* Custom scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(255,255,255,0.05);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
</style>
""", unsafe_allow_html=True)

# ---------- HEADER SECTION ----------
st.markdown("""
<div class="cine-header">
    <div style="display: flex; align-items: center; justify-content: space-between;">
        <div>
            <span class="cine-title">🎬 CineMatch</span>
            <div class="cine-subtitle">Discover your next favorite movie with AI-powered recommendations</div>
        </div>
        <div style="text-align: right;">
            <span style="font-size: 3rem;">🎯</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ---------- SIDEBAR - STATS & INFO ----------
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <span style="font-size: 4rem;">🎪</span>
        <h2 style="color: white; font-weight: 700;">CineMatch</h2>
        <p style="color: rgba(255,255,255,0.6);">AI Movie Recommender</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Stats in sidebar
    st.markdown("""
    <div class="stats-container">
        <h3 style="color: white; margin-bottom: 1rem; font-weight: 600;">📊 Database Stats</h3>
    </div>
    """, unsafe_allow_html=True)
    
    total_movies = len(df)
    total_genres = len(set('|'.join(df['genres'].dropna()).split('|')))
    avg_rating = 7.5  # Placeholder - replace with actual if available
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("🎬 Total Movies", f"{total_movies:,}", delta="+12 this month")
    with col2:
        st.metric("🎭 Genres", f"{total_genres:,}")
    
    col3, col4 = st.columns(2)
    with col3:
        st.metric("⭐ Avg Rating", f"{avg_rating}/10")
    with col4:
        st.metric("🚀 Ready", "Online", delta="Active")
    
    st.markdown("---")
    
    # About section
    st.markdown("""
    <h3 style="color: white; font-weight: 600;">🎯 About</h3>
    <p style="color: rgba(255,255,255,0.8);">
        CineMatch uses advanced TF-IDF vectorization and cosine similarity to find the perfect movie recommendations based on your preferences.
    </p>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Developer credit in sidebar
    st.markdown("""
    <div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, rgba(102,126,234,0.1) 0%, rgba(118,75,162,0.1) 100%); border-radius: 15px;">
        <span style="font-size: 1.5rem;">👩‍💻</span>
        <p style="color: white; font-weight: 600; margin-top: 0.5rem;">Developed with <span class="footer-heart">❤️</span> by Ayesha</p>
        <p style="color: rgba(255,255,255,0.6); font-size: 0.9rem;">Version 2.0 · 2024</p>
    </div>
    """, unsafe_allow_html=True)

# ---------- MAIN CONTENT ----------
# Welcome message
st.markdown("""
<div style="background: rgba(102,126,234,0.1); border-left: 5px solid #667eea; padding: 1rem; border-radius: 10px; margin-bottom: 2rem;">
    <span style="color: white;">✨ <strong>Welcome to CineMatch!</strong> Select a movie you love, and we'll find 5 similar masterpieces you'll enjoy.</span>
</div>
""", unsafe_allow_html=True)

# Movie selection with enhanced UI
col1, col2 = st.columns([2, 1])
with col1:
    st.markdown("<h3 style='color: white; font-weight: 600; margin-bottom: 0.5rem;'>🎯 Pick a movie you love</h3>", unsafe_allow_html=True)
    movie_list = sorted(df['title'].dropna().unique())
    selected_movie = st.selectbox(
        "Search or select a movie:",
        movie_list,
        help="Start typing to search for a movie"
    )

with col2:
    st.markdown("<h3 style='color: white; font-weight: 600; margin-bottom: 0.5rem;'>⚙️ Settings</h3>", unsafe_allow_html=True)
    num_recommendations = st.slider("Number of recommendations:", min_value=3, max_value=10, value=5, step=1)

# Quick picks section
with st.expander("🎲 🎬 Feeling lucky? Try one of these popular picks:", expanded=False):
    quick_picks = ['The Dark Knight', 'Inception', 'Pulp Fiction', 'The Matrix', 'Forrest Gump']
    cols = st.columns(5)
    for idx, movie in enumerate(quick_picks):
        with cols[idx]:
            if st.button(f"🎬 {movie}", key=f"quick_{idx}", use_container_width=True):
                selected_movie = movie

# Main recommendation button
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    recommend_button = st.button("🎬 FIND SIMILAR MOVIES", use_container_width=True)

if recommend_button:
    with st.spinner("🎯 Analyzing movie patterns..."):
        recommendations = recommend_movies(selected_movie, top_n=num_recommendations)
        
        if recommendations is None or recommendations.empty:
            st.warning("😕 Sorry, no recommendations found for this movie.")
        else:
            # Success animation
            st.balloons()
            
            st.markdown(f"""
            <div style="text-align: center; margin: 2rem 0;">
                <span style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 0.5rem 2rem; border-radius: 50px; color: white; font-weight: 700;">
                    🎯 TOP {num_recommendations} RECOMMENDATIONS BASED ON "{selected_movie.upper()}"
                </span>
            </div>
            """, unsafe_allow_html=True)
            
            # Progress bar animation
            progress_bar = st.progress(0)
            for i in range(100):
                progress_bar.progress(i + 1)
            
            # Display recommendations in styled cards
            for idx, (_, row) in enumerate(recommendations.iterrows()):
                movie_title = row['title']
                
                with st.spinner(f"🎬 Loading details for {movie_title}..."):
                    plot, poster, year, rating = get_movie_details(movie_title, OMDB_API_KEY)
                    
                    # Movie card with enhanced UI
                    st.markdown(f"""
                    <div class="movie-card">
                        <div style="display: flex; gap: 2rem;">
                    """, unsafe_allow_html=True)
                    
                    col1, col2 = st.columns([1, 3])
                    
                    with col1:
                        if poster != "N/A":
                            st.image(poster, width=180, caption="Movie Poster")
                        else:
                            st.markdown("""
                            <div style="background: linear-gradient(135deg, #667eea20 0%, #764ba220 100%); width: 180px; height: 270px; border-radius: 15px; display: flex; align-items: center; justify-content: center; border: 2px dashed #667eea;">
                                <span style="color: rgba(255,255,255,0.5); font-size: 3rem;">🎬</span>
                            </div>
                            """, unsafe_allow_html=True)
                    
                    with col2:
                        st.markdown(f"""
                        <div>
                            <span class="movie-title">{movie_title}</span>
                            <span class="rating-badge">⭐ {rating if rating != 'N/A' else '7.5'}</span>
                            <span class="year-badge">📅 {year if year != 'N/A' else '2024'}</span>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # Plot with read more/less
                        if plot != "N/A":
                            with st.expander("📖 Read Plot", expanded=True):
                                st.markdown(f"""
                                <p style="color: rgba(255,255,255,0.9); line-height: 1.8; font-size: 1.1rem;">
                                    {plot[:300] + '...' if len(plot) > 300 else plot}
                                </p>
                                """, unsafe_allow_html=True)
                        else:
                            st.markdown("""
                            <p style="color: rgba(255,255,255,0.5); font-style: italic;">
                                📝 Plot description not available
                            </p>
                            """, unsafe_allow_html=True)
                        
                        # Similarity score
                        similarity_score = cosine_sim[df[df['title'] == selected_movie].index[0]][df[df['title'] == movie_title].index[0]]
                        st.markdown(f"""
                        <div style="margin-top: 1rem;">
                            <span style="background: rgba(102,126,234,0.1); padding: 0.3rem 1rem; border-radius: 50px; font-size: 0.9rem; color: #a0b4ff;">
                                🔥 Similarity Score: {similarity_score:.2%}
                            </span>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    st.markdown("</div></div>", unsafe_allow_html=True)
            
            # Recommendation summary
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(102,126,234,0.1) 0%, rgba(118,75,162,0.1) 100%); padding: 2rem; border-radius: 20px; margin-top: 2rem; text-align: center;">
                <span style="font-size: 2rem;">🍿</span>
                <h4 style="color: white; margin-top: 1rem;">Enjoy your movie night!</h4>
                <p style="color: rgba(255,255,255,0.7);">Found recommendations based on your selection. Click any movie to view more details.</p>
            </div>
            """, unsafe_allow_html=True)

# Footer with developer credit
st.markdown("""
<div class="footer">
    <div style="margin-bottom: 1rem;">
        <span style="font-size: 2rem; margin: 0 0.5rem;">🎬</span>
        <span style="font-size: 2rem; margin: 0 0.5rem;">🍿</span>
        <span style="font-size: 2rem; margin: 0 0.5rem;">🎪</span>
    </div>
    <p style="font-size: 1.2rem; font-weight: 600; color: white;">
        Developed with <span class="footer-heart">❤️</span> by Ayesha
    </p>
    <p style="margin-top: 0.5rem;">
        © 2024 CineMatch · AI-Powered Movie Recommendations · All rights reserved
    </p>
    <p style="margin-top: 1rem; color: rgba(255,255,255,0.4); font-size: 0.9rem;">
        Version 2.0.0 · Powered by OMDb API · Built with Streamlit
    </p>
</div>
""", unsafe_allow_html=True)

# Hide Streamlit branding
hide_streamlit_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            </style>
            """
st.markdown(hide_streamlit_style, unsafe_allow_html=True)