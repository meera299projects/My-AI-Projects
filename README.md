# HR Assistant – AI Email Generator

A beginner-friendly Streamlit mini project. An employee enters an HR-related request, and a Groq-powered language model generates a professional email.

## 1. Project files

- `app.py` – Main Streamlit application.
- `requirements.txt` – Python packages needed by the project.
- `.env.example` – Example local environment-variable file.
- `.streamlit/secrets.toml.example` – Example Streamlit secrets file.
- `.gitignore` – Prevents private API keys and virtual environments from being uploaded.

## 2. Requirements

Install:
- Python 3.10 or later
- Visual Studio Code
- A Groq API key
- A GitHub account for deployment

## 3. Open the project in VS Code

1. Extract the ZIP file.
2. Open VS Code.
3. Select **File → Open Folder**.
4. Select the extracted `HR_Assistant_AI_Email_Generator` folder.
5. Open **Terminal → New Terminal**.

## 4. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt:

```cmd
venv\Scripts\activate.bat
```

## 5. Install the libraries

```bash
pip install -r requirements.txt
```

## 6. Configure the Groq API key locally

1. Get your API key from https://console.groq.com/keys.
2. In VS Code, make a copy of `.env.example`.
3. Rename that copy to `.env` (just `.env`, not `.env.txt`).
4. Open `.env` and replace the example value:

```env
GROQ_API_KEY=your_actual_groq_api_key
MODEL_NAME=openai/gpt-oss-20b
```

Do not add quotation marks around the key in `.env`.
Do not share your key or upload `.env` to GitHub.

## 7. Run the project

In the VS Code terminal:

```bash
streamlit run app.py
```

Streamlit will show a local URL, usually:

```text
http://localhost:8501
```

Open it in your browser, enter an HR request, choose a tone, and click **Generate HR Email**.

## 8. Upload the project to GitHub

1. Sign in at https://github.com.
2. Create a new repository, for example `hr-assistant-ai`.
3. Keep `.env` and `.streamlit/secrets.toml` private. The included `.gitignore` excludes them.
4. Upload the project files and folders to the repository.
5. Confirm that `app.py`, `requirements.txt`, and `README.md` are in the repository's root.
6. Do not upload your real API key.

You can upload using GitHub's website, or use Git commands from the project folder:

```bash
git init
git add .
git commit -m "Add HR Assistant Streamlit project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/hr-assistant-ai.git
git push -u origin main
```

Replace the example GitHub URL with your own repository URL.

## 9. Deploy on Streamlit Community Cloud

1. Open https://share.streamlit.io/.
2. Sign in using the GitHub account that contains your repository.
3. Click **Create app**.
4. Select your GitHub repository.
5. Select branch `main`.
6. Set the main file path to `app.py`.
7. Open **Advanced settings** before deploying.
8. Find the **Secrets** box.
9. Paste the following TOML format, replacing the example with your real Groq key:

```toml
GROQ_API_KEY = "your_actual_groq_api_key"
```

10. Click **Save**, then deploy the app.

The API key is entered in Streamlit Cloud's Secrets settings. It is not entered in the Python code, GitHub repository, or the app's text box.

## 10. If Streamlit Cloud is not accepting the API key

Check these points:

- Paste the key in the **Secrets** box under Advanced settings, not in the GitHub repository.
- Use exactly this format:

```toml
GROQ_API_KEY = "gsk_your_actual_key"
```

- Keep the key inside double quotation marks in TOML.
- Do not write `os.getenv(...)` or `api_key=` in the Secrets box.
- Do not add `export`, `set`, or a `.env` file header.
- Make sure the key is a valid Groq API key and has no extra spaces or line breaks.
- Save the Secrets settings and reboot/redeploy the app if needed.

If the app is already deployed:
1. Open your Streamlit Cloud workspace.
2. Open the app's three-dot menu and choose **Settings**.
3. Select the **Secrets** tab.
4. Paste or correct the TOML entry.
5. Save the settings.

## 11. Common errors

### Error: Groq API key not found
Check the spelling `GROQ_API_KEY`. Locally, check `.env`; on Streamlit Cloud, check the app's Secrets settings.

### Error: ModuleNotFoundError
Confirm `requirements.txt` is in the repository root and contains all three packages. Redeploy after updating it.

### Error: Invalid API key / authentication error
Generate or copy a valid key from the Groq Console and update the secret. Never paste the key into a public issue or chat.

### Error: Model not found
Check the model name configured in `MODEL_NAME` and confirm that the model is available to your Groq account.

## 12. How the project works

1. The employee enters an HR request.
2. Streamlit reads the request and selected email tone.
3. The application retrieves the Groq API key from Streamlit Secrets or the local `.env` file.
4. `ChatGroq` sends the prompt to the selected Groq model.
5. The model generates a professional email.
6. Streamlit displays the generated email so the user can review and copy it.

## Important security note

Never commit `.env` or `.streamlit/secrets.toml` to GitHub. The example files contain placeholders only. If a real key is accidentally published, revoke it in the Groq Console and create a new one.
