Technological Divide between the Global North and the Global South
Project Overview
This project analyzes the technological and digital divide between the Global North and the Global South, with a specific focus on AI readiness, digital adoption, and economic exposure to AI-intensive sectors.
Using data visualization and unsupervised machine learning (K-Means clustering), the project highlights structural differences in:
AI preparedness
Digital infrastructure and adoption
Sectoral exposure to AI technologies
The analysis was developed as part of an Introduction to Data Science course.
Data Sources
The project uses two CSV datasets:
1. production_data.csv
Contains region-level indicators related to AI production and exposure, including:
AI Preparedness Index (AIPI)
AI value added as a percentage of GDP
Exposure to tradable, non-tradable, and AI-intensive sectors
Region classification (Global North vs Global South)
2. adoption_data.csv
Contains indicators of digital adoption and infrastructure, including:
Internet users (% of population)
Mobile internet adoption
Fixed broadband subscriptions
Digital payment usage
Firm-level internet and cloud adoption
Income group and region classification
⚠️ Both CSV files must be in the same directory as the Python scripts.
Technologies & Libraries
Python
Pandas – data manipulation
NumPy – numerical operations
Matplotlib – data visualization
Scikit-learn – K-Means clustering & evaluation
Analysis Components
Exploratory Data Analysis & Visualizations
The project generates a comprehensive set of visualizations, including:
Bar charts (AI preparedness, sector exposure, adoption metrics)
Line and multi-line charts (AI and adoption trends)
Scatter plots (AI readiness vs economic impact)
Area and stacked bar charts (sector composition)
Pie and donut charts (distribution comparisons)
Box plots (AIPI distribution)
Bubble charts (multi-dimensional AI comparison)
📁 Output files:
global_tech_divide_analysis.png
diverse_charts_analysis.png
Summary Statistics
Key summary metrics are printed directly in the console, including:
Average AI Preparedness Index (Global North vs Global South)
Average AI-intensive sector exposure
Digital access gaps (Internet, Mobile, Digital Payments)
These metrics quantify the magnitude of the digital divide.
K-Means Clustering Analysis
An unsupervised learning approach is used to cluster regions based on:
AI value added to GDP
AI preparedness (AIPI)
Sectoral exposure indicators
Key steps:
Feature standardization (StandardScaler)
Silhouette analysis to determine optimal k
Cluster interpretation and labeling
Outputs:
Optimal number of clusters
Cluster assignments and characteristics
Visualization of clustering results
kmeans_clustering_analysis.png
Clusters are interpreted as:
Tech Leaders
Fast Followers
Emerging / Pre-Digital Economies
(depending on optimal k)
How to Run the Project
Clone the repository:
git clone https://github.com/Selorme/Technological_Divide_between_the_Global_North_and_the_Global_South.git

Install dependencies:
pip install pandas numpy matplotlib scikit-learn

Ensure the following files are present:
production_data.csv
adoption_data.csv

Run the Python scripts:
python analysis.py

(Or run individual scripts depending on your setup.)
Key Insights
The Global North consistently outperforms the Global South in AI preparedness and digital adoption.
Digital payment systems and broadband access show large structural gaps across income groups.
Clustering reveals clear technological stratification rather than a smooth development gradient.
Academic Context
This project supports discussions on:
Digital inequality
AI-driven economic transformation
Development economics
Technology policy and global inequality
Authors
Ruth Acolatse and Lisa Thanh Thanh
Master’s Degree – EMJM AISS
Course: Introduction to Data Science
