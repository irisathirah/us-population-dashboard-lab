# Rental Real Estate Calculator — MAXD 5213

A ready-to-run Streamlit lab app based on the provided three-page exercise PDF.

## Inputs (6 sliders)
House Price, Monthly Rent, Down Payment, Loan Term (years), Annual Interest (%), Monthly Taxes.

## Outputs (7)
House Price, Down Payment (with %), Principal, Monthly Rent-to-Value, Annual Gross Rental, Annual Profit, Monthly Mortgage.

## How to run in VS Code (Windows PowerShell)

1. Extract ZIP and open the **Rental_Real_Estate_Calculator_Streamlit** folder in VS Code via **File > Open Folder**.
2. Open **Terminal > New Terminal**. Check that the terminal folder contains `app.py` and `requirements.txt` by running `dir`.
3. Install once (this command accommodates the network issues you previously had):

   ```powershell
   python -m pip install --use-feature=truststore --default-timeout=300 --retries=10 -r requirements.txt
   ```

4. Launch:

   ```powershell
   python -m streamlit run app.py
   ```

5. Visit `http://localhost:8501` and try moving all sliders. Test "12-month cash flow" and "Loan schedule" tabs.

## Expected sample values (from Figure 1 in the PDF)

| Input | Value |
|---|---:|
| House Price | RM 500,000 |
| Monthly Rent | RM 3,000 |
| Down Payment | RM 100,000 |
| Loan Term | 30 years |
| Annual Interest | 5.00% |
| Monthly Taxes | RM 250 |

Expected: Principal RM 400,000, Mortgage ~RM 2,147.29, Rent-to-Value 0.60%, Annual Gross Rental RM 36,000, Annual Profit ~RM 7,232.57. Profit rounds to RM 7,233 as in Figure 1.

## Conda environment (if the lecturer checks the PDF requirement)

The PDF specifically mentions using a conda virtual environment. If Miniconda/Anaconda is already installed, use:

```powershell
conda env create -f environment.yml
conda activate maxd5213-rental
python -m streamlit run app.py
```

Conda is **not required by Streamlit Community Cloud** for deployment; Cloud uses `requirements.txt`. If conda is not installed, the standard Python + pip steps above are sufficient to test the app locally.

## GitHub + Streamlit Community Cloud

1. Create a new **public** repository (example name `rental-real-estate-calculator`) on https://github.com/new.
2. Upload the **contents** of this folder. At minimum, these three files must be in the repository root:
   - `app.py`
   - `calculations.py`
   - `requirements.txt`
   Optional files are `.streamlit/config.toml` for the pink theme and `README.md` for project notes.
3. Commit. Check `app.py`, `calculations.py` and `requirements.txt` are listed directly under the repository (not inside an extra folder).
4. Visit https://share.streamlit.io/, create a new app, and select the repository / branch `main` / **main file path `app.py`**.
5. Click **Deploy**. Once the public link opens and all sliders/tabs work, copy the actual `https://...streamlit.app/` URL.
6. **Submit only that live URL** to your lecturer. Do not submit localhost, the GitHub repo URL or ZIP.

## Correctness and limits

- Standard mortgage formula is `P*r / (1 - (1+r)^(-n))`, with `r=annual_percent / 100 / 12` and `n=years*12`.
- Zero-percent interest and full down payment are supported.
- Loan balance never goes negative.
- Annual profit exactly follows the simplified lab PDF; it does *not* include insurance, maintenance, vacancy, purchase fees or tax on rental income.
- No third-party API key or private data is needed.
