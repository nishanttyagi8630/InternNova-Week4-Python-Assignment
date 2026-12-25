<div align="center">
  <h1>📊 InternNova – Week 4 Data Analytics Assignment</h1>
  <h3>Statistics, Data Visualization & Exploratory Data Analysis (EDA)</h3>
  <p>
    <img src="https://shields.io" alt="Program" />
    <img src="https://shields.io" alt="Python" />
    <img src="https://shields.io|%20NumPy%20|%20Matplotlib%20|%20Seaborn-green?style=for-the-badge" alt="Libraries" />
    <img src="https://shields.io" alt="Marks" />
  </p>
</div>

<hr />

<h2>📌 Assignment Objective</h2>
<p>
  This repository contains my complete practical work for <b>Week 4 of the InternNova Data Analytics Internship Program</b>. 
  The goal of this assignment is to apply foundational statistical methods, detect outliers, build meaningful data visualizations using <b>Matplotlib</b> and <b>Seaborn</b>, perform end-to-end <b>Exploratory Data Analysis (EDA)</b> on a retail sales dataset, and derive actionable business recommendations.
</p>

<hr />

<h2>📂 Repository Structure</h2>
<p>All 9 assignment tasks, datasets, generated charts, and terminal verification screenshots are organized cleanly into separate folders:</p>

<table>
  <thead>
    <tr>
      <th>Folder / File</th>
      <th>Description</th>
      <th>Marks</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>Sales Data/</code></td>
      <td>Contains raw (<code>sales_data.csv</code>) and cleaned (<code>cleaned_sales_data.csv</code>) retail datasets</td>
      <td>—</td>
    </tr>
    <tr>
      <td><code>Task 1 Statistical Analysis - Mean, Median & Mode/</code></td>
      <td>Python script calculating central tendency measures for product prices</td>
      <td>10</td>
    </tr>
    <tr>
      <td><code>Task 2 Variance & Standard Deviation/</code></td>
      <td>Python script measuring data spread and dispersion</td>
      <td>10</td>
    </tr>
    <tr>
      <td><code>Task 3 Correlation & Probability Basics/</code></td>
      <td>Correlation analysis between discounts & units sold + real-world probability example</td>
      <td>10</td>
    </tr>
    <tr>
      <td><code>Task 4 Outlier Detection/</code></td>
      <td>Outlier identification using the Interquartile Range (IQR) method</td>
      <td>10</td>
    </tr>
    <tr>
      <td><code>Task 5 Matplotlib Visualization/</code></td>
      <td>5 core visualizations (Line, Bar, Pie, Histogram, Scatter Plot)</td>
      <td>15</td>
    </tr>
    <tr>
      <td><code>Task 6 Seaborn Visualization/</code></td>
      <td>4 statistical plots (Count Plot, Box Plot, Heatmap, Pair Plot)</td>
      <td>15</td>
    </tr>
    <tr>
      <td><code>Task 7 Exploratory Data Analysis (EDA) - Data Inspection & Cleaning/</code></td>
      <td>Dataset inspection, missing value imputation, and duplicate removal</td>
      <td>15</td>
    </tr>
    <tr>
      <td><code>Task 8 EDA - Correlation & Insights/</code></td>
      <td>Post-cleaning correlation analysis, category/region breakdown & key findings</td>
      <td>10</td>
    </tr>
    <tr>
      <td><code>Task 9 Business Recommendations/</code></td>
      <td>Data-backed strategic business recommendations</td>
      <td>5</td>
    </tr>
    <tr>
      <td><code>charts/</code></td>
      <td>All 10 high-resolution charts saved from Tasks 5, 6, and 8</td>
      <td>—</td>
    </tr>
    <tr>
      <td><code>screenshots/</code></td>
      <td>Terminal output proofs (including before & after data cleaning evidence)</td>
      <td>—</td>
    </tr>
  </tbody>
</table>

<hr />

<h2>📝 Detailed Task-by-Task Breakdown & Findings</h2>

<h3>1️⃣ Task 1: Statistical Analysis – Mean, Median & Mode</h3>
<ul>
  <li><b>Dataset Used:</b> <code>Unit_Price</code> column from the retail sales dataset.</li>
  <li><b>Results Obtained:</b>
    <ul>
      <li><b>Mean Price:</b> <code>1152.0</code> — Represents the average price of products sold across all orders.</li>
      <li><b>Median Price:</b> <code>1000.0</code> — Indicates the exact middle price point when all values are sorted, showing that half the items cost ₹1000 or less.</li>
      <li><b>Mode Price:</b> <code>900</code> — Shows the most frequently occurring unit price in customer orders.</li>
    </ul>
  </li>
</ul>

<h3>2️⃣ Task 2: Variance & Standard Deviation</h3>
<ul>
  <li><b>Results Obtained:</b>
    <ul>
      <li><b>Variance:</b> <code>214096.0</code></li>
      <li><b>Standard Deviation:</b> <code>462.71</code></li>
    </ul>
  </li>
  <li><b>Interpretation:</b> A standard deviation of <code>462.71</code> indicates moderate dispersion around the mean price of <code>1152.0</code>. This confirms that our store sells a healthy mix of budget items (around ₹500–₹800) and higher-end electronics (around ₹1700–₹2200).</li>
</ul>

<h3>3️⃣ Task 3: Correlation & Probability Basics</h3>
<ul>
  <li><b>Correlation Analysis (<code>Units_Sold</code> vs <code>Discount</code>):</b>
    <ul>
      <li>The correlation coefficient is strongly positive, showing that higher discount percentages directly encourage customers to purchase larger quantities per order.</li>
    </ul>
  </li>
  <li><b>Probability Example:</b>
    <ul>
      <li><b>Scenario:</b> Finding the probability of randomly picking an <b>Electronics</b> order out of all 25 recorded orders.</li>
      <li><b>Calculation:</b> <code>8 Electronics Orders / 25 Total Orders = 0.32 (32.0%)</code>.</li>
      <li><b>Explanation:</b> Roughly one-third of all customer orders belong to the Electronics category.</li>
    </ul>
  </li>
</ul>

<h3>4️⃣ Task 4: Outlier Detection</h3>
<ul>
  <li><b>Method Applied:</b> Interquartile Range (<b>IQR</b>) method (<code>Q3 - Q1</code>), checking for values below <code>Q1 - 1.5 * IQR</code> or above <code>Q3 + 1.5 * IQR</code>.</li>
  <li><b>Findings:</b> <code>0</code> extreme outliers were detected in <code>Unit_Price</code>, confirming all product prices sit within normal business limits.</li>
  <li><b>Impact of Outliers on Analysis:</b> Extreme outliers can heavily pull the <b>Mean</b> upward or downward, distort standard deviation, and mislead regression or correlation trends if not handled properly.</li>
</ul>

<h3>5️⃣ Task 5: Matplotlib Visualizations</h3>
<table>
  <thead>
    <tr>
      <th>Chart Type</th>
      <th>Variables Plotted</th>
      <th>Key Visual Finding</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Line Chart</b></td>
      <td><code>Month</code> vs <code>Total_Sales</code></td>
      <td>Highlights monthly revenue fluctuations with clear peaks during March and June.</td>
    </tr>
    <tr>
      <td><b>Bar Chart</b></td>
      <td><code>Category</code> vs <code>Total_Sales</code></td>
      <td>Shows Clothing and Electronics generate significantly higher revenue than Home items.</td>
    </tr>
    <tr>
      <td><b>Pie Chart</b></td>
      <td><code>Region</code> Order Share</td>
      <td>Demonstrates a well-balanced order distribution across North, South, East, and West regions.</td>
    </tr>
    <tr>
      <td><b>Histogram</b></td>
      <td><code>Unit_Price</code> Distribution</td>
      <td>Reveals that most product prices cluster between 800 and 1200.</td>
    </tr>
    <tr>
      <td><b>Scatter Plot</b></td>
      <td><code>Discount (%)</code> vs <code>Units_Sold</code></td>
      <td>Displays a clear upward trend proving discounts drive bulk buying.</td>
    </tr>
  </tbody>
</table>

<h3>6️⃣ Task 6: Seaborn Visualizations</h3>
<ul>
  <li><b>Count Plot:</b> Shows total order frequency per category, with Clothing leading slightly in order count.</li>
  <li><b>Box Plot:</b> Compares price spread across categories—Electronics has the highest median price and widest range, while Home products remain budget-friendly.</li>
  <li><b>Heatmap:</b> Displays correlation values in a color grid, confirming strong positive links between <code>Units_Sold</code>, <code>Discount</code>, and <code>Total_Sales</code>.</li>
  <li><b>Pair Plot:</b> Combines scatter plots and distributions for all numerical columns in a single view to spot multi-variable patterns.</li>
</ul>

<h3>7️⃣ Task 7: EDA – Data Inspection & Cleaning</h3>
<ul>
  <li><b>Data Inspection:</b> Checked dataset dimensions (<code>25 rows, 7 columns</code>), column data types, and summary statistics using <code>.shape</code>, <code>.info()</code>, and <code>.describe()</code>.</li>
  <li><b>Data Cleaning Steps:</b>
    <ol>
      <li>Identified <code>2</code> missing (<code>NaN</code>) values in <code>Units_Sold</code> and imputed them using the column <b>median</b> to avoid skewing the data.</li>
      <li>Recalculated <code>Total_Sales</code> to ensure exact mathematical consistency across all rows.</li>
      <li>Detected and removed <code>2</code> duplicate records, resulting in a clean dataset of <code>23 unique rows</code> saved as <code>cleaned_sales_data.csv</code>.</li>
    </ol>
  </li>
  <li><b>Evidence:</b> Before and after cleaning terminal outputs are saved inside the <code>screenshots/</code> folder.</li>
</ul>

<h3>8️⃣ Task 8: EDA – Correlation & Meaningful Insights</h3>
<ol>
  <li><b>Promotional Discounts Drive Volume:</b> Strong positive correlation between <code>Discount</code> and <code>Units_Sold</code> proves that customers respond actively to discount offers.</li>
  <li><b>Volume vs. High-Ticket Revenue:</b> Clothing generates the highest unit volume, whereas Electronics drives high revenue per transaction due to higher unit prices.</li>
  <li><b>Steady Regional Performance:</b> Revenue is evenly spread across all four regions (North, South, East, West), reducing dependency on any single territory.</li>
</ol>

<h3>9️⃣ Task 9: Data-Driven Business Recommendations</h3>
<blockquote>
  <b>Recommendation 1 – Introduce Tiered Discounts on High-Margin Electronics:</b><br />
