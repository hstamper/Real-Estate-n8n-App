# 🏛️ Hilliard Realty Group — Property Intake System

A professional real estate intake system that collects buyer/seller property details through a Streamlit web application, processes submissions through an n8n automation workflow, and stores all data in a Google Sheet.

---

## Architecture Overview

```
┌─────────────────────┐        ┌─────────────────────┐        ┌─────────────────────┐
│   Streamlit App     │  POST  │   n8n Workflow       │  API   │   Google Sheets     │
│   (app.py)          │───────▶│   (Webhook Node)     │───────▶│   (Leads Sheet)     │
│                     │  JSON  │                      │        │                     │
│  • Buyer/Seller     │        │  • Receives payload  │        │  • One row per      │
│    intake form      │        │  • Routes to Sheets  │        │    submission       │
│  • Validation       │        │                      │        │  • 16 data columns  │
│  • Success/error UI │        │                      │        │                     │
└─────────────────────┘        └─────────────────────┘        └─────────────────────┘
```

---

## Project Structure

```
hilliard-realty-intake/
├── app.py                  # Streamlit application (main entry point)
├── requirements.txt        # Python dependencies
├── .streamlit/
│   └── config.toml         # Streamlit theme configuration
├── Real_Estate_Leads.xlsx  # Google Sheets template (upload to Google Drive)
└── real_estate_n8n_workflow.json  # n8n workflow (import into n8n)
```

---

## Prerequisites

- **Python 3.8+**
- **n8n instance** (cloud or self-hosted) — [n8n.io](https://n8n.io)
- **Google account** with access to Google Sheets
- **Google OAuth2 credentials** configured in n8n

---

## Setup Guide

### 1. Google Sheets Setup

1. Upload `Real_Estate_Leads.xlsx` to Google Drive
2. Open it with Google Sheets
3. Verify that **Row 1** contains these exact headers:

| A | B | C | D | E | F | G | H |
|---|---|---|---|---|---|---|---|
| Transaction Type | Full Name | Email Address | Phone Number | Property Address | Property Type | Number of Bedrooms | Number of Bathrooms |

| I | J | K | L | M | N | O | P |
|---|---|---|---|---|---|---|---|
| Square Footage | Year Built | Listing / Desired Price ($) | Property Description | Timeline | Pre-Approved for Mortgage? (Buyers only) | Additional Notes | Date Submitted |

4. Copy the Google Sheet URL from your browser

### 2. n8n Workflow Setup

1. Log into your n8n instance
2. Create a new workflow or import `real_estate_n8n_workflow.json`
3. If building manually, add two nodes:

#### Webhook Node
- **HTTP Method:** POST
- **Path:** `real-estate-form`
- **Response Mode:** When Last Node Finishes

#### Google Sheets Node
- **Credential:** Your Google Sheets OAuth2 credentials
- **Operation:** Append Row
- **Document:** By URL → paste your Google Sheet URL
- **Sheet:** Sheet1
- **Mapping Mode:** Map Each Column Manually

For each column, set the expression (enable expression mode with the `=` toggle):

| Column | Expression |
|--------|-----------|
| Transaction Type | `{{ $json.body['Transaction Type'] }}` |
| Full Name | `{{ $json.body['Full Name'] }}` |
| Email Address | `{{ $json.body['Email Address'] }}` |
| Phone Number | `{{ $json.body['Phone Number'] }}` |
| Property Address | `{{ $json.body['Property Address'] }}` |
| Property Type | `{{ $json.body['Property Type'] }}` |
| Number of Bedrooms | `{{ $json.body['Number of Bedrooms'] }}` |
| Number of Bathrooms | `{{ $json.body['Number of Bathrooms'] }}` |
| Square Footage | `{{ $json.body['Square Footage'] }}` |
| Year Built | `{{ $json.body['Year Built'] }}` |
| Listing / Desired Price ($) | `{{ $json.body['Listing / Desired Price ($)'] }}` |
| Property Description | `{{ $json.body['Property Description'] }}` |
| Timeline | `{{ $json.body['Timeline'] }}` |
| Pre-Approved for Mortgage? (Buyers only) | `{{ $json.body['Pre-Approved for Mortgage? (Buyers only)'] }}` |
| Additional Notes | `{{ $json.body['Additional Notes'] }}` |
| Date Submitted | `{{ $json.body['Date Submitted'] }}` |

4. Connect the Webhook node output to the Google Sheets node input (drag from the gray dot on the right of Webhook to the gray dot on the left of Google Sheets)
5. **Activate** the workflow (toggle in the top-right corner)
6. Copy the **Production URL** from the Webhook node

### 3. Streamlit App Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Open `app.py` and replace the webhook URL:
   ```python
   N8N_WEBHOOK_URL = "https://your-n8n-instance.com/webhook/real-estate-form"
   ```

3. Ensure the `.streamlit/config.toml` file is in place (handles theme and dropdown visibility)

4. Run the application:
   ```bash
   streamlit run app.py
   ```

5. The app will open at `http://localhost:8501`

---

## Form Fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| Transaction Type | Radio | ✅ | Buying or Selling |
| Full Name | Text | ✅ | Client's full name |
| Email Address | Text | ✅ | Contact email |
| Phone Number | Text | ✅ | Contact phone |
| Property Address | Text | ✅ | Full property address |
| Property Type | Dropdown | ✅ | Single Family, Condo/Townhouse, Multi-Family, Land/Lot, Commercial, Other |
| Bedrooms | Number | ✅ | Number of bedrooms |
| Bathrooms | Number | ✅ | Number of bathrooms |
| Square Footage | Number | ❌ | Approximate square footage |
| Year Built | Number | ❌ | Year of construction |
| Price | Text | ✅ | Listing or desired price |
| Property Description | Textarea | ✅ | Detailed property description |
| Timeline | Dropdown | ✅ | Immediately, 1 month, 1-3 months, 3-6 months, 6+ months, Just exploring |
| Pre-Approved | Dropdown | ❌ | Mortgage pre-approval status (buyers only) |
| Additional Notes | Textarea | ❌ | Any other relevant details |
| Date Submitted | Auto | — | Automatically added on submission |

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `Invalid URL` error | Replace `REPLACE_WITH_YOUR_N8N_WEBHOOK_URL` in `app.py` with your actual webhook URL |
| `404` error | Activate the n8n workflow and use the **Production URL** (not Test URL) |
| `500` error | Ensure you're using a **Webhook** node (not Form Trigger) in n8n |
| Empty columns in sheet | Verify expressions use `$json.body['...']` and column headers match exactly |
| Only Date Submitted appears | Column names in the Google Sheets node don't match the sheet headers — copy headers exactly |
| Dropdown values not visible | Ensure `.streamlit/config.toml` is in the project directory with `textColor="#1a1a1a"` |
| Extra columns (params, query, body) | Switch from "Map Automatically" to "Map Each Column Manually" |
| `Column to Match On` error | Change the operation from "Append or Update" to **"Append Row"** |

---

## Customization

### Branding
Edit these sections in `app.py` to customize:
- **Company name:** Search for "Hilliard Realty Group" and replace with your brand
- **Colors:** Modify CSS variables in the `:root` section (gold accents: `--gold`, dark tones: `--obsidian`, `--charcoal`)
- **Fonts:** Change the Google Fonts import and font-family references
- **Footer:** Update location, year, and tagline at the bottom of the file

### Theme
Edit `.streamlit/config.toml` to change the overall Streamlit theme colors:
```toml
[theme]
primaryColor="#b8953e"           # Accent color (buttons, highlights)
backgroundColor="#f5f5f7"        # Main background
secondaryBackgroundColor="#e8e8ec" # Secondary background
textColor="#1a1a1a"              # Text color
```

---

## Tech Stack

- **Frontend:** Streamlit (Python)
- **Automation:** n8n (Webhook + Google Sheets nodes)
- **Storage:** Google Sheets
- **Styling:** Custom CSS with Playfair Display, Cormorant Garamond, and Montserrat fonts

---

## License

This project is provided as-is for internal use. Customize and deploy as needed for your real estate business.
