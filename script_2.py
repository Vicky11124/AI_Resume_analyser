# Create requirements.txt file for the application
requirements = """
streamlit==1.28.1
pandas==2.1.3
plotly==5.17.0
PyPDF2==3.0.1
python-docx==1.1.0
nltk==3.8.1
requests==2.31.0
numpy==1.24.3
"""

with open('requirements.txt', 'w') as f:
    f.write(requirements.strip())

print("Created requirements.txt file")
print("\nContents:")
print(requirements)