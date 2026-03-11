import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

def plot_skill_distribution(extracted_skills):
    categories = []
    counts = []
    for cat, skills in extracted_skills.items():
        if len(skills) > 0:
            categories.append(cat)
            counts.append(len(skills))
            
    if not categories:
        return px.pie(title="No Skills Detected")
        
    df = pd.DataFrame({'Category': categories, 'Count': counts})
    fig = px.pie(df, values='Count', names='Category', title='Skill Distribution',
                 hole=0.4, color_discrete_sequence=px.colors.sequential.Teal)
    fig.update_layout(margin=dict(t=40, b=0, l=0, r=0))
    return fig

def plot_ats_score_gauge(score):
    fig = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = score,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "ATS Compatibility Score", 'font': {'size': 20}},
        gauge = {
            'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "darkblue"},
            'bar': {'color': "#1e3a8a"},
            'bgcolor': "white",
            'borderwidth': 2,
            'bordercolor': "gray",
            'steps': [
                {'range': [0, 40], 'color': '#ef4444'},
                {'range': [40, 70], 'color': '#f59e0b'},
                {'range': [70, 100], 'color': '#10b981'}],
        }
    ))
    fig.update_layout(margin=dict(t=40, b=0, l=0, r=0))
    return fig
