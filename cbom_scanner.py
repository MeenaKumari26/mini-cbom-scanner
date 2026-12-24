import ssl
import socket
import json
import sys
from datetime import datetime, timezone

def assess_quantum_risk(cipher_name, tls_version, key_size_estimate):
    """Evaluates quantum vulnerability based on NIST PQC guidelines."""
    risks = []
    recommendations = []

    # Check asymmetric key exchange / signature risk (Shor's Algorithm)
    if "ECDHE" in cipher_name or "RSA" in cipher_name or "ECDSA" in cipher_name:
        risks.append("CRITICAL: Vulnerable to Shor's Algorithm (Harvest Now, Decrypt Later)")
        recommendations.append("Migrate Key Exchange to NIST ML-KEM (Kyber-768) or Hybrid X25519+ML-KEM-768")
        recommendations.append("Migrate Digital Signatures to NIST ML-DSA (Dilithium)")

    # Check symmetric encryption risk (Grover's Algorithm)
    if "AES_128" in cipher_name or "AES128" in cipher_name:
        risks.append("MODERATE: AES-128 security halved by Grover's Algorithm (64-bit post-quantum security)")
        recommendations.append("Upgrade symmetric cipher to AES-256-GCM")
    elif "AES_256" in cipher_name or "CHACHA20" in cipher_name:
        risks.append("LOW (Symmetric): AES-256/ChaCha20 remains quantum-resistant against Grover's Algorithm")

    if tls_version not in ["TLSv1.3"]:
        risks.append(f"WARNING: Outdated {tls_version} detected; lacks modern hybrid PQC support")
        recommendations.append("Enforce TLS 1.3")

    return risks, recommendations

def scan_domain_cbom(hostname, port=443):
    """Connects to a host, extracts TLS/crypto metadata, and builds a CBOM JSON object."""
    context = ssl.create_default_context()
    
    with socket.create_connection((hostname, port), timeout=10) as sock:
        with context.wrap_socket(sock, server_hostname=hostname) as ssock:
            cert = ssock.getpeercert()
            cipher_name, tls_version, secret_bits = ssock.cipher()

            subject = dict(x[0] for x in cert.get("subject", ()))
            issuer = dict(x[0] for x in cert.get("issuer", ()))

            risks, recommendations = assess_quantum_risk(cipher_name, tls_version, secret_bits)

            cbom_report = {
                "cbom_schema_version": "1.0-mini",
                "scan_timestamp_utc": datetime.now(timezone.utc).isoformat(),
                "target": {
                    "hostname": hostname,
                    "port": port
                },
                "cryptographic_assets": {
                    "tls_protocol": tls_version,
                    "negotiated_cipher_suite": cipher_name,
                    "symmetric_key_bits": secret_bits,
                    "certificate_subject_cn": subject.get("commonName", "Unknown"),
                    "certificate_issuer_org": issuer.get("organizationName", "Unknown"),
                    "certificate_valid_until": cert.get("notAfter", "Unknown")
                },
                "post_quantum_readiness": {
                    "quantum_safe": False,
                    "identified_vulnerabilities": risks,
                    "nist_pqc_migration_plan": recommendations
                }
            }
            return cbom_report

if __name__ == "__main__":
    target_host = sys.argv[1] if len(sys.argv) > 1 else "google.com"
    print(f"[*] Scanning cryptographic posture for: {target_host}...\n")
    
    try:
        report = scan_domain_cbom(target_host)
        output_filename = f"cbom_{target_host.replace('.', '_')}.json"
        
        with open(output_filename, "w") as f:
            json.dump(report, f, indent=4)
            
        print(json.dumps(report, indent=4))
        print(f"\n[+] CBOM successfully exported to {output_filename}")
    except Exception as e:
        print(f"[!] Scan failed for {target_host}: {e}")
