import os

# Define the exact markdown content for the README
readme_content = r"""# The Architecture of National Well-Being: A Global Data Analysis (2011–2023)

An empirical investigation into whether national happiness is a random byproduct of culture, a commodity that can be bought with wealth, or an ecological outcome built on social trust, health, and clean governance.

This project explores the global relationship between wealth, governance, and quality of life using the **Global Development & Well-being Dataset (2011–2023)** across a representative sample of $30$ countries. It decodes the structural "Secret to Happiness" and evaluates the critical trade-offs of human development.

## 📌 Executive Summary

By analyzing high-dimensional global development metrics over a 12-year window, this project uncovers a two-stage **"Hierarchy of Happiness"**:

1. **The Economic Engine (The Survival Floor):** A nation must secure economic wealth ($GDP$) to escape misery. Wealth sets the non-negotiable prerequisite for national well-being.
2. **The Social Environment (The Governance Filter):** Once the economic floor is secured, a nation must refine its social infrastructure and combat corruption to unlock true satisfaction.

> **Core Verdict:** While money buys the *capability* to be happy, clean governance provides the *permission* to enjoy it. Ultimately, national development is the systematic process of trading **"Survival Problems"** (starvation, corruption, high inflation) for **"Lifestyle Problems"** (obesity, demographic collapse, isolation) in the pursuit of happiness.

## 📊 Dataset Structure & Features

The primary analysis relies on the clean, multi-year panel dataset: **`df_30_countries_2.csv`**. It contains a comprehensive array of economic, social, epidemiological, and demographic variables tracking $30$ countries over time:

### 1. Primary Variables & Metrics

| Category | Variable Name | Data Type | Description |
| :--- | :--- | :--- | :--- |
| **Identifiers** | `country` / `year` / `region` | Categorical / Temporal | Geographic and temporal markers for panel data analysis. |
| **Target** | `happiness_score` | Numeric | National happiness index scaled from $0$ (lowest) to $10$ (highest). |
| **Target** | `life_satisfaction` | Numeric | Alternative measure of self-reported long-term life satisfaction. |
| **Economic** | `gdp_per_capita_ppp` | Numeric | GDP per Capita adjusted for Purchasing Power Parity ($PPP$ USD). |
| **Economic** | `consumption_per_capita_usd` | Numeric | Household consumption per capita in USD. |
| **Economic** | `inflation_pct` / `inflation_3yr_avg` | Numeric | Year-over-year CPI change ($\text{Inflation}\\%$) and its 3-year rolling average. |
| **Governance** | `corruption_index` | Numeric | Transparency/Corruption perception index (higher score = lower corruption). |
| **Health** | `health_expenditure_per_capita` | Numeric | Government/private health spending per capita in USD. |
| **Health** | `overweight_pct` / `obesity_yearly_change` | Numeric | Population percentage classed as overweight and annual obesity growth rate. |
| **Demographics** | `fertility_rate` | Numeric | Average number of children born per woman. |
| **Social** | `education_expenditure_pct_gdp` | Numeric | Public expenditure on education as a percentage of total GDP. |
| **Social** | `internet_users_pct` | Numeric | Proportion of the population using the internet (%). |
| **Labor/Risk** | `unemployment_rate` / `suicide_rate` | Numeric | Total unemployment rate (%) and suicide rate per $100{,}000$ individuals. |
| **Spatial** | `urban_population_pct` | Numeric | Percentage of population living in urban centers. |

## 🔬 Hypotheses & Theoretical Framework

Our study structures and tests three core hypotheses originally formulated in **`Case Study.pdf`**:

### Hypothesis A: The "Happy Poor" Paradox (Disproven)

* **Prediction:** Traditional culture, strong community ties, and family values allow low-income, developing nations to achieve high levels of happiness, challenging the "GDP is destiny" narrative.
* **Mathematical Representation:** Let Happiness ($H$) be a function of Income ($I$) and Social-Community Capital ($S$):
  
  $$H = f(I, S) \quad \text{where} \quad \frac{\partial H}{\partial S} \gg \frac{\partial H}{\partial I}$$

* **Result:** **Disproven.** High-dimensional analysis revealed an **Iron Law of GDP**. There are virtually no "poor but happy" nations in the dataset. Wealth acts as a strict, non-negotiable floor for human well-being.

### Hypothesis B: The Governance Filter (Verified)

* **Prediction:** Once a basic middle-income threshold is met, economic metrics lose their predictive power. Corruption and institutional trust act as the primary filter separating "Satisfied" nations from "Frustrated" ones.
* **Mathematical Representation:**
  
  $$H \propto \log(GDP) + \mathbf{I}(GDP > \theta) \cdot (\gamma \cdot \text{Corruption Index})$$
  
  where $\theta$ is the development threshold and $\mathbf{I}$ is an indicator function.

* **Result:** **Verified.** In middle-to-high income brackets, incremental increases in GDP yield diminishing returns on happiness, while the **Corruption Perception Index** becomes the dominant vector of national well-being.

### Hypothesis C: The "Maslow Reversal" & Pathology of the Pyramid (Verified)

* **Prediction:** The drivers and threats to happiness flip based on development. Low-income nations struggle with Level 1 & 2 survival hazards (starvation, hyperinflation, basic infrastructure). High-income nations, having resolved basic survival, struggle with Level 4 & 5 actualization failures (demographic collapse, social isolation, and metabolic lifestyle diseases).
* **Result:** **Verified.** Advanced economies exhibit a severe "Obesity Deviation" and sharp declines in fertility, representing the physical and societal costs of over-saturating basic physiological needs.

## 🛠️ Methodology & Analytical Strategy

Rather than relying on simple linear regressions that flatten nuanced global truths, this project leverages a multi-dimensional, non-linear analytical strategy:

```
                  ┌───────────────────────────────┐
                  │  df_30_countries_2.csv Input  │
                  └───────────────┬───────────────┘
                                  ▼
                  ┌───────────────────────────────┐
                  │    Exploratory Segmentation   │
                  │   (Low, Mid, & High Income)   │
                  └───────────────┬───────────────┘
                                  ▼
                  ┌───────────────────────────────┐
                  │ High-Dimensional Parallel     │
                  │ Coordinates & Vector Maps     │
                  └───────────────┬───────────────┘
                                  ▼
                  ┌───────────────────────────────┐
                  │    Temporal Stress-Testing    │
                  │  (2018 Baseline vs 2022 Post) │
                  └───────────────────────────────┘
```

1. **Exploratory Segmentation:** Nations are binned into economic cohorts (Low, Lower-Middle, Upper-Middle, High Income) to prevent wealthy anomalies from masking the unique realities of developing nations.
2. **High-Dimensional Visual Pattern Recognition:** Utilizing parallel coordinates to map the flow between economic inputs ($GDP$, consumption, inflation) and human outputs ($happiness$, $suicide\_rate$, $obesity$).
3. **Temporal Stress-Testing:** Comparing a stable baseline year (**2018**) against a post-pandemic crisis year (**2022**) to test the systemic resilience of national happiness when exposed to global economic shocks.

## 📖 Deep-Dive Findings: From the Analyst's Report

Our comprehensive empirical investigation, detailed in **`For Report.pdf`**, has produced several critical findings that traditional economic dashboards overlook.

### Chapter 1: The Dual Engine (Economic vs. Social Drivers)

To isolate the true drivers of happiness, we divided national development metrics into two distinct forces: the **Economic Engine** (GDP, Consumption, Inflation) and the **Social Engine** (Corruption, Connectivity, Health Investment).

#### 1. The Economic Engine: The "Survival" Floor

The data reveals a brutal, linear truth at lower income stages: **Wealth is the non-negotiable foundation.**

* **The Iron Law of GDP:** Across all evaluated years (including both the 2018 baseline and the 2022 post-crisis period), the correlation between GDP per capita, consumption, and happiness was near-perfect at the lower end of the income distribution.
* **The Logarithmic Curve:** Below the threshold of $GDP_{\text{PPP}} < 15{,}000\text{ USD}$, happiness is strictly bounded by the harsh, exhausting realities of resource scarcity. Our visual analytics show that the lines connecting GDP and happiness are straight, parallel, and uncompromising. **The "Happy Poor" phenomenon is a myth.**
* **Long-Term Performance:** Tracking happiness over time reveals highly consistent trajectories, showing that wealth preserves baseline human contentment even during systemic regional shifts.

##### 📈 Happiness Trends Over Time (2011–2023)

The systemic long-term resilience of national happiness highlights that macroeconomic gains act as a continuous shock absorber for societies.

* **Figure 1:** Longitudinal trajectories of national happiness scores across different economic profiles from 2011 to 2023. Visualized using the verbatim file: `pursuit_of_happiness_over_the_years.png`.*

##### 🔄 Temporal Stress-Testing of the Economic Engine (2018 vs. 2022)

To stress-test the stability of the economic floor, we isolated the **Economic Engine** parameters (GDP, Consumption, Inflation, and Happiness) and contrasted the stable economic environment of **2018** with the hyper-inflationary post-pandemic crisis of **2022**:

| 2018 Economic Baseline | 2022 Economic Post-Crisis |
| :---: | :---: |
| ![Economic Factors 2018](visualizations/Economic_Factors_2018.png) | ![Economics Factors 2022](visualizations/Economics_Factors_2022.png) |
| **Figure 2a:** Visualized using verbatim file `Economic_Factors_2018.png`. Displays a highly streamlined, parallel mapping between economic inputs and happiness. | **Figure 2b:** Visualized using verbatim file `Economics_Factors_2022.png`. Spiked inflation rates twist parallel lines, yet baseline wealth shields well-being from price shocks. |

---

#### 2. The Social Environment: The "Governance" Filter

Once a nation crosses the basic middle-income threshold ($GDP_{\text{PPP}} \ge 15{,}000\text{ USD}$), wealth loses its linear predictive power.

* **The Happiness Cap:** Middle-income and upper-income countries with poor governance (marked by low Corruption Perception Index scores) suffer from a visible "happiness ceiling". They represent the **"Frustrated Rich"**—nations possessing substantial economic activity but failing to translate that prosperity into human contentment.
* **The Clean Governance Accelerator:** For high-income nations, the **Corruption Perception Index** acts as the definitive filter. Clean governance and institutional integrity provide the psychological safety, social trust, and systemic stability required to enjoy material wealth.

##### 🔍 Longitudinal Evolution of the Governance Filter (2014, 2019, 2023)

To examine whether this relationship is a modern anomaly or an institutional constant, we mapped corruption, wealth, and well-being at three distinct critical intervals over a decade:

| 2014 Baseline | 2019 Mid-Decade | 2023 Post-Pandemic |
| :---: | :---: | :---: |
| ![Corruption Analysis 2014](visualizations/Curruption_is_for_the_Poor%20%282014%29.png) | ![Corruption Analysis 2019](visualizations/Curruption_is_for_the_Poor%20%282019%29.png) | ![Corruption Analysis 2023](visualizations/Curruption_is_for_the_Poor%20%282023%29.png) |
| **Figure 3a:** Visualized using verbatim file `Curruption_is_for_the_Poor (2014).png`. Poor governance acts as a hard happiness ceiling for low-income tiers. | **Figure 3b:** Visualized using verbatim file `Curruption_is_for_the_Poor (2019).png`. The gap between clean, high-GDP nations and corrupt, middle-income nations widens. | **Figure 3c:** Visualized using verbatim file `Curruption_is_for_the_Poor (2023).png`. Following global disruptions, clean-institution high-GDP nations show the highest stability. |

> **Key takeaway from Figures 3a–3c:** The data confirms that corruption is a developmental bottleneck. Across all three temporal milestones, nations can only transcend middle-income unhappiness once they improve governance ($H \approx 5.5$ vs. $H \ge 7.5$).

### Chapter 2: The Pathology of the Pyramid (The "Modernity Tax")

When a society successfully satisfies basic physiological needs and climbs the developmental pyramid, its environmental hazards undergo a profound transition. Our data adds a structural footnote to classic needs-hierarchy theory.

#### 1. The "Obesity" Deviation: The Trap of Excess

Classic theory assumes that satisfying a primary physiological need (such as hunger) frees the individual to focus cleanly on higher growth and self-actualization. The global empirical data challenges this assumption:

* **The Obesity Trap:** In wealthy, highly developed nations, the primary need for caloric security has not merely been met—it has been industrialised, hyper-processed, and over-saturated.
* **The Modernity Tax:** Advanced nations (visualized as high-happiness blue lines in our coordinate maps) crash heavily to the bottom of the healthy-weight metrics. They exhibit astronomical obesity rates, demonstrating that over-satisfying physiological inputs triggers metabolic crises. The developed world is no longer struggling *for* food; it is struggling *against* it.

##### 🔺 Mapping the Maslow Reversal

By contrasting classic psychological hierarchies with empirical national-level datasets, we can map where physical and demographic health begins to decay in exchange for emotional self-actualization:

![Maslow's Hierarchy of Needs Mapping](visualizations/Maslow’s%20Hierarchy%20of%20Needs.png)
* **Figure 4:** Parallel coordinate framework mapping standard biological and social milestones against the developmental tiers. Visualized using the verbatim file: `Maslow’s Hierarchy of Needs.png`.*

#### 2. Demographic Collapse: The Reproduction Trade-off

There is a severe, systemic trade-off between economic advancement and biological propagation:

* **The Fertility Deficit:** As public investment in education and GDP per capita rise, the fertility rate ($FR$) plummets globally below the demographic replacement rate of $2.1$:
  
  $$FR_{\text{developed}} < 2.1$$

* **Career vs. Conception:** High-income nations successfully exchange survival hazards for systemic self-actualization. However, this progress demands a heavy demographic toll: young, highly educated citizens delay or reject child-bearing in pursuit of personal and economic self-actualization.

### Chapter 3: Grand Summary (The Spectrum of Well-Being)

Our findings classify global development not as a simple gradient of progress, but as two distinct developmental profiles struggling against entirely different classes of problems:

##### 🔗 The Evolutionary Shift of the Social Footprint (2018 Baseline vs. 2022 Post-Crisis)

To visualize how the non-linear "Maslow Reversal" evolved under systemic crisis, we mapped the multi-dimensional relationships of all $30$ nations across their social metrics (Corruption, Education, Internet, Obesity, Suicide Rates, and Happiness):

| 2018 Social Baseline | 2022 Social Post-Crisis |
| :---: | :---: |
| ![Social Factors 2018](visualizations/Social_Factors_2018.png) | ![Social Factors 2022](visualizations/Social_Factors_2022.png) |
| **Figure 5a:** Visualized using verbatim file `Social_Factors_2018.png`. Clean, highly connected nations enjoy high happiness, but are already showing severe downward slides towards low fertility and high obesity metrics. | **Figure 5b:** Visualized using verbatim file `Social_Factors_2022.png`. While structural shocks have shaken secondary indicators, the divergence between the orange survival trajectories and self-actualized blue paths remains stark. |

```
  High Development (Level 4 & 5) ──► "Lifestyle Problems" (Obesity, Low Fertility, Isolation)
             ▲
             │  [Transition Zone: Governance & Trust Filter]
             │
  Low Development (Level 1 & 2)  ──► "Survival Problems" (Starvation, Inflation, Corruption)
```

1. **The Struggle (Low-Income Tiers - Orange Profiles in Figure 5):** These nations are locked in a struggle to survive basic physical hazards. Their national happiness score is strictly capped by the exhaustion of staying alive, escaping hyperinflation, and navigating unstable, highly corrupt institutions.
2. **The Transcendence (High-Income Tiers - Blue Profiles in Figure 5):** These nations view life from the peak of self-actualization. They have solved the existential problems of scarcity and built clean, transparent governments. However, they carry the literal "weight" (obesity) of over-satisfied physical needs and face the structural threats of demography and isolation.

> **Final Conclusion:** Development is not the elimination of struggle. Rather, it is the systematic process of trading **"Survival Problems"** (Starvation, Corruption, Volatility) for **"Lifestyle Problems"** (Obesity, Demographic Collapse, Social Isolation) in the eternal human pursuit of Happiness.

## 📁 Repository Structure

All visualization assets are kept in a dedicated directory to ensure a clean codebase layout:

```
├── README.md                      # This project documentation
├── df_30_countries.csv          # Clean panel dataset (referred verbatim)
├── Case Study.pdf                 # Problem definition and strategy (referred verbatim)
├── For Report.pdf               # Analyst report containing findings (referred verbatim)
└── visualizations/                # Directory containing all visual assets (referred verbatim)
    ├── pursuit_of_happiness_over_the_years.png
    ├── Curruption_is_for_the_Poor (2014).png
    ├── Curruption_is_for_the_Poor (2019).png
    ├── Curruption_is_for_the_Poor (2023).png
    ├── Economic_Factors_2018.png
    ├── Economics_Factors_2022.png
    ├── Social_Factors_2018.png
    ├── Social_Factors_2022.png
    └── Maslow’s Hierarchy of Needs.png
```

## 🚀 Getting Started

To explore this dataset and reproduce our findings, follow these setup instructions:

### Prerequisites

Make sure you have Python $3.8+$ and the following visualization and analysis libraries installed:

```
pip install pandas numpy matplotlib seaborn plotly
```

### Basic Data Loading & Exploration

You can load the cleaned panel data using Python to begin modeling:

```python
import pandas as pd

# Load the dataset
df = pd.read_csv("df_30_countries.csv")

# Filter for the baseline (2018) vs post-crisis (2022) to stress-test hypotheses
baseline_2018 = df[df['year'] == 2018]
crisis_2022 = df[df['year'] == 2022]

print(f"Dataset contains {df['country'].nunique()} unique countries across {df['year'].nunique()} years.")
```

---
*Created and maintained by your project team. For inquiries or collaborations, please open an issue or pull request.*
"""

def generate_readme():
    try:
        # Create output file
        with open("README.md", "w", encoding="utf-8") as file:
            file.write(readme_content)
        print("Success: README.md file created in your workspace directory.")
    except Exception as e:
        print(f"Error generating file: {str(e)}")

if __name__ == "__main__":
    generate_readme()

