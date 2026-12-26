# Mini-CBOM & Post-Quantum Readiness Scanner

A lightweight, zero-dependency Python CLI tool that inspects live TLS/HTTPS endpoints, inventories active cryptographic primitives, and generates a structured **Cryptographic Bill of Materials (CBOM)** with **NIST Post-Quantum Cryptography (PQC)** migration recommendations.

---

## Why This Matters

As quantum computing advances, classical public-key algorithms (such as **RSA** and **ECC**) face existential threats from **Shor's algorithm** (*"Harvest Now, Decrypt Later"* attacks), while symmetric algorithms face reduced effective key strength from **Grover's algorithm**. Before migrating to NIST-standardized Post-Quantum Cryptography (**ML-KEM** and **ML-DSA**), organizations must first discover and inventory their existing cryptographic assets.

---

## Architecture & Scan Workflow

```text
[Target HTTPS Domain (e.g., github.com:443)]
                     │
                     ▼
┌──────────────────────────────────────────────────────────┐
│  1. Live TLS Handshake & Certificate Inspector           │
│     • Extracts TLS version, cipher suite & key bits      │
│     • Parses X.509 certificate subject, issuer & expiry  │
└────────────────────┬─────────────────────────────────────┘
                     │
                     ▼
┌──────────────────────────────────────────────────────────┐
│  2. Post-Quantum Vulnerability & NIST Mapping Engine     │
│     • Audits asymmetric exposure to Shor's algorithm     │
│     • Audits symmetric key strength against Grover's     │
│     • Maps vulnerable primitives → ML-KEM / ML-DSA       │
└────────────────────┬─────────────────────────────────────┘
                     │
                     ▼
┌──────────────────────────────────────────────────────────┐
│  3. Structured JSON CBOM Exporter                        │
│     • Prints terminal audit summary                      │
│     • Saves machine-readable cbom_<hostname>.json        │
└──────────────────────────────────────────────────────────┘
```

---

## Core Features

* **Live TLS Handshake Inspection:** Connects to target domains over port `443` to extract protocol versions, negotiated cipher suites, symmetric key lengths, and X.509 certificate metadata.
* **Quantum Vulnerability Assessment:** Evaluates classical asymmetric exposure to **Shor's algorithm** and symmetric key sizing against **Grover's algorithm**.
* **NIST PQC Migration Mapping:** Maps vulnerable classical primitives to recommended NIST PQC replacements (**ML-KEM / Kyber**, **ML-DSA / Dilithium**, and **AES-256-GCM**).
* **Automated JSON CBOM Export:** Outputs a machine-readable `cbom_<hostname>.json` report for downstream compliance and cryptographic agility workflows.

---

## Quantum Threat & NIST Migration Reference

| Cryptographic Layer | Classical Primitive | Quantum Threat | Recommended NIST PQC Replacement |
| :--- | :--- | :--- | :--- |
| **Key Exchange** | RSA / ECDHE (`X25519`, `P-256`) | **Shor's Algorithm** (Broken) | **ML-KEM** (`Kyber-768` / Hybrid TLS) |
| **Digital Signatures** | RSA / ECDSA | **Shor's Algorithm** (Broken) | **ML-DSA** (`Dilithium`) / **SLH-DSA** |
| **Symmetric Encryption** | AES-128 | **Grover's Algorithm** (`2^64` security) | **AES-256-GCM** (`2^128` quantum security) |

---

## Tech Stack

* **Language:** Python 3.8+
* **Libraries:** Python Standard Library only (`ssl`, `socket`, `json`, `sys`, `datetime`) — zero external dependencies required.

---

## Quick Start

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd mini_cbom_scanner
   ```

2. **Run a scan against any target domain:**
   ```bash
   python cbom_scanner.py github.com
   ```

3. **View the output:**
   The scanner prints the cryptographic audit in the terminal and saves a structured report to `cbom_github_com.json`.

---

## Sample Output (`cbom_github_com.json`)

```json
{
  "cbom_schema_version": "1.0-mini",
  "scan_timestamp_utc": "2026-12-24T12:30:00+00:00",
  "target": {
    "hostname": "github.com",
    "port": 443
  },
  "cryptographic_assets": {
    "tls_protocol": "TLSv1.3",
    "negotiated_cipher_suite": "TLS_AES_256_GCM_SHA384",
    "symmetric_key_bits": 256,
    "certificate_subject_cn": "github.com",
    "certificate_issuer_org": "DigiCert Inc",
    "certificate_valid_until": "Mar 15 23:59:59 2027 GMT"
  },
  "post_quantum_readiness": {
    "quantum_safe": false,
    "identified_vulnerabilities": [
      "LOW (Symmetric): AES-256/ChaCha20 remains quantum-resistant against Grover's Algorithm"
    ],
    "nist_pqc_migration_plan": []
  }
}
```

---

## Future Roadmap

* Add local X.509 `.pem` / `.crt` certificate file parsing.
* Support batch scanning from a list of domains/endpoints.
* Align output schema with **CycloneDX CBOM** specifications.
