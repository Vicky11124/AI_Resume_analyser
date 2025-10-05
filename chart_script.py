# Create a Plotly-based flowchart for the resume skills analyzer workflow
import plotly.graph_objects as go
import plotly.express as px

# Define the workflow steps
steps = [
    "Upload Resume",
    "Extract Text", 
    "Select Job Role",
    "Load Requirements",
    "NLP Analysis",
    "Compare Skills",
    "Calculate Match",
    "Learning Roadmap", 
    "Show Results",
    "Learning Resources"
]

# Create positions for each step in a vertical flow
x_pos = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
y_pos = [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]

# Colors from the brand palette
colors = ['#1FB8CD', '#DB4545', '#2E8B57', '#5D878F', '#D2BA4C', 
          '#B4413C', '#964325', '#944454', '#13343B', '#DB4545']

fig = go.Figure()

# Add nodes (boxes for each step)
for i, (step, x, y, color) in enumerate(zip(steps, x_pos, y_pos, colors)):
    fig.add_trace(go.Scatter(
        x=[x], y=[y],
        mode='markers+text',
        marker=dict(
            size=100, 
            color=color, 
            line=dict(width=3, color='white'),
            symbol='square'
        ),
        text=step,
        textposition="middle center",
        textfont=dict(size=11, color='white', family='Arial Black'),
        showlegend=False,
        hoverinfo='text',
        hovertext=f"Step {i+1}: {step}"
    ))

# Add connecting arrows between steps
for i in range(len(steps)-1):
    # Add arrow line
    fig.add_trace(go.Scatter(
        x=[x_pos[i], x_pos[i+1]], 
        y=[y_pos[i]-0.4, y_pos[i+1]+0.4],
        mode='lines',
        line=dict(width=4, color='#333333'),
        showlegend=False,
        hoverinfo='skip'
    ))
    
    # Add arrow head
    fig.add_trace(go.Scatter(
        x=[x_pos[i+1]], 
        y=[y_pos[i+1]+0.4],
        mode='markers',
        marker=dict(
            size=20, 
            color='#333333', 
            symbol='triangle-up'
        ),
        showlegend=False,
        hoverinfo='skip'
    ))

fig.update_layout(
    title="Resume Skills Analyzer Workflow",
    xaxis=dict(
        showgrid=False, 
        zeroline=False, 
        showticklabels=False, 
        range=[-3, 3]
    ),
    yaxis=dict(
        showgrid=False, 
        zeroline=False, 
        showticklabels=False, 
        range=[-0.5, 9.5]
    ),
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)',
    showlegend=False
)

# Save as PNG and SVG
fig.write_image("resume_workflow.png")
fig.write_image("resume_workflow.svg", format="svg")

print("Resume analyzer workflow chart created successfully!")