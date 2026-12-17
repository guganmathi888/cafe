# Morrow Café

A responsive cafe website built with Python, Flask, HTML, CSS, and Bootstrap 5.

## Run locally

1. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install Flask:

   ```powershell
   py -m pip install -r requirements.txt
   ```

3. Start the website:

   ```powershell
   py app.py
   ```

4. Open http://127.0.0.1:5000

The sample cafe name, Portland address, phone number, hours, and menu are defined near the top of `app.py`. Replace them with your cafe's details. Bootstrap and the cafe photography load from external CDNs, so those assets require an internet connection.
