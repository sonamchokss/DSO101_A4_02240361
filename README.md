# DSO101 Assignment IV - CI/CD Pipeline  

## GitHub Repository
https://github.com/sonamchokss/DSO101_A4_02240361

---

## Live App URL
https://cicd-flask-app.onrender.com/

> Click following links to test the live endpoints:
> - `/` → https://cicd-flask-app.onrender.com/
> - `/health` → https://cicd-flask-app.onrender.com/health
> - `/add/3/5` → https://cicd-flask-app.onrender.com/add/3/5
> - `/greet/Sonam` → https://cicd-flask-app.onrender.com/greet/Sonam

---

## Project Structure

```
DSO101_A4_02240361/
├── app.py                        # Flask backend application
├── test_app.py                   # Unit tests (pytest)
├── requirements.txt              # Python dependencies
├── render.yaml                   # Render deployment config
├── README.md                     # This file
├── screenshots/
│   ├── test_output.png           # pytest results screenshot
│   └── live_app.png              # Live app screenshot
└── .github/
    └── workflows/
        └── ci.yml                # GitHub Actions CI/CD pipeline
```

---

## Workflow File (.github/workflows/ci.yml)

```yaml
name: CI/CD Pipeline

on:
  push:
    branches: [ "main" ]
  pull_request:
    branches: [ "main" ]

jobs:
  build-test-deploy:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout repository
        uses: actions/checkout@v3

      - name: Set up Python 3.9
        uses: actions/setup-python@v4
        with:
          python-version: "3.9"

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt

      - name: Run tests with pytest
        run: pytest test_app.py -v

      - name: Deploy to Render
        if: github.ref == 'refs/heads/main' && github.event_name == 'push'
        run: |
          curl -X POST "${{ secrets.RENDER_DEPLOY_HOOK_URL }}"
          echo "Deployment triggered on Render!"
```

---

## Test Output

All 11 tests pass successfully:

![alt text](screenshorts/test_output.png)

---

## Live App Screenshot

![alt text](screenshorts/1_live_app.png)
![alt text](screenshorts/2_live_app.png)
![alt text](screenshorts/3_live_app.png)
![alt text](screenshorts/4_live_app.png)

---

## Tools Used

| Tool | Purpose |
|---|---|
| Flask | Python web framework (backend app) |
| pytest | Unit testing (11 tests) |
| GitHub Actions | CI/CD automation pipeline |
| Render | Cloud deployment platform |
| gunicorn | Production WSGI server |

---

## CI/CD Pipeline - How It Works

Every time code is pushed to `main`, GitHub Actions automatically:

1. **Checkout** — pulls the latest code
2. **Set up Python 3.9** — configures the environment
3. **Install dependencies** — runs `pip install -r requirements.txt`
4. **Run tests** — executes `pytest test_app.py -v` (11 tests)
5. **Deploy** — triggers Render auto-deployment via secret deploy hook

