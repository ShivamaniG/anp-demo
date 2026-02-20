# Minimal A2A + ANP-Style Demo

This project shows two Python agents talking directly (peer-to-peer).

## Core idea

- Ask: **Can they talk?** -> **A2A**
- Ask: **How do they discover, trust, and standardize that talk?** -> **Protocol** (ANP in this case)

## What this demo includes

- `diet_agent.py`: server agent
  - Publishes ADP-like description at `/.well-known/ad.json`
  - Exposes JSON-RPC endpoint at `/rpc`
- `muscle_agent.py`: client agent
  - Discovers the server description
  - Calls `get_diet_plan` over JSON-RPC

## What is simplified

- DID auth is mocked (printed as a step, not cryptographically verified)
- Discovery is local (`localhost`) for demo purposes

## Run

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Start server (Terminal 1):

```bash
python diet_agent.py
```

3. Run client (Terminal 2):

```bash
python muscle_agent.py
```

You should see discovery logs and a diet plan JSON-RPC result.
