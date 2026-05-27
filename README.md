# Blockchain-Enabled Flight Duty Time Limitations Monitoring and Compliance System

This project is a full-stack Flask application for monitoring crew duty records with blockchain-backed integrity checks, rule-based compliance validation, anomaly detection, predictive fatigue scoring, real-time dashboard updates, and role-based access control.

## Core Capabilities

- Google OAuth 2.0 login with Authlib, followed by OTP verification over Gmail SMTP
- Crew duty record creation and editing with version history snapshots
- SHA-256 hashing plus RSA digital signatures for integrity protection
- Ethereum/Ganache smart contract integration for on-chain hash anchoring
- Tamper detection by comparing database payload, digital signature, and blockchain proof
- FDTL compliance checks for duty hours, rest, weekly hours, and consecutive days
- Isolation Forest anomaly detection with explainable feature contributions
- Random Forest risk prediction returning live 0-100 risk scores
- Real-time prediction preview while filling the add-record form
- Auto-refreshing dashboard charts and live high-risk alert feed every 5 seconds
- Browser voice assistant using Web Speech API and `/api/voice-command`
- Cross-system consistency checks against a flight operations dataset
- Responsive dashboard with theme toggle, live alerts, analytics charts, explorer, and admin panel

## Project Layout

```text
backend/
  main.py
  auth/
  ml/
  models/
  routes/
  services/
  utils/
frontend/
  components/
  pages/
  services/
  static/
  templates/
contracts/
  FDTLIntegrity.sol
  FDTLIntegrity.abi.json
data/
  dataset.csv
  model.pkl
app.py
requirements.txt
README.md
```

## Environment Variables

Create `.env` from `.env.example` and fill in:

- `GOOGLE_CLIENT_ID`
- `GOOGLE_CLIENT_SECRET`
- `SECRET_KEY`
- `MAIL_USERNAME`
- `MAIL_PASSWORD`
- `DATABASE_URL`

Optional blockchain and runtime values:

- `ETH_RPC_URL`
- `ETH_CONTRACT_ADDRESS`
- `ETH_ACCOUNT`
- `ETH_PRIVATE_KEY`
- `CHAIN_ID`
- `CONTRACT_ABI_PATH`
- `DEMO_OTP_BYPASS`

## Local Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Generate the synthetic dataset and trained models:

```bash
python ml/train_model.py
```

4. Configure `.env`.
5. Run the app:

```bash
python app.py
```

6. Open `http://127.0.0.1:5000`.

## Google OAuth Notes

- In Google Cloud Console, add an OAuth redirect URI matching:
  `http://127.0.0.1:5000/auth/google/callback`
- If you are only demonstrating locally before OAuth is configured, set `DEMO_OTP_BYPASS=true` so OTP verification can accept `000000`.

## Ganache and Smart Contract Notes

1. Start Ganache on `http://127.0.0.1:7545`.
2. Compile and deploy `contracts/FDTLIntegrity.sol`.
3. Copy the deployed contract address into `ETH_CONTRACT_ADDRESS`.
4. Set `ETH_ACCOUNT` and optionally `ETH_PRIVATE_KEY`.

If Ganache is unavailable, the system still runs and marks blockchain proofs as queued so the rest of the demo remains usable.

## Roles

- `Admin`: full access, role management, verification, analytics
- `Auditor`: read-only access plus verification and explorer
- `Operator`: data entry and record editing

## Real-Time Features

- Add Record form calls `POST /api/predict` live as the user edits duty and rest values
- Dashboard and analytics pages refresh charts and alerts every 5 seconds
- Voice assistant sends spoken commands to `GET /api/voice-command?q=...`

## ML and API Endpoints

- `POST /api/predict`
  Returns anomaly status, risk score, inferred context, and explanation.
- `GET /api/voice-command?q=show high risk records`
  Returns a UI action and spoken response for the microphone assistant.
- `python ml/predict.py`
  Runs a local sample prediction against the saved models.

## Demo Flow

1. Login with Google
2. Verify OTP
3. Create or edit crew duty records
4. Inspect risk score, compliance score, anomaly reason, and blockchain status
5. Trigger verification to detect tampering
6. Explore historical versions and blockchain proofs
