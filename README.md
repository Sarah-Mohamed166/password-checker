<div align="center">

<img src="images/logo.svg" alt="Password Strength Checker Logo" width="200"/>

<br/>

# Password Strength Checker

### Real-time Password Analysis Engine

![Python](https://img.shields.io/badge/Python-3.10-3776AB?style=flat&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-000000?style=flat&logo=flask&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat&logo=javascript&logoColor=black)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=flat)
![Domain](https://img.shields.io/badge/Domain-Cybersecurity-blue?style=flat)
![Batch](https://img.shields.io/badge/Batch-2026-orange?style=flat)
![DecodeLabs](https://img.shields.io/badge/Powered%20by-DecodeLabs-7c3aed?style=flat)

---

**Designed & Built by [Sarah Mohamed](https://github.com/Sarah-Mohamed166)**

*Project 1 of the DecodeLabs Cybersecurity Industrial Training Program — Batch 2026*

</div>

---

## About the Author

| | |
|---|---|
| **Developer** | Sarah Mohamed |
| **GitHub** | [@Sarah-Mohamed166](https://github.com/Sarah-Mohamed166) |
| **Program** | DecodeLabs Cybersecurity Internship |
| **Batch** | 2026 |
| **Project** | #1 — Password Strength Checker |

> This project was independently designed, coded, and documented by **Sarah Mohamed** as part of the DecodeLabs Cybersecurity Industrial Training Program. The Flask backend, regex-based analysis logic, real-time UI, and dark-themed frontend were all built from scratch.

---

## Overview

A full-stack **Password Strength Checker** built with Python and Flask. It analyzes passwords in real time against four security criteria using regex pattern matching, returns a structured JSON response from the backend, and renders live visual feedback in the browser — a strength meter, individual criteria checks, and a contextual security message.

---

## Problem Statement

Weak passwords are one of the most common attack vectors in cybersecurity. Users often underestimate what makes a password secure. This tool addresses that gap by giving immediate, criteria-based feedback that teaches users *why* a password is weak or strong — not just *that* it is.

---

## How It Works

```
User types password
       ↓
  [index.html]  →  fetch('/check', POST)  →  [app.py]
                                                  ↓
                                          check_password()
                                          ├── len >= 8?        → has_len
                                          ├── [A-Z] match?     → has_upper
                                          ├── [0-9] match?     → has_digit
                                          └── [^A-Za-z0-9]?   → has_symbol
                                                  ↓
                                          returns JSON { tier, message, ... }
       ↓
  UI updates live → meter, checks, label, result box
```

---

## Strength Tiers

| Tier | Condition | Color |
|------|-----------|-------|
| 🔴 **Weak** | Less than 8 chars, OR only letters | Red |
| 🟡 **Medium** | 8+ chars + at least 1 of: uppercase / digit / symbol | Amber |
| 🟢 **Strong** | 8+ chars + uppercase + digit + symbol (all 3) | Green |

---

## Security Criteria

| Check | Regex Pattern | Requirement |
|-------|--------------|-------------|
| Length | `len(password) >= 8` | Minimum 8 characters |
| Uppercase | `[A-Z]` | At least one capital letter |
| Digit | `[0-9]` | At least one number |
| Symbol | `[^A-Za-z0-9]` | At least one special character |

---

## Features

- **Real-time analysis** — live feedback as you type (120ms debounce)
- **Flask REST API** — `/check` endpoint returns structured JSON
- **Regex-based engine** — Python `re` module for pattern matching
- **4-segment strength meter** — visual bar fills based on tier
- **Individual criteria checks** — each rule lights up when passed
- **Show/hide password toggle** — eye button for usability
- **Contextual messages** — specific guidance per result
- **Reset button** — clears all state instantly
- **Dark themed UI** — professional cybersecurity aesthetic

---

## Project Structure

```
password-checker/
│
├── app.py                  # Flask backend — routing & password logic
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
│
├── images/
│   └── logo.svg            # Custom project logo
│
└── templates/
    └── index.html          # Frontend UI — meter, checks, live JS
```

---

## API Reference

### `POST /check`

**Request body:**
```json
{ "password": "MyP@ssw0rd" }
```

**Response:**
```json
{
  "tier":       "strong",
  "message":    "All criteria met. High entropy, brute-force resistant.",
  "has_len":    true,
  "has_upper":  true,
  "has_digit":  true,
  "has_symbol": true,
  "length":     10
}
```

---

## How to Run

### 1. Clone the repository
```bash
git clone https://github.com/Sarah-Mohamed166/password-checker.git
cd password-checker
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Flask app
```bash
python app.py
```

### 4. Open in browser
```
http://127.0.0.1:5000
```

---

## Key Concepts Demonstrated

| Concept | Implementation |
|---------|---------------|
| Flask routing | `@app.route` for GET and POST endpoints |
| REST API design | JSON request/response with `jsonify` |
| Regex pattern matching | Python `re.search()` for character class detection |
| Conditional scoring | Multi-criteria tier logic |
| Frontend-backend communication | `fetch()` API with async/await |
| Debouncing | 120ms input delay to avoid excessive API calls |
| DOM manipulation | Live UI updates without page reload |

---

## Built With

| Technology | Role |
|------------|------|
| Python 3.10 | Backend language |
| Flask 3.0 | Web framework & REST API |
| `re` (regex) | Password pattern analysis |
| HTML5 | Frontend structure |
| CSS3 | Dark theme, animations, transitions |
| Vanilla JavaScript | Live fetch, DOM updates, debounce |

---

## Skills Gained

- Backend development with Python & Flask
- RESTful API design and JSON communication
- Regex pattern matching for data validation
- Async JavaScript with the Fetch API
- Real-time UI feedback without page reloads
- Cybersecurity thinking — password entropy & attack resistance

---

<div align="center">

*Built with 🔐 by **[Sarah Mohamed](https://github.com/Sarah-Mohamed166)***

*"A strong password is your first line of defense."*

---

**DecodeLabs Cybersecurity Internship — Batch 2026**

📞 +91 89330 06408 &nbsp;|&nbsp; ✉️ decodelabs.tech@gmail.com &nbsp;|&nbsp; 🌐 [www.decodelabs.tech](https://www.decodelabs.tech)

</div>
