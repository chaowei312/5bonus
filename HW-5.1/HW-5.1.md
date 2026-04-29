### Sub-Assignment: Job Data Collection and Tableau Dashboard

**Overview**: In this sub-assignment, the data scraping was originally completed in DSAN-5000 as part of the API assignment. You may use that data as a starting point if you have retained it. Otherwise, you will need to rerun the scraping exercise. The instructions from that previous assignment for collecting the data are provided below. It is recommended that you rerun the scraping code to obtain more <u>current</u> results.

#### Part 1: Data Collection (Serp-Api / Google Jobs)

1. **Obtain API Access**

   - Sign up at SerpApi and retrieve your API key
   - No payment information required (free tier: 100 searches/month)

2. **Set Up Environment**

   - Install the Python wrapper:

     ```bash
     pip install google-search-results
     ```

3. **Collect Job Data**

   - Use SerpApi to scrape Google Jobs listings
   - Each search returns ~10 job descriptions (≈1000 total/month possible)

4. **Execution Strategy**

   - Use ~10 searches for testing/debugging
   - Use remaining ~90 searches for final data collection
   - Ensure code is fully functional before final run

5. **Data Management**

   - Clean the data as needed, similar to what was done in DSAN-5000, feel free to do this will an LLM wrapper 
   - Save all scraped data locally (e.g., CSV/JSON)
   - Back up your dataset after the final run
   - Optional: reuse prior DSAN-5000 data, but rerunning is recommended for freshness

------

#### Part 2: Tableau Dashboard

1. **Build an Interactive Dashboard in Tableau**
   - Import your collected dataset
2. **Include the following Core Tableau Features**
   - Interactive filters (e.g., job title, location, company)
   - Sorting and drill-down capabilities
   - Multiple linked visualizations (e.g., bar chart, map, time trends)
   - Tooltips with additional details
   - Highlighting or dashboard actions
   - Parameter controls (optional but recommended)
3. **Design Requirements**
   - Clear layout and labeling
   - Logical grouping of visuals
   - Emphasis on usability and interactivity

------

#### Part 3: Deployment

1. **Publish Dashboard**: Upload to Tableau Public using your student account
2. **Submission**
   - Provide a public link to your dashboard
   - Ensure the dashboard is accessible and fully functional

------

#### Deliverables

- Provide the scraping and Cleaning source files (uploaded to Canvas)
- Interactive Tableau dashboard (provide published link)