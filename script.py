import pandas as pd
import json

# Create a comprehensive skills database with various job roles and their required skills
skills_data = {
    'job_role': [
        'Software Engineer', 'Data Scientist', 'Machine Learning Engineer', 'Full Stack Developer',
        'DevOps Engineer', 'Product Manager', 'UI/UX Designer', 'Database Administrator',
        'Mobile App Developer', 'Cloud Architect', 'Cybersecurity Analyst', 'Business Analyst',
        'AI Research Scientist', 'Frontend Developer', 'Backend Developer', 'QA Engineer',
        'System Administrator', 'Data Engineer', 'Blockchain Developer', 'Game Developer'
    ],
    'required_skills': [
        ['Python', 'JavaScript', 'Git', 'SQL', 'API Development', 'Testing', 'Data Structures', 'Algorithms'],
        ['Python', 'R', 'Machine Learning', 'Statistics', 'SQL', 'Pandas', 'NumPy', 'Data Visualization', 'Jupyter'],
        ['Python', 'TensorFlow', 'PyTorch', 'Machine Learning', 'Deep Learning', 'Docker', 'Kubernetes', 'MLOps'],
        ['JavaScript', 'React', 'Node.js', 'HTML', 'CSS', 'MongoDB', 'Express.js', 'Git', 'RESTful APIs'],
        ['Docker', 'Kubernetes', 'AWS', 'Linux', 'CI/CD', 'Terraform', 'Jenkins', 'Monitoring', 'Scripting'],
        ['Product Strategy', 'Market Research', 'Agile', 'Data Analysis', 'Project Management', 'Communication', 'Leadership'],
        ['Figma', 'Adobe XD', 'Sketch', 'User Research', 'Prototyping', 'HTML/CSS', 'JavaScript', 'Design Thinking'],
        ['SQL', 'MySQL', 'PostgreSQL', 'Database Design', 'Performance Tuning', 'Backup Recovery', 'Data Security'],
        ['Swift', 'Kotlin', 'React Native', 'Flutter', 'Dart', 'iOS Development', 'Android Development', 'API Integration'],
        ['AWS', 'Azure', 'Google Cloud', 'Microservices', 'Serverless', 'Containerization', 'Architecture Design'],
        ['Network Security', 'Penetration Testing', 'Risk Assessment', 'SIEM', 'Incident Response', 'Compliance'],
        ['Requirements Analysis', 'Process Modeling', 'SQL', 'Excel', 'Tableau', 'Stakeholder Management', 'Documentation'],
        ['Deep Learning', 'Neural Networks', 'Research Methodology', 'Python', 'TensorFlow', 'Academic Writing', 'Mathematics'],
        ['HTML', 'CSS', 'JavaScript', 'React', 'Vue.js', 'Responsive Design', 'Web Performance', 'Git'],
        ['Python', 'Java', 'Node.js', 'Database Design', 'API Development', 'Server Management', 'Microservices'],
        ['Testing Frameworks', 'Test Automation', 'Selenium', 'Bug Tracking', 'Test Planning', 'Quality Assurance'],
        ['Linux', 'Windows Server', 'Network Administration', 'Shell Scripting', 'System Monitoring', 'Troubleshooting'],
        ['Python', 'SQL', 'Apache Spark', 'Hadoop', 'ETL', 'Data Pipelines', 'Big Data', 'Cloud Platforms'],
        ['Solidity', 'Ethereum', 'Smart Contracts', 'Web3', 'Cryptocurrency', 'DeFi', 'Consensus Algorithms'],
        ['Unity', 'Unreal Engine', 'C#', 'C++', 'Game Design', '3D Modeling', 'Physics', 'Graphics Programming']
    ]
}

# Create DataFrame
skills_df = pd.DataFrame(skills_data)

# Convert to a more usable format for JSON storage
skills_dict = {}
for idx, row in skills_df.iterrows():
    skills_dict[row['job_role']] = row['required_skills']

# Save as CSV for the application
skills_df.to_csv('job_skills_database.csv', index=False)

# Create a learning resources database
learning_resources = {
    'skill': [
        'Python', 'JavaScript', 'React', 'Machine Learning', 'Data Science', 'SQL', 'AWS', 'Docker',
        'Git', 'Node.js', 'Flutter', 'Swift', 'Kotlin', 'TensorFlow', 'Deep Learning', 'Statistics',
        'HTML/CSS', 'MongoDB', 'PostgreSQL', 'Kubernetes', 'Linux', 'Figma', 'Adobe XD', 'Unity',
        'Blockchain', 'Cybersecurity', 'DevOps', 'Agile', 'Project Management', 'UI/UX Design'
    ],
    'learning_resources': [
        {
            'courses': [
                {'platform': 'Coursera', 'course': 'Python for Data Science', 'url': 'coursera.org/python-data-science'},
                {'platform': 'Udemy', 'course': 'Complete Python Bootcamp', 'url': 'udemy.com/python-bootcamp'},
                {'platform': 'YouTube', 'course': 'Python Tutorial for Beginners', 'url': 'youtube.com/python-beginners'}
            ],
            'documentation': 'https://docs.python.org/',
            'practice': 'https://leetcode.com/problemset/all/?topicSlugs=python'
        },
        {
            'courses': [
                {'platform': 'freeCodeCamp', 'course': 'JavaScript Algorithms', 'url': 'freecodecamp.org/javascript'},
                {'platform': 'Coursera', 'course': 'JavaScript Basics', 'url': 'coursera.org/javascript-basics'},
                {'platform': 'Udemy', 'course': 'Modern JavaScript', 'url': 'udemy.com/modern-javascript'}
            ],
            'documentation': 'https://developer.mozilla.org/en-US/docs/Web/JavaScript',
            'practice': 'https://codewars.com/'
        },
        {
            'courses': [
                {'platform': 'React', 'course': 'Official React Tutorial', 'url': 'react.dev/learn'},
                {'platform': 'Udemy', 'course': 'React Complete Guide', 'url': 'udemy.com/react-guide'},
                {'platform': 'YouTube', 'course': 'React Crash Course', 'url': 'youtube.com/react-crash'}
            ],
            'documentation': 'https://react.dev/',
            'practice': 'https://codesandbox.io/'
        },
        {
            'courses': [
                {'platform': 'Coursera', 'course': 'Machine Learning by Andrew Ng', 'url': 'coursera.org/learn/machine-learning'},
                {'platform': 'edX', 'course': 'MIT Introduction to ML', 'url': 'edx.org/mit-ml'},
                {'platform': 'Udacity', 'course': 'Machine Learning Engineer', 'url': 'udacity.com/ml-engineer'}
            ],
            'documentation': 'https://scikit-learn.org/',
            'practice': 'https://kaggle.com/competitions'
        },
        {
            'courses': [
                {'platform': 'Coursera', 'course': 'IBM Data Science', 'url': 'coursera.org/ibm-data-science'},
                {'platform': 'edX', 'course': 'Harvard Data Science', 'url': 'edx.org/harvard-data-science'},
                {'platform': 'DataCamp', 'course': 'Data Science Track', 'url': 'datacamp.com/tracks/data-science'}
            ],
            'documentation': 'https://pandas.pydata.org/',
            'practice': 'https://kaggle.com/learn'
        },
        {
            'courses': [
                {'platform': 'Coursera', 'course': 'SQL for Data Science', 'url': 'coursera.org/sql-data-science'},
                {'platform': 'W3Schools', 'course': 'SQL Tutorial', 'url': 'w3schools.com/sql'},
                {'platform': 'SQLBolt', 'course': 'Interactive SQL Tutorial', 'url': 'sqlbolt.com'}
            ],
            'documentation': 'https://www.postgresql.org/docs/',
            'practice': 'https://hackerrank.com/domains/sql'
        }
    ] + [None] * 24  # Placeholder for other skills
}

# Convert learning resources to a more manageable format
resources_data = []
for i, skill in enumerate(learning_resources['skill']):
    if i < 6:  # Only first 6 have detailed resources
        resource = learning_resources['learning_resources'][i]
        resources_data.append({
            'skill': skill,
            'courses': json.dumps(resource['courses']),
            'documentation': resource['documentation'],
            'practice': resource['practice']
        })
    else:
        # Generic resources for other skills
        resources_data.append({
            'skill': skill,
            'courses': json.dumps([
                {'platform': 'Coursera', 'course': f'{skill} Fundamentals', 'url': f'coursera.org/{skill.lower()}'},
                {'platform': 'Udemy', 'course': f'{skill} Complete Course', 'url': f'udemy.com/{skill.lower()}'},
                {'platform': 'YouTube', 'course': f'{skill} Tutorial', 'url': f'youtube.com/{skill.lower()}'}
            ]),
            'documentation': f'https://docs.{skill.lower().replace(" ", "")}.org/',
            'practice': f'https://practice{skill.lower().replace(" ", "")}.com/'
        })

resources_df = pd.DataFrame(resources_data)
resources_df.to_csv('learning_resources.csv', index=False)

print("Created job_skills_database.csv with job roles and required skills")
print("Created learning_resources.csv with learning resources for each skill")
print("\nSample job roles and skills:")
print(skills_df.head())
print("\nSample learning resources:")
print(resources_df.head())