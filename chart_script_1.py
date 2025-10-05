import plotly.graph_objects as go

# Data from the provided JSON
skills = ["Python", "JavaScript", "Git", "SQL", "API Development", "Testing", "Data Structures", "Algorithms"]
required = [100, 100, 100, 100, 100, 100, 100, 100]  # All skills required at 100%
user_has = [100, 100, 100, 100, 0, 0, 0, 0]  # User has first 4 skills at 100%, missing last 4 at 0%
match_status = ["Match", "Match", "Match", "Match", "Gap", "Gap", "Gap", "Gap"]

fig = go.Figure()

# Add Required bars (all at 100% with consistent color)
fig.add_trace(go.Bar(
    name='Required',
    x=skills,
    y=required,
    marker_color='#5D878F',
    text=[f'{val}%' for val in required],
    textposition='inside',
    textfont=dict(color='white', size=10),
    width=0.35
))

# Add User Has bars with different colors for matches vs gaps
user_colors = []
user_text_colors = []
for i, status in enumerate(match_status):
    if status == 'Match':
        user_colors.append('#1FB8CD')  # Cyan for skills user has
        user_text_colors.append('white')
    else:
        user_colors.append('#DB4545')  # Red for skill gaps
        user_text_colors.append('white')

fig.add_trace(go.Bar(
    name='User Has',
    x=skills,
    y=user_has,
    marker_color=user_colors,
    text=[f'{val}%' for val in user_has],
    textposition='inside',
    textfont=dict(color='white', size=10),
    width=0.35
))

# Update layout
fig.update_layout(
    title='SW Engineer Skill Gap Analysis',
    xaxis_title='Skills',
    yaxis_title='Proficiency %',
    barmode='group',
    bargap=0.2,
    bargroupgap=0.1,
    legend=dict(orientation='h', yanchor='bottom', y=1.05, xanchor='center', x=0.5)
)

# Update axes
fig.update_yaxes(range=[0, 110])
fig.update_xaxes(tickangle=45)

# Add cliponaxis for better display
fig.update_traces(cliponaxis=False)

# Save as both PNG and SVG
fig.write_image('skill_gap_chart.png')
fig.write_image('skill_gap_chart.svg', format='svg')

fig.show()