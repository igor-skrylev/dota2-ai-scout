import streamlit as st
import pandas as pd
import numpy as np
import joblib
from pathlib import Path

# Page config
st.set_page_config(page_title="Dota 2 AI Scout", page_icon="🎮", layout="wide")
st.title("🎮 Dota 2 AI Scout — Player Evaluation System")

# Load data
@st.cache_data
def load_data():
    # First try to load sample data (for GitHub demo)
    sample_dir = Path("sample_data")
    if sample_dir.exists() and (sample_dir / "player_efficiency_sample.parquet").exists():
        df_eff = pd.read_parquet(sample_dir / "player_efficiency_sample.parquet")
        df_ts = pd.read_parquet(sample_dir / "player_trueskill_sample.parquet")
    else:
        # Fallback to full data (your local machine)
        output_dir = Path("D:/dota2_experiments/outputs")
        df_eff = pd.read_parquet(output_dir / "player_efficiency_score_v3.parquet")
        df_ts = pd.read_parquet(output_dir / "player_trueskill_ratings.parquet")
    
    df = df_eff.merge(df_ts[['account_id', 'trueskill_rating', 'mu', 'sigma']], on='account_id', how='inner')
    return df

df = load_data()

# Sidebar filters
st.sidebar.header("🔍 Filters")
role_filter = st.sidebar.selectbox("Role", ["All"] + sorted(df['role_name'].unique().tolist()))
min_matches = st.sidebar.slider("Minimum matches", 1, 50, 5)
min_efficiency = st.sidebar.slider("Minimum Efficiency Score", 0, 100, 60)

# Apply filters
filtered_df = df[df['matches_played'] >= min_matches]
filtered_df = filtered_df[filtered_df['efficiency_score_v3'] >= min_efficiency]
if role_filter != "All":
    filtered_df = filtered_df[filtered_df['role_name'] == role_filter]

# Metrics
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Players", len(df))
with col2:
    st.metric("After Filtering", len(filtered_df))
with col3:
    st.metric("Avg Efficiency", f"{filtered_df['efficiency_score_v3'].mean():.1f}")

# Top players table
st.subheader("🏆 Top Players by Efficiency Score")
top_df = filtered_df.nlargest(10, 'efficiency_score_v3')

display_df = top_df[['account_id', 'role_name', 'matches_played', 'efficiency_score_v3', 'trueskill_rating', 'gpm_vs_league', 'dmg_vs_league']].copy()
display_df.columns = ['Account ID', 'Role', 'Matches', 'Efficiency', 'TrueSkill', 'GPM vs League', 'DMG vs League']
display_df['Efficiency'] = display_df['Efficiency'].round(1)
display_df['TrueSkill'] = display_df['TrueSkill'].round(1)
display_df['GPM vs League'] = display_df['GPM vs League'].round(2)
display_df['DMG vs League'] = display_df['DMG vs League'].round(2)

st.dataframe(display_df, use_container_width=True)

# Player search by ID
st.subheader("🔎 Search Player by Account ID")
account_id = st.number_input("Enter Account ID", min_value=0, step=1)

if account_id > 0:
    player = df[df['account_id'] == account_id]
    if len(player) > 0:
        player = player.iloc[0]
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"""
            ### 📋 Player Dossier #{int(player['account_id'])}
            - **Role:** {player['role_name']}
            - **Main Hero:** {int(player['main_hero']) if not pd.isna(player['main_hero']) else 'N/A'}
            - **Matches Played:** {int(player['matches_played'])}
            """)
        with col2:
            role_avg = df[df['role_name'] == player['role_name']]['efficiency_score_v3'].mean()
            eff_vs_role = player['efficiency_score_v3'] - role_avg
            delta_color = "normal" if eff_vs_role > 0 else "inverse"
            st.metric("Efficiency Score", f"{player['efficiency_score_v3']:.1f}", 
                     delta=f"{eff_vs_role:+.1f} vs role avg", delta_color=delta_color)
        
        # Verdict
        st.subheader("💎 AI Scout Verdict")
        if player['efficiency_score_v3'] > 70 and player['dmg_vs_league'] > 1.2:
            st.success("🔥 **SIGN.** Player efficiently converts resources into damage. Hidden gem.")
        elif player['efficiency_score_v3'] > 60:
            st.info("👍 **CONSIDER.** Solid average player.")
        else:
            st.warning("⚠️ **RISKY.** Efficiency below average.")
            
        # Comparison chart
        st.subheader("📊 Comparison vs Role Average")
        role_df = df[df['role_name'] == player['role_name']]
        
        chart_data = pd.DataFrame({
            'Metric': ['GPM vs League', 'DMG vs League', 'Efficiency'],
            'Player': [player['gpm_vs_league'], player['dmg_vs_league'], player['efficiency_score_v3']/100],
            'Role Average': [role_df['gpm_vs_league'].mean(), role_df['dmg_vs_league'].mean(), role_df['efficiency_score_v3'].mean()/100]
        })
        st.bar_chart(chart_data.set_index('Metric'))
    else:
        st.error("Player not found")

st.caption("🎮 Dota 2 AI Scout — Based on pro scene data (2026 season)")