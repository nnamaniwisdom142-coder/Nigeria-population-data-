{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 90,
   "id": "b6ede7e6",
   "metadata": {},
   "outputs": [],
   "source": [
    "import pandas as pd \n",
    "import numpy as np \n",
    "import plotly.express as px\n",
    "import joblib as jb\n",
    "import streamlit as st"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 91,
   "id": "5cdc1464",
   "metadata": {},
   "outputs": [],
   "source": [
    "df = pd.read_csv(r\"C:\\Users\\Dell\\Downloads\\archive\\nigeria_population.csv\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 92,
   "id": "e07fbadd",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "2026-04-29 15:49:26.589 No runtime found, using MemoryCacheStorageManager\n"
     ]
    },
    {
     "data": {
      "text/plain": [
       "DeltaGenerator()"
      ]
     },
     "execution_count": 92,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "import streamlit as st\n",
    "import pandas as pd\n",
    "\n",
    "@st.cache_data\n",
    "def load_data():\n",
    "    df = pd.read_csv(r\"C:\\Users\\Dell\\Downloads\\archive\\nigeria_population.csv\")\n",
    "    df.columns = df.columns.str.strip().str.replace(\" \", \"_\")\n",
    "    return df\n",
    "\n",
    "df = load_data()\n",
    "\n",
    "st.sidebar.header(\"Filters\")\n",
    "\n",
    "states = st.sidebar.multiselect(\n",
    "    \"Select State\",\n",
    "    df[\"State\"].unique(),\n",
    "    default=df[\"State\"].unique()\n",
    ")\n",
    "\n",
    "years = st.sidebar.slider(\n",
    "    \"Select Year Range\",\n",
    "    int(df[\"Year\"].min()),\n",
    "    int(df[\"Year\"].max()),\n",
    "    (int(df[\"Year\"].min()), int(df[\"Year\"].max()))\n",
    ")\n",
    "\n",
    "filtered_df = df[\n",
    "    (df[\"State\"].isin(states)) &\n",
    "    (df[\"Year\"].between(years[0], years[1]))\n",
    "]\n",
    "\n",
    "st.dataframe(filtered_df)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 93,
   "id": "b255d494",
   "metadata": {},
   "outputs": [],
   "source": [
    "df = load_data()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 94,
   "id": "e19a4abb",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "2026-04-29 15:49:26.686 No runtime found, using MemoryCacheStorageManager\n"
     ]
    }
   ],
   "source": [
    "import streamlit as st\n",
    "import pandas as pd\n",
    "\n",
    "@st.cache_data\n",
    "def load_data():\n",
    "    df = pd.read_csv(r\"C:\\Users\\Dell\\Downloads\\archive\\nigeria_population.csv\")\n",
    "    df.columns = df.columns.str.strip().str.replace(\" \", \"_\")\n",
    "    return df\n",
    "\n",
    "# MUST have parentheses\n",
    "df = load_data()\n",
    "\n",
    "st.sidebar.header(\"Filters\")\n",
    "\n",
    "states = st.sidebar.multiselect(\n",
    "    \"Select State\",\n",
    "    df[\"State\"].unique(),\n",
    "    default=df[\"State\"].unique()\n",
    ")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 95,
   "id": "4217e1ae",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "<class 'pandas.core.frame.DataFrame'>\n"
     ]
    }
   ],
   "source": [
    "print(type(df))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 96,
   "id": "ea22bf4e",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "DeltaGenerator()"
      ]
     },
     "execution_count": 96,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "import streamlit as st\n",
    "import pandas as pd\n",
    "\n",
    "# Load data\n",
    "st.cache_data\n",
    "def load_data():\n",
    "    df = pd.read_csv(r\"C:\\Users\\Dell\\Downloads\\archive\\nigeria_population.csv\")\n",
    "    df.columns = df.columns.str.strip().str.replace(\" \", \"_\")\n",
    "    return df\n",
    "\n",
    "df = load_data()\n",
    "\n",
    "# Sidebar\n",
    "st.sidebar.header(\"Filters\")\n",
    "\n",
    "states = st.sidebar.multiselect(\n",
    "    \"Select State\",\n",
    "    df[\"State\"].unique(),\n",
    "    default=df[\"State\"].unique()\n",
    ")\n",
    "\n",
    "years = st.sidebar.slider(\n",
    "    \"Select Year Range\",\n",
    "    int(df[\"Year\"].min()),\n",
    "    int(df[\"Year\"].max()),\n",
    "    (int(df[\"Year\"].min()), int(df[\"Year\"].max()))\n",
    ")\n",
    "\n",
    "# Filter data\n",
    "filtered_df = df[\n",
    "    (df[\"State\"].isin(states)) &\n",
    "    (df[\"Year\"].between(years[0], years[1]))\n",
    "]\n",
    "\n",
    "# Main dashboard\n",
    "st.title(\" Nigeria Population Dashboard\")\n",
    "\n",
    "st.write(\"Filtered Data\")\n",
    "st.dataframe(filtered_df)\n",
    "\n",
    "st.bar_chart(filtered_df.groupby(\"State\")[\"Population\"].sum())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 97,
   "id": "d3c97b86",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "2026-04-29 15:49:27.017 No runtime found, using MemoryCacheStorageManager\n"
     ]
    },
    {
     "data": {
      "text/plain": [
       "DeltaGenerator()"
      ]
     },
     "execution_count": 97,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "import streamlit as st\n",
    "import pandas as pd\n",
    "import plotly.express as px\n",
    "\n",
    "st.set_page_config(page_title=\"Nigeria Population Dashboard\", layout=\"wide\")\n",
    "\n",
    "st.title(\"🇳🇬 Nigeria Population Dashboard\")\n",
    "\n",
    "# LOAD DATA (Flexible Upload)\n",
    "\n",
    "@st.cache_data\n",
    "def load_data(file):\n",
    " df = pd.read_csv(r\"C:\\Users\\Dell\\Downloads\\archive\\nigeria_population.csv\")\n",
    "\n",
    "\n",
    "# Clean column names\n",
    "df.columns = df.columns.str.strip().str.replace(\" \", \"_\")\n",
    "\n",
    "# Fix float precision issues\n",
    "df = df.round(2)\n",
    "\n",
    "# Remove duplicates\n",
    "df = df.drop_duplicates(subset=[\"Year\", \"State\", \"LGA\"])\n",
    "\n",
    "\n",
    "\n",
    "uploaded_file = st.sidebar.file_uploader(\"Upload Dataset (CSV)\", type=[\"csv\"])\n",
    "\n",
    "if uploaded_file:\n",
    " df = load_data(uploaded_file)\n",
    "else:\n",
    " st.warning(\"Please upload your dataset to continue\")\n",
    "st.stop()\n",
    "\n",
    "# FILTERS\n",
    "\n",
    "st.sidebar.header(\"🔎 Filters\")\n",
    "\n",
    "states = st.sidebar.multiselect(\n",
    "\"Select State\",\n",
    "df[\"State\"].unique(),\n",
    "default=df[\"State\"].unique()\n",
    ")\n",
    "\n",
    "years = st.sidebar.slider(\n",
    "\"Select Year Range\",\n",
    "int(df[\"Year\"].min()),\n",
    "int(df[\"Year\"].max()),\n",
    "(int(df[\"Year\"].min()), int(df[\"Year\"].max()))\n",
    ")\n",
    "\n",
    "filtered_df = df[\n",
    "(df[\"State\"].isin(states)) &\n",
    "(df[\"Year\"].between(years[0], years[1]))\n",
    "]\n",
    "\n",
    "# KPIs\n",
    "\n",
    "col1, col2, col3 = st.columns(3)\n",
    "\n",
    "col1.metric(\"Total Population\", f\"{filtered_df['Population'].sum():,}\")\n",
    "col2.metric(\"Average Population\", f\"{filtered_df['Population'].mean():,.0f}\")\n",
    "col3.metric(\"States Selected\", len(states))\n",
    "\n",
    "# POPULATION TREND\n",
    "\n",
    "st.subheader(\"📈 Population Trend Over Time\")\n",
    "\n",
    "fig1 = px.line(\n",
    "filtered_df,\n",
    "x=\"Year\",\n",
    "y=\"Population\",\n",
    "color=\"State\",\n",
    "markers=True\n",
    ")\n",
    "\n",
    "st.plotly_chart(fig1, use_container_width=True)\n",
    "\n",
    "# TOP STATES\n",
    "\n",
    "st.subheader(\"🏆 Top States by Population\")\n",
    "\n",
    "top_states = (\n",
    "filtered_df.groupby(\"State\")[\"Population\"]\n",
    ".sum()\n",
    ".sort_values(ascending=False)\n",
    ".head(10)\n",
    ".reset_index()\n",
    ")\n",
    "\n",
    "fig2 = px.bar(\n",
    "top_states,\n",
    "x=\"Population\",\n",
    "y=\"State\",\n",
    "orientation=\"h\",\n",
    "text=\"Population\"\n",
    ")\n",
    "\n",
    "st.plotly_chart(fig2, use_container_width=True)\n",
    "\n",
    "# MAP (IMPROVED)\n",
    "\n",
    "st.subheader(\"🗺️ Population Map\")\n",
    "\n",
    "state_coords = {\n",
    "\"Lagos\": [6.5244, 3.3792],\n",
    "\"Kano\": [12.0022, 8.5920],\n",
    "\"Rivers\": [4.8156, 7.0498],\n",
    "\"Kaduna\": [10.5105, 7.4165],\n",
    "\"Enugu\": [6.5244, 7.5086]\n",
    "}\n",
    "\n",
    "map_df = filtered_df.copy()\n",
    "map_df[\"lat\"] = map_df[\"State\"].map(lambda x: state_coords.get(x, [None, None])[0])\n",
    "map_df[\"lon\"] = map_df[\"State\"].map(lambda x: state_coords.get(x, [None, None])[1])\n",
    "\n",
    "map_df = map_df.dropna(subset=[\"lat\", \"lon\"])\n",
    "\n",
    "fig_map = px.scatter_mapbox(\n",
    "map_df,\n",
    "lat=\"lat\",\n",
    "lon=\"lon\",\n",
    "size=\"Population\",\n",
    "color=\"State\",\n",
    "zoom=5,\n",
    "height=500\n",
    ")\n",
    "\n",
    "fig_map.update_layout(mapbox_style=\"open-street-map\")\n",
    "st.plotly_chart(fig_map, use_container_width=True)\n",
    "\n",
    "# RAW DATA\n",
    "st.subheader(\"📊 Raw Data\")\n",
    "st.dataframe(filtered_df)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 98,
   "id": "6a18c745",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "2026-04-29 15:49:27.272 No runtime found, using MemoryCacheStorageManager\n"
     ]
    },
    {
     "data": {
      "text/plain": [
       "DeltaGenerator()"
      ]
     },
     "execution_count": 98,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "import streamlit as st\n",
    "import pandas as pd\n",
    "import plotly.express as px\n",
    "\n",
    "st.set_page_config(page_title=\"Nigeria Population Dashboard\", layout=\"wide\")\n",
    "\n",
    "st.title(\"🇳🇬 Nigeria Population Dashboard\")\n",
    "@st.cache_data\n",
    "def load_data():\n",
    "    df = pd.read_csv(r\"C:\\Users\\Dell\\Downloads\\archive\\nigeria_population.csv\")\n",
    "    df.columns = df.columns.str.strip().str.replace(\" \", \"_\")\n",
    "    return df\n",
    "\n",
    "df = load_data()\n",
    "st.sidebar.header(\"🔎 Filters\")\n",
    "\n",
    "states = st.sidebar.multiselect(\n",
    "    \"Select State\",\n",
    "    df[\"State\"].unique(),\n",
    "    default=df[\"State\"].unique()\n",
    ")\n",
    "\n",
    "years = st.sidebar.slider(\n",
    "    \"Select Year Range\",\n",
    "    int(df[\"Year\"].min()),\n",
    "    int(df[\"Year\"].max()),\n",
    "    (int(df[\"Year\"].min()), int(df[\"Year\"].max()))\n",
    ")\n",
    "\n",
    "filtered_df = df[\n",
    "    (df[\"State\"].isin(states)) &\n",
    "    (df[\"Year\"].between(years[0], years[1]))\n",
    "]\n",
    "\n",
    "col1, col2, col3 = st.columns(3)\n",
    "\n",
    "col1.metric(\"Total Population\", f\"{filtered_df['Population'].sum():,}\")\n",
    "col2.metric(\"Average Population\", f\"{filtered_df['Population'].mean():,.0f}\")\n",
    "col3.metric(\"States Selected\", len(states))\n",
    "\n",
    "\n",
    "# Population Trend\n",
    "st.subheader(\"📈 Population Trend Over Time\")\n",
    "fig1 = px.line(\n",
    "    filtered_df,\n",
    "    x=\"Year\",\n",
    "    y=\"Population\",\n",
    "    color=\"State\",\n",
    "    markers=True\n",
    ")\n",
    "st.plotly_chart(fig1, use_container_width=True)\n",
    "\n",
    "# Top States\n",
    "st.subheader(\"🏆 Top States by Population\")\n",
    "top_states = (\n",
    "    filtered_df.groupby(\"State\")[\"Population\"]\n",
    "    .sum()\n",
    "    .sort_values(ascending=False)\n",
    "    .head(10)\n",
    "    .reset_index()\n",
    ")\n",
    "\n",
    "fig2 = px.bar(\n",
    "    top_states,\n",
    "    x=\"Population\",\n",
    "    y=\"State\",\n",
    "    orientation=\"h\"\n",
    ")\n",
    "st.plotly_chart(fig2, use_container_width=True)\n",
    "\n",
    "st.subheader(\"🗺️ Population Map\")\n",
    "\n",
    "# Sample coordinates (Nigeria states approx centers)\n",
    "state_coords = {\n",
    "    \"Lagos\": [6.5244, 3.3792],\n",
    "    \"Kano\": [12.0022, 8.5920],\n",
    "    \"Abuja\": [9.0765, 7.3986],\n",
    "    \"Rivers\": [4.8156, 7.0498],\n",
    "    \"Kaduna\": [10.5105, 7.4165],\n",
    "    \"Oyo\": [7.3775, 3.9470]\n",
    "}\n",
    "\n",
    "map_df = filtered_df.copy()\n",
    "map_df[\"lat\"] = map_df[\"State\"].map(lambda x: state_coords.get(x, [None, None])[0])\n",
    "map_df[\"lon\"] = map_df[\"State\"].map(lambda x: state_coords.get(x, [None, None])[1])\n",
    "\n",
    "map_df = map_df.dropna(subset=[\"lat\", \"lon\"])\n",
    "\n",
    "st.map(map_df[[\"lat\", \"lon\"]])\n",
    "\n",
    "st.subheader(\"📊 Raw Data\")\n",
    "st.dataframe(filtered_df)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 99,
   "id": "d01f0d7f",
   "metadata": {},
   "outputs": [],
   "source": [
    "df = pd.read_csv(r\"C:\\Users\\Dell\\Downloads\\archive\\nigeria_population.csv\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 100,
   "id": "6925bcf1",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "c:\\Users\\Dell\\Documents\\python_class\n"
     ]
    }
   ],
   "source": [
    "import os\n",
    "print(os.getcwd())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 101,
   "id": "74076c08",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "['Year', 'State', 'LGA', 'Population', 'Area_sqkm', 'Population Density', 'Urban %', 'Rural %', 'Male Population', 'Female Population', 'Youth %', 'Elderly %', 'Growth Rate', 'Birth Rate', 'Death Rate', 'Migration Rate', 'Median Age', 'Urbanization Level', 'Literacy %', 'Education Index', 'Employment Rate', 'Unemployment %', 'Healthcare Access', 'Poverty Rate %', 'Housing Deficit']\n"
     ]
    }
   ],
   "source": [
    "print(df.columns.tolist())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 102,
   "id": "7a314c25",
   "metadata": {},
   "outputs": [],
   "source": [
    "df.columns = df.columns.str.strip().str.replace(\" \", \"_\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 103,
   "id": "febc4239",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "['Literacy_%']"
      ]
     },
     "execution_count": 103,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "[col for col in df.columns if \"urban\" in col.lower()]\n",
    "[col for col in df.columns if \"literacy\" in col.lower()]"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 104,
   "id": "c427b94b",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Available columns: ['Year', 'State', 'LGA', 'Population', 'Area_sqkm', 'Population_Density', 'Urban_%', 'Rural_%', 'Male_Population', 'Female_Population', 'Youth_%', 'Elderly_%', 'Growth_Rate', 'Birth_Rate', 'Death_Rate', 'Migration_Rate', 'Median_Age', 'Urbanization_Level', 'Literacy_%', 'Education_Index', 'Employment_Rate', 'Unemployment_%', 'Healthcare_Access', 'Poverty_Rate_%', 'Housing_Deficit']\n",
      " Model trained and saved!\n"
     ]
    }
   ],
   "source": [
    "import pandas as pd\n",
    "from sklearn.linear_model import LinearRegression\n",
    "import joblib\n",
    "\n",
    "df = pd.read_csv(r\"C:\\Users\\Dell\\Downloads\\archive\\nigeria_population.csv\")\n",
    "\n",
    "# Clean column names\n",
    "df.columns = df.columns.str.strip().str.replace(\" \", \"_\")\n",
    "\n",
    "print(\"Available columns:\", df.columns.tolist())\n",
    "\n",
    "# 👉 UPDATE THESE BASED ON YOUR DATA\n",
    "X = df[[\"Area_sqkm\"]]   # <-- adjust this\n",
    "y = df[\"Population\"]\n",
    "\n",
    "model = LinearRegression()\n",
    "model.fit(X, y)\n",
    "\n",
    "joblib.dump(model, \"Nigeria_Population_Model.pkl\")\n",
    "\n",
    "print(\" Model trained and saved!\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 105,
   "id": "6d742f61",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "0 → Year\n",
      "1 → State\n",
      "2 → LGA\n",
      "3 → Population\n",
      "4 → Area_sqkm\n",
      "5 → Population_Density\n",
      "6 → Urban_%\n",
      "7 → Rural_%\n",
      "8 → Male_Population\n",
      "9 → Female_Population\n",
      "10 → Youth_%\n",
      "11 → Elderly_%\n",
      "12 → Growth_Rate\n",
      "13 → Birth_Rate\n",
      "14 → Death_Rate\n",
      "15 → Migration_Rate\n",
      "16 → Median_Age\n",
      "17 → Urbanization_Level\n",
      "18 → Literacy_%\n",
      "19 → Education_Index\n",
      "20 → Employment_Rate\n",
      "21 → Unemployment_%\n",
      "22 → Healthcare_Access\n",
      "23 → Poverty_Rate_%\n",
      "24 → Housing_Deficit\n"
     ]
    }
   ],
   "source": [
    "# Show all columns clearly\n",
    "for i, col in enumerate(df.columns):\n",
    "    print(i, \"→\", col)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 106,
   "id": "adfc55af",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Index(['Year', 'Population', 'Area_sqkm', 'Population_Density', 'Urban_%',\n",
      "       'Rural_%', 'Male_Population', 'Female_Population', 'Youth_%',\n",
      "       'Elderly_%', 'Growth_Rate', 'Birth_Rate', 'Death_Rate',\n",
      "       'Migration_Rate', 'Median_Age', 'Urbanization_Level', 'Literacy_%',\n",
      "       'Education_Index', 'Employment_Rate', 'Unemployment_%',\n",
      "       'Healthcare_Access', 'Poverty_Rate_%', 'Housing_Deficit'],\n",
      "      dtype='object')\n"
     ]
    }
   ],
   "source": [
    "# Pick only numeric columns automatically\n",
    "numeric_df = df.select_dtypes(include=\"number\")\n",
    "\n",
    "print(numeric_df.columns)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 107,
   "id": "1188ae7d",
   "metadata": {},
   "outputs": [],
   "source": [
    "X = numeric_df.drop(columns=[\"Population\"], errors=\"ignore\")\n",
    "y = df[\"Population\"]"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 108,
   "id": "9054a983",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Columns: ['Year', 'State', 'LGA', 'Population', 'Area_sqkm', 'Population_Density', 'Urban_%', 'Rural_%', 'Male_Population', 'Female_Population', 'Youth_%', 'Elderly_%', 'Growth_Rate', 'Birth_Rate', 'Death_Rate', 'Migration_Rate', 'Median_Age', 'Urbanization_Level', 'Literacy_%', 'Education_Index', 'Employment_Rate', 'Unemployment_%', 'Healthcare_Access', 'Poverty_Rate_%', 'Housing_Deficit']\n",
      "✅ Model trained successfully!\n"
     ]
    }
   ],
   "source": [
    "import pandas as pd\n",
    "from sklearn.linear_model import LinearRegression\n",
    "import joblib\n",
    "\n",
    "df = pd.read_csv(r\"C:\\Users\\Dell\\Downloads\\archive\\nigeria_population.csv\")\n",
    "\n",
    "df.columns = df.columns.str.strip().str.replace(\" \", \"_\")\n",
    "\n",
    "print(\"Columns:\", df.columns.tolist())\n",
    "\n",
    "# Use only available numeric features\n",
    "X = df[[\"Year\"]]   # ← this WILL exist\n",
    "y = df[\"Population\"]\n",
    "\n",
    "model = LinearRegression()\n",
    "model.fit(X, y)\n",
    "\n",
    "joblib.dump(model, \"Nigeria_Population_Model.pkl\")\n",
    "\n",
    "print(\"✅ Model trained successfully!\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 109,
   "id": "170581a8",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "['Nigeria_Population_Model.pki']"
      ]
     },
     "execution_count": 109,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "## To create a File that contain the Model\n",
    "import joblib\n",
    "joblib.dump(model, \"Nigeria_Population_Model.pki\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "617ad33e",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "base",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.12.7"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
