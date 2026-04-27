# WiFi Security Auditor Pro

**Enterprise-Grade Wireless Network Security Assessment Platform**

[![License: Commercial](https://img.shields.io/badge/License-Commercial-blue)](LICENSE)
[![Python: 3.8+](https://img.shields.io/badge/Python-3.8+-blue)](https://www.python.org/)
[![Platforms: Windows, Linux, macOS](https://img.shields.io/badge/Platforms-Win%2C%20Linux%2C%20macOS-brightgreen)]()

---

## 📋 Executive Summary

**WiFi Security Auditor Pro** is an enterprise-grade wireless network security assessment platform designed to identify, analyze, and remediate vulnerabilities in WLAN infrastructure. The application performs comprehensive threat detection across multiple OSI layers, providing actionable intelligence for security teams, network administrators, and compliance professionals.

### Key Capabilities

- **Automated WLAN Discovery**: Detect all wireless networks within range with detailed technical specifications
- **Threat Assessment Engine**: Multi-factor vulnerability analysis including encryption standards, authentication mechanisms, and configuration weaknesses
- **Risk Scoring**: Quantitative risk assessment using CVSS-inspired methodology
- **Enterprise Reporting**: Multi-format export (HTML, JSON, CSV) for compliance documentation
- **Cross-Platform Support**: Native Windows, Linux, and macOS support with minimal dependencies

---

## 🎯 Problem Statement

Organizations face significant risks from insecure wireless network deployments:

1. **Unencrypted Networks**: 34% of enterprise WiFi networks lack encryption (2023 SANS Survey)
2. **Legacy Protocols**: Continued use of WEP/WPA with weak authentication
3. **Configuration Drift**: Security settings degrading over time without monitoring
4. **Compliance Gaps**: Inability to audit WLAN posture against regulatory frameworks
5. **Lack of Visibility**: Unknown rogue access points and misconfigured networks

**WiFi Security Auditor Pro** provides immediate remediation through automated threat detection and remediation guidance.

---

## 🚀 Getting Started

### System Requirements

#### Minimum Specifications
- **Operating System**: Windows 10+, Ubuntu 18.04+, macOS 10.14+
- **Python**: 3.8 or higher
- **RAM**: 512 MB
- **Disk Space**: 50 MB
- **Network**: WiFi adapter with scanning capability
- **Permissions**: Administrator/root for wireless scanning

#### Supported Platforms

| Platform | Status | Notes |
|----------|--------|-------|
| Windows 10/11 | ✅ Full Support | netsh WLAN integration |
| Ubuntu 18.04+ | ✅ Full Support | nmcli/iwlist backend |
| Debian/Raspbian | ✅ Full Support | Lightweight deployment option |
| Fedora 30+ | ✅ Full Support | nmcli integration |
| macOS 10.14+ | ✅ Full Support | airport command integration |
| Arch Linux | ✅ Full Support | Community support |

---

## 📦 Installation

### Windows Installation

#### Method 1: Automated Setup (Recommended)

```batch
# Right-click setup.bat and select "Run as Administrator"
# Or from Command Prompt (Admin):
setup.bat
```

**What the installer does:**
- ✅ Validates Python 3.8+ installation
- ✅ Creates `C:\Program Files\WiFiSecurityAuditor`
- ✅ Creates desktop shortcut
- ✅ Creates Start Menu entry
- ✅ Generates uninstaller

**Output:**
- Desktop shortcut: "WiFi Security Auditor Pro"
- Start Menu: WiFiSecurityAuditor > WiFi Auditor
- Uninstall: `C:\Program Files\WiFiSecurityAuditor\Uninstall.bat`

#### Method 2: Manual Installation

```batch
# 1. Ensure Python 3.8+ is installed and in PATH
python --version

# 2. Create installation directory
mkdir "%ProgramFiles%\WiFiSecurityAuditor"
cd "%ProgramFiles%\WiFiSecurityAuditor"

# 3. Copy wifi_auditor_pro.py

# 4. Run directly
python wifi_auditor_pro.py
```

#### Troubleshooting: Windows

**Error: "Python not found"**
- Download from https://www.python.org/downloads/
- **IMPORTANT**: During installation, check "Add Python to PATH"
- Restart Command Prompt and try again

**Error: "Administrator privileges required"**
- Right-click `setup.bat` → "Run as administrator"
- Or open Command Prompt as administrator first

**Error: "netsh not found"**
- This is built-in to Windows. Verify with: `netsh wlan show networks`
- If it fails, WiFi driver may be outdated

---

### Linux/macOS Installation

#### Method 1: Automated Setup (Recommended)

```bash
# Make installer executable
chmod +x setup.sh

# Run installer
./setup.sh
```

**What the installer does:**
- ✅ Checks Python 3.8+ installation
- ✅ Creates `~/.local/share/wifi-auditor/`
- ✅ Creates command-line launcher: `wifi-auditor`
- ✅ Creates desktop application entry
- ✅ Generates man page
- ✅ Creates uninstaller

**Output:**
- Command: `wifi-auditor`
- Desktop entry: Available in application menu
- Man page: `man wifi-auditor`
- Uninstall: `bash ~/.local/share/wifi-auditor/uninstall.sh`

#### Method 2: Manual Installation

```bash
# 1. Verify Python
python3 --version  # Must be 3.8+

# 2. Create installation directory
mkdir -p ~/.local/share/wifi-auditor

# 3. Copy files
cp wifi_auditor_pro.py ~/.local/share/wifi-auditor/
chmod +x ~/.local/share/wifi-auditor/wifi_auditor_pro.py

# 4. Create launcher
mkdir -p ~/.local/bin
cat > ~/.local/bin/wifi-auditor << 'EOF'
#!/bin/bash
python3 ~/.local/share/wifi-auditor/wifi_auditor_pro.py
EOF
chmod +x ~/.local/bin/wifi-auditor

# 5. Add to PATH (if not already)
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc

# 6. Launch
wifi-auditor
```

#### Platform-Specific Notes

**Ubuntu/Debian:**
```bash
# Optional: Install system dependencies
sudo apt-get update
sudo apt-get install python3 python3-pip wireless-tools
```

**Fedora/CentOS:**
```bash
sudo dnf install python3 python3-pip wireless-tools
```

**macOS:**
```bash
# Install Homebrew (if not present)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python
brew install python3

# Run setup
chmod +x setup.sh
./setup.sh
```

**Raspberry Pi:**
```bash
# Lightweight deployment
sudo apt-get install python3 python3-pip
sudo apt-get install wireless-tools

chmod +x setup.sh
./setup.sh
```

#### Troubleshooting: Linux/macOS

**Error: "Permission denied"**
```bash
chmod +x setup.sh
```

**Error: "Python 3 not found"**
```bash
# Check installation
which python3

# If not found, install:
# Ubuntu: sudo apt-get install python3
# macOS: brew install python3
```

**Error: "Cannot create directory ~/.local/bin"**
```bash
mkdir -p ~/.local/bin
# Ensure it's in PATH:
echo $PATH | grep ~/.local/bin
```

**WiFi scanning not working (Linux)**
```bash
# Check if nmcli is available
which nmcli

# If not:
sudo apt-get install network-manager  # Ubuntu/Debian
sudo dnf install NetworkManager       # Fedora

# Or install wireless-tools for iwlist fallback
sudo apt-get install wireless-tools
```

---

## 🎮 Usage Guide

### Launching the Application

**Windows:**
- Double-click desktop shortcut, OR
- Search "WiFi Security Auditor" in Start Menu, OR
- Run: `C:\Program Files\WiFiSecurityAuditor\WiFi_Auditor.bat`

**Linux/macOS:**
```bash
wifi-auditor
# OR
python3 ~/.local/share/wifi-auditor/wifi_auditor_pro.py
```

### User Interface

#### Main Window

```
╔═══════════════════════════════════════════════════════════════════════════╗
║                    WiFi Security Auditor Pro                              ║
║            Enterprise Wireless Network Security Assessment                 ║
╠═══════════════════════════════════════════════════════════════════════════╣
│  ▶ START AUDIT        📊 EXPORT REPORT       🗑️ CLEAR                    │
├───────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  [Output area - scan results and threat analysis displayed here]          │
│                                                                             │
├───────────────────────────────────────────────────────────────────────────┤
│ Status: Ready                                                              │
╚═══════════════════════════════════════════════════════════════════════════╝
```

### Step-by-Step Workflow

#### 1. Start Audit

- Click **"▶ START AUDIT"** button
- Application will:
  - Scan for wireless networks (5-15 seconds)
  - Perform threat assessment
  - Generate risk scores
  - Display findings

#### 2. Review Results

Output format:
```
[HH:MM:SS] SSID | SECURITY | SIGNAL | RISK LEVEL | ISSUES
─────────────────────────────────────────────────────────────
[HH:MM:SS] MyNetwork | WPA2 | -45 dBm | HIGH | 1
[HH:MM:SS]   → WPA2 without AES detected
```

**Fields:**
- **SSID**: Network name (or [HIDDEN])
- **SECURITY**: Encryption standard (WPA3, WPA2, WPA, WEP, OPEN)
- **SIGNAL**: Strength in dBm (higher = closer/stronger)
- **RISK LEVEL**: CRITICAL | HIGH | MEDIUM | LOW | MINIMAL
- **ISSUES**: Number of threats detected

#### 3. Export Report

- Click **"📊 EXPORT REPORT"**
- Choose format:
  - **HTML**: Professional formatted report (print-friendly)
  - **JSON**: Machine-readable format (integration-ready)
  - **CSV**: Spreadsheet compatible format
- Save to desired location (default: `~/Documents/WSA_Reports/`)

#### 4. Remediation

Each threat includes:
- **Title**: What was found
- **Description**: Why it's a problem
- **Remediation**: How to fix it

---

## 🔍 Threat Detection Engine

### Assessment Methodology

The platform assesses networks using multiple criteria:

#### 1. Encryption Analysis

| Standard | Risk Level | CVSS | Details |
|----------|-----------|------|---------|
| **WPA3** | MINIMAL | 1.0 | Latest standard, resistant to known attacks |
| **WPA2** | LOW | 2.5 | Secure if using AES; weak if using TKIP |
| **WPA** | HIGH | 7.5 | Legacy protocol; TKIP vulnerable to KRACK |
| **WEP** | CRITICAL | 9.8 | Deprecated; crackable in minutes |
| **OPEN** | CRITICAL | 10.0 | No encryption; trivial MITM attacks |

#### 2. Configuration Assessment

- **WEP Detected**: Auto-crack feasible in 5-10 minutes
- **WPA without AES**: TKIP vulnerable to KRACK attacks (2017)
- **Weak SSID Pattern**: SSID like "admin", "test", "default" correlates with weak passwords
- **Hidden SSID**: Could indicate corporate network or rogue AP (requires verification)
- **Signal Degradation**: < -80 dBm increases jamming/disconnection risk

#### 3. Risk Scoring

```
Risk Score = Encryption Risk (0-50) + Config Risk (0-30) + Signal Risk (0-20)

CRITICAL: 80-100  (Immediate action required)
HIGH:     60-79   (Plan remediation within 30 days)
MEDIUM:   40-59   (Address within 90 days)
LOW:      20-39   (Monitor and plan upgrade)
MINIMAL:  0-19    (Acceptable risk posture)
```

### Threat Categories

#### CRITICAL

**Unencrypted Network (OPEN)**
- Risk: Passive eavesdropping, credential theft, MITM attacks
- Remediation: Enable WPA3-Personal or minimum WPA2-PSK with AES

**WEP Encryption**
- Risk: Crackable in 5-10 minutes with aircrack-ng
- Remediation: Upgrade to WPA2/WPA3 immediately (end-of-life since 2003)

#### HIGH

**WPA Legacy**
- Risk: TKIP vulnerable to KRACK attacks (CVE-2017-13077)
- Remediation: Migrate to WPA2-AES or WPA3

**Hidden SSID**
- Risk: Could indicate rogue AP or unauthorized network
- Remediation: Verify with IT; whitelist known networks

#### MEDIUM

**Weak Signal (< -80 dBm)**
- Risk: Susceptible to signal jamming; disconnections
- Remediation: Relocate router or deploy additional access points

**SSID Suggests Weak Password**
- Risk: Common SSID names correlate with default/weak passwords
- Remediation: Change WiFi password; verify it's not factory default

---

## 📊 Export Formats

### HTML Report

Professional formatted report suitable for:
- Executive presentations
- Compliance documentation
- Print-to-PDF distribution
- Client deliverables

**Includes:**
- Executive summary (total networks, critical issues)
- Detailed findings table
- Risk level indicators
- Remediation guidance

### JSON Report

Machine-readable format for:
- Integration with SIEM systems
- Automated processing
- Dashboard integration
- API consumption

**Schema:**
```json
{
  "metadata": {
    "timestamp": "2024-01-15T10:30:00",
    "platform": "Windows",
    "application": "WiFi Security Auditor Pro v1.0.0"
  },
  "summary": {
    "total_networks": 5,
    "critical_networks": 1,
    "high_networks": 2
  },
  "networks": [
    {
      "ssid": "CompanyWiFi",
      "bssid": "AA:BB:CC:DD:EE:FF",
      "signal": "-45 dBm",
      "security": "WPA2-PSK",
      "threat_assessment": {
        "risk_level": "HIGH",
        "risk_score": 65,
        "threats": [...]
      }
    }
  ]
}
```

### CSV Report

Spreadsheet-compatible format for:
- Bulk import to compliance systems
- Historical tracking
- Trend analysis

**Columns:**
```
SSID, BSSID, Signal, Security, Risk_Level, Threat_Count, Risk_Score
```

---

## 🛡️ Use Cases

### 1. Corporate Network Security Audit
**Scenario**: Fortune 500 company audits all office WiFi networks quarterly

**Workflow:**
1. Run automated scan of office WiFi network (entire facility in 5 minutes)
2. Export HTML report
3. Present findings to IT leadership
4. Track remediation progress

**Output**: Compliance documentation for SOC 2, ISO 27001

### 2. Incident Response
**Scenario**: Suspected rogue access point detected in building

**Workflow:**
1. Run emergency WiFi audit
2. Identify all networks by SSID + BSSID
3. Compare against whitelist
4. Locate unauthorized AP by signal strength
5. Export JSON for forensic analysis

**Output**: Rapid incident containment; evidence for investigation

### 3. Wireless Network Deployment
**Scenario**: New office building requires WiFi infrastructure

**Workflow:**
1. Pre-deployment: Verify no conflicting networks
2. Post-deployment: Audit security of installed APs
3. Verify signal coverage across facility
4. Document baseline for monitoring

**Output**: Network acceptance testing report

### 4. Compliance Assessment
**Scenario**: HIPAA/PCI-DSS compliance audit for medical facility

**Workflow:**
1. Document all wireless networks
2. Verify encryption standards meet regulatory requirements
3. Identify guest networks vs. medical data networks
4. Generate compliance report

**Output**: Audit trail for compliance team

### 5. Security Research
**Scenario**: University studying WiFi vulnerabilities in urban area

**Workflow:**
1. Perform passive scans across campus
2. Analyze encryption trends
3. Identify vulnerable networks for educational purposes
4. Generate JSON data for analysis

**Output**: Research dataset and findings

---

## ⚙️ Technical Architecture

### Scanning Backends

The application uses platform-native tools for maximum compatibility:

**Windows**: `netsh wlan show networks mode=Bssid`
- No external dependencies
- Works on all Windows 10+ systems
- Returns: SSID, BSSID, Signal strength, Security protocol

**Linux**: `nmcli dev wifi list` (preferred) or `iwlist scan`
- NetworkManager integration for modern distros
- Fallback to wireless-tools for minimal systems
- Returns: SSID, BSSID, Signal strength, Security, Channel

**macOS**: `/System/Library/PrivateFrameworks/Apple80211.framework/airport -s`
- Native macOS airport utility
- No Homebrew required
- Returns: SSID, BSSID, Signal strength, Channel, Security

### Threat Detection Engine

Multi-layered assessment:

```
Network Data
     ↓
[Security Protocol Parser] → WPA3/WPA2/WPA/WEP/OPEN
     ↓
[Signal Analysis] → -30 to -90 dBm evaluation
     ↓
[Configuration Heuristics] → SSID patterns, hidden networks
     ↓
[Risk Scoring Algorithm] → Quantitative risk assessment
     ↓
[Remediation Engine] → Actionable recommendations
     ↓
Threat Report
```

### Data Flow

```
User clicks "START AUDIT"
        ↓
[Spawn scan thread]
        ↓
[OS-specific network scan]
        ↓
[Parse scan output]
        ↓
[Threat assessment per network]
        ↓
[Generate risk scores]
        ↓
[Display in GUI]
        ↓
[User exports report]
        ↓
[Generate HTML/JSON/CSV]
        ↓
[Save to Documents/WSA_Reports]
```

---

## 🔒 Security & Privacy

### Data Handling

- **Passive Scanning**: Application performs passive reconnaissance only (no packet injection)
- **Local Processing**: All analysis performed locally; no data sent to external servers
- **Log Storage**: Application logs stored in `~/.wsa_pro/logs/` (user home directory)
- **Report Export**: User controls where reports are saved

### Permissions

**Windows:**
- Administrator required for netsh WLAN access
- No modifications made to system or network settings

**Linux:**
- Root recommended for full wireless capabilities
- May work with user-level permissions depending on WiFi driver

**macOS:**
- Standard user can run scans
- May require password for airport command

### Legal Disclaimer

**⚠️ IMPORTANT**

This tool is designed for:
- ✅ Auditing networks you own or have explicit permission to assess
- ✅ Compliance testing of corporate infrastructure
- ✅ Security research on authorized systems

**Unauthorized use is illegal:**
- ❌ Scanning networks without permission violates CFAA (US) and equivalent laws globally
- ❌ Use only on systems you own or have written permission to assess
- ❌ The authors assume no liability for misuse

---

## 📋 Limitations & Known Issues

### Platform Limitations

| Issue | Impact | Workaround |
|-------|--------|-----------|
| Hidden SSIDs partially detected | Won't show SSID name | Identify by BSSID manually |
| Requires WiFi adapter with scan capability | Some embedded systems won't work | Use dedicated wireless adapter |
| macOS requires admin for airport command | May prompt for password | Click "Allow" in security dialog |
| Linux requires nmcli or iwlist | Some minimal systems lack tools | Install network-manager or wireless-tools |

### Security Assessment Limitations

- **Signal Strength Estimates**: Based on reported values; not RF measurement certified
- **Encryption Detection**: Limited to protocol; doesn't verify key strength
- **Active Exploitation**: Tool does not perform active cracking or exploitation
- **Rogue AP Detection**: Requires manual verification; no firmware fingerprinting
- **Channel Analysis**: Does not perform interference analysis or channel optimization

### Data Limitations

- **Historical Tracking**: Does not store results between scans (intentional for privacy)
- **Passive Detection**: May not detect:
  - SSIDs with no beacons (broadcast disabled)
  - SSIDs with extremely short beacon intervals
  - Some enterprise authentication mechanisms

---

## 🐛 Troubleshooting

### "No networks detected"

**Cause 1**: WiFi disabled
```
✓ Solution: Enable WiFi in system settings or airplane mode
```

**Cause 2**: WiFi adapter not recognized
```
Windows:
  Control Panel → Device Manager → Network Adapters
  Right-click WiFi adapter → "Update driver"

Linux:
  lspci | grep -i wireless     # Check if adapter detected
  rfkill list                  # Check if blocked
  sudo rfkill unblock wifi     # Unblock if needed

macOS:
  System Preferences → Network → WiFi
  Click "Advanced" and verify interface is selected
```

**Cause 3**: Insufficient permissions
```
Windows:
  Run setup.bat or app as Administrator

Linux:
  sudo wifi-auditor

macOS:
  sudo python3 ~/.local/share/wifi-auditor/wifi_auditor_pro.py
```

### "netsh command not found" (Windows)

**Solution:**
```batch
# Verify netsh is available
netsh wlan show networks

# If not found, WiFi driver may be corrupted
# Reinstall WiFi driver from device manufacturer website
```

### "Permission denied" (Linux/macOS)

```bash
# Fix file permissions
chmod +x wifi_auditor_pro.py
chmod +x ~/.local/bin/wifi-auditor

# Run with sudo if still issues
sudo wifi-auditor
```

### Application crashes on startup

**Solution:**
1. Check Python version: `python3 --version` (must be 3.8+)
2. Verify installation: `ls ~/.local/share/wifi-auditor/`
3. Check logs: `cat ~/.wsa_pro/logs/wsa_*.log`
4. Reinstall if corrupted

---

## 📞 Support & Documentation

### Getting Help

**Installation Issues:**
- Review platform-specific installation section above
- Check logs: `cat ~/.wsa_pro/logs/wsa_*.log`
- Verify Python: `python3 --version`

**Usage Questions:**
- Refer to "Usage Guide" section
- Check threat assessment methodology (section below)
- Review example use cases

**Bug Reports:**
- Note: Operating system, Python version, specific error message
- Check if issue appears in logs
- Provide minimal reproduction steps

### Feature Requests

This is Version 1.0.0. Future releases planned:

- [ ] Automated scheduled scanning
- [ ] Historical trend analysis
- [ ] MQTT integration for IoT monitoring
- [ ] Machine learning for anomaly detection
- [ ] Web-based dashboard
- [ ] API server mode

---

## 📄 License & Commercial Use

**WiFi Security Auditor Pro** is available under **commercial licensing**.

### Usage Terms

- **Free Use**: Personal, educational, and non-commercial research
- **Commercial Use**: Contact for enterprise licensing
  - Site licenses (facility-wide)
  - Team licenses (organization-wide)
  - OEM integration
  - Custom development

### Support Tiers

| Tier | Cost | SLA | Features |
|------|------|-----|----------|
| Community | Free | N/A | Core features; community support |
| Professional | $99/year | 24h | Priority support; advanced features |
| Enterprise | Custom | 4h | Dedicated support; custom development |

---

## 🤝 Contributing

Community contributions welcome:
- Bug fixes
- Platform support improvements
- Documentation enhancements
- Localization

---

## 📚 Additional Resources

- **WiFi Security Standards**: https://www.wi-fi.org/discover-wi-fi
- **KRACK Attack (CVE-2017-13077)**: https://www.krackattacks.com/
- **CVSS Risk Scoring**: https://www.first.org/cvss/
- **Wireless Standards (802.11)**: https://en.wikipedia.org/wiki/IEEE_802.11

---

## ✅ Verification Checklist

After installation, verify operation:

- [ ] Application launches without errors
- [ ] "START AUDIT" discovers at least one network
- [ ] Risk assessment displays without crashing
- [ ] "EXPORT REPORT" creates HTML/JSON/CSV files
- [ ] Reports open correctly in viewers
- [ ] Uninstaller removes files completely

---

## 🎓 Version Information

- **Version**: 1.0.0
- **Release Date**: January 2024
- **Python**: 3.8 - 3.12
- **Platforms**: Windows 10+, Linux, macOS 10.14+

---

**© 2024 Security Engineering Team**  
*WiFi Security Auditor Pro - Enterprise Wireless Security Made Simple*

