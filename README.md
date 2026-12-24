Mini-CBOM & Post-Quantum Readiness Scanner

A lightweight, zero-dependency Python CLI tool that inspects live TLS/HTTPS endpoints, inventories active cryptographic primitives, and generates a structured Cryptographic Bill of Materials (CBOM) with Post-Quantum Cryptography (PQC) migration recommendations.

Why This Matters

As quantum computing advances, classical asymmetric algorithms (such as RSA and ECC) face existential threats from Shor's algorithm ("Harvest Now, Decrypt Later" attacks), while symmetric algorithms face reduced key strength from Grover's algorithm. Before migrating to NIST-standardized Post-Quantum Cryptography (ML-KEM and ML-DSA), organizations must first discover and inventory their existing cryptographic assets.

Features

• Live TLS Handshake Inspection: Connects to target domains over port 443 to extract protocol versions, negotiated cipher suites, symmetric key lengths, and X.509 certificate metadata.
• Quantum Vulnerability Assessment: Evaluates classical asymmetric exposure to Shor's algorithm and symmetric key sizing against Grover's algorithm.
• NIST PQC Migration Mapping: Maps vulnerable classical primitives to recommended NIST PQC replacements (ML-KEM / Kyber, ML-DSA / Dilithium, and AES-256-GCM).
• Automated JSON CBOM Export: Outputs a machine-readable cbom_<domain>.json report for downstream compliance or crypto-agility workflows.

Tech Stack

• Language: Python 3.8+
• Libraries: Standard Library only (ssl, socket, json, sys, datetime) — no external dependencies required.

Quick Start

1. Clone the repository:bash
git clone https://github.com/MeenaKumari26/mini_cbom_scanner.git
cd mini-cbom-scanner
Use code with caution.
2. Run a scan against any target domain:bash
python cbom_scanner.py github.com
Use code with caution.
3. View the output:
The scanner prints the cryptographic audit in the terminal and saves a structured report to cbom_github_com.json.

Sample Output

json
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
Use code with caution.

Future Roadmap

• Add local X.509 .pem / .crt certificate file parsing.
• Support batch scanning from a list of domains/endpoints.
• Align output schema with CycloneDX CBOM specifications.