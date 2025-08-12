import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import calendar

# Load dataset
df= pd.read_excel("Data/Weather_Daily.xlsx")

# Quick Review
print("-------------------------------------This is head------------------------------------- \n",df.head())
print("-------------------------------------This is te INFO-------------------------------------")
df.info()
print("-------------------------------------This is Shape-------------------------------------\n",df.shape)

# Clean the data
print("-------------------------------------Checking Missing Value-------------------------------------\n")
print(df.isnull().sum())

print("-------------------------------------Handle Missing Value-------------------------------------\n")
# Radiation is very important for us in data so we want to keep the data 
df['Radiation'] = df["Radiation"].fillna(df["Radiation"].mean())
print(df)

print("-------------------------------------Check for duplicate-------------------------------------")
print(df.duplicated().sum())

print("-------------------------------------Check data type-------------------------------------")
print(df.dtypes)

print("-------------------------------------Describe Data Frame-------------------------------------")
print(df.describe())

print("-------------------------------------Clean Strange/text data-------------------------------------")
df['Station']=df["Station"].str.strip()
print("**************************************************************************************************")
print("After the cleaning, Data is:")
print(df)
print("**************************************************************************************************")

df['Date'] = pd.to_datetime(df['Date'])
df['Year'] = df['Date'].dt.year
df['Month'] = df["Date"].dt.month

# Univariate Trends
num_cols=["Wind", "Rain", "Radiation"]
for col in num_cols:
    plt.figure(figsize=(14,4))

    # Histogram + KDE
    plt.subplot(1,2,1)
    sns.histplot(df[col], kde=True, bins=30, color='skyblue')
    plt.title(f"Distribution of {col}")

    # BoxPlot (Outliers detection)
    plt.subplot(1,2,2)
    sns.boxplot(x=df[col], color='orange')
    plt.title(f"Boxplot of {col}")

    savePath=f"Outputs/Figures/{col}_distribution.jpg"
    plt.savefig(savePath, dpi=300, bbox_inches='tight')
    if os.path.exists(savePath):
        print(f"✅ File saved successfully at: {savePath}")
    else:
        print("❌ File was NOT saved. Check your path or permissions.")

    plt.show()

# Bivariate and MultiVariate Analysis
num_cols_temp=['MaxT', 'MinT']
num_cols_humd=['RH1', 'RH2']
# RH1 and RH2 are Relative Humidity where RH1 is lowest and RH2 is Highest.
for col in num_cols_temp:
    for cols in num_cols_humd:
        plt.subplot(1,1,1)
        plt.scatter(x=df[col],y=df[cols])
        plt.xlabel(f"{col}---->")
        plt.ylabel(f"{cols}----->")
        plt.title(f"Scatterplot of {col} vs {cols}")
        savePath=f"Outputs/Figures/{col}_vs_{cols}_Scatter.jpg"
        plt.savefig(savePath, dpi=300, bbox_inches='tight')
        if os.path.exists(savePath):
            print(f"✅ File saved successfully at: {savePath}")
        else:
            print("❌ File was NOT saved. Check your path or permissions.")
        plt.show()

monthly_avg_temp= df.groupby('Month')[['MaxT','MinT']].mean().mean(axis=1).round(2)
print(monthly_avg_temp)
Month_name=[calendar.month_name[m] for m in monthly_avg_temp.index]
# Drawing the Picture where 'fig' is Canvas(paper) and 'ax' is pen.
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(range(len(Month_name)), monthly_avg_temp, marker='o')
# Naming and Decorating the plot
ax.set_xticks(range(len(monthly_avg_temp)))
ax.set_xticklabels(Month_name, rotation=45)
# Label the plot
ax.set_xlabel("Month--------->")
ax.set_ylabel("Average Temperature------------>")
ax.set_title("Month vs Average Temperature")
plt.grid(True, linestyle='', alpha=0.6)
savePath=f"Outputs/Figures/Month_vs_Temperature_Line_Graph.jpg"
plt.savefig(savePath, dpi=300, bbox_inches='tight')
if os.path.exists(savePath):
    print(f"✅ File saved successfully at: {savePath}")
else:
    print("❌ File was NOT saved. Check your path or permissions.")
plt.show()

Yearly_avg_temp= df.groupby('Year')[['MaxT','MinT']].mean().mean(axis=1).round(2)
Year = Yearly_avg_temp.index
# Drawing the Picture where 'fig' is Canvas(paper) and 'ax' is pen.
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(range(len(Year)), Yearly_avg_temp, marker='o')
# Naming and Decorating the plot
ax.set_xticks(range(len(Yearly_avg_temp)))
ax.set_xticklabels(Year, rotation=45)
# Label the plot
ax.set_xlabel("Year--------->")
ax.set_ylabel("Average Temperature------------>")
ax.set_title("Year vs Average Temperature")
plt.grid(True, linestyle='', alpha=0.6)
savePath=f"Outputs/Figures/Year_vs_Temperature_Line_Graph.jpg"
plt.savefig(savePath, dpi=300, bbox_inches='tight')
if os.path.exists(savePath):
    print(f"✅ File saved successfully at: {savePath}")
else:
    print("❌ File was NOT saved. Check your path or permissions.")
plt.show()

# Correlation analysis between features
# First we go through the Month Vs Temperature
# Create small dataframe with just Month and Temperature
corr_df = pd.DataFrame({
    'Month': monthly_avg_temp.index.astype(float),
    'Temperature': monthly_avg_temp.values.astype(float)
})
print(corr_df)
# Compute correlation matrix
corr_matrix_MT = corr_df.corr()
print(corr_matrix_MT)
# Plot heatmap
plt.figure(figsize=(5,4))
sns.heatmap(corr_matrix_MT, annot=True, cmap='coolwarm', vmin=-1, vmax=1)
plt.title('Correlation: Month vs Temperature')
savePath=f"Outputs/Figures/Month_vs_Temperature_Corr_Heatmap.jpg"
plt.savefig(savePath, dpi=300, bbox_inches='tight')
if os.path.exists(savePath):
    print(f"✅ File saved successfully at: {savePath}")
else:
    print("❌ File was NOT saved. Check your path or permissions.")
plt.show()

corr_df = pd.DataFrame({
    'Year': Yearly_avg_temp.index.astype(float),
    'Temperature': Yearly_avg_temp.values.astype(float)
})
print(corr_df)
# Compute correlation matrix
corr_matrix_YT = corr_df.corr()
print(corr_matrix_YT)
# Plot heatmap
plt.figure(figsize=(5,4))
sns.heatmap(corr_matrix_YT, annot=True, cmap='coolwarm', vmin=-1, vmax=1)
plt.title('Correlation: Year vs Temperature')
savePath=f"Outputs/Figures/Year_vs_Temperature_Corr_Heatmap.jpg"
plt.savefig(savePath, dpi=300, bbox_inches='tight')
if os.path.exists(savePath):
    print(f"✅ File saved successfully at: {savePath}")
else:
    print("❌ File was NOT saved. Check your path or permissions.")
plt.show()


summary_path = "Outputs/Summary.txt"

summary_text = f"""
Weather Data EDA - Summary Report
----------------------------------

1. Data Source:
   - Dataset: Daily Weather Data (40 years)
   - Format: Excel (.xlsx)
   - Columns: {', '.join(df.columns)}

2. Data Loading:
   - Initial dataset shape: {df.shape}

3. Data Cleaning:
   - Missing Values:
       * 'Radiation' missing values filled with column mean.
       * Remaining missing values: 
         {df.isnull().sum().to_dict()}
   - Duplicates:
       * Found {df.duplicated().sum()} duplicate rows (removed if any).
   - Data Type Checks:
       * {df.dtypes.to_dict()}
   - Outlier/Strange Value Review:
       * Summary statistics:
         {df.describe().to_string()}

4. Univariate Analysis:
   - See figures in Outputs/figures/

5. Figures:
   - Histograms + KDE and Boxplots saved for:
     {', '.join(num_cols)}

6. Next Steps:

   - Explore bivariate/multivariate relationships saved for:
     {','.join(num_cols_temp+num_cols_humd)}

   - Analyze seasonal trends (yearly, monthly).

     ***** Month vs Temperature *****
      : The temperature of January to May is increasing where May is the Highest in a year where December is the lowest. 

     ***** Year vs Temperature *****
      : The lowest average temperature in year 2000 and the highest ever in the 2018. 

   - Correlation analysis between features.

      : To plotting the correlation with heatmap, we required:-
       --> Only numeric column required
       --> It lies between -1 to 1.
       --> A seaborn Library.
       --> Heatmap function
       --> A numreic correlation matrix means heatmap required only 2D matrix.
      : Now we plot the correlation heatmap
      ***** Month vs Temperature *****
      --> Our month vs temperature correlation matrix is:
        {corr_matrix_MT}
        --> Here the (-ve) sign means that the "one variable increases, the other tends to decrease". 

      ***** Year vs Temperature *****
      --> Our Year vs temperature correlation matrix is:
        {corr_matrix_YT}
        --> Here the (+ve) sign means that the "As one variable increases, the other tends to increase". 

----------------------------------
Project by: Rupak Kumar
Date: {pd.Timestamp.today().date()}
"""

# Save summary to file
with open(summary_path, "w", encoding="utf-8") as f:
    f.write(summary_text)

print(f"✅ Summary report saved to {summary_path}")
