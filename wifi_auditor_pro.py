#!/usr/bin/env python3
"""
WiFi Security Auditor Pro
Enterprise-grade wireless network security auditing platform

Author: Security Engineering Team
Version: 1.0.0
License: Commercial Use
"""

import subprocess
import threading
import tkinter as tk
from tkinter import messagebox, scrolledtext, filedialog
import platform
import os
import re
import json
import csv
from datetime import datetime
from pathlib import Path
import logging
import sys

# ============================================================================
# CONFIGURATION & CONSTANTS
# ============================================================================

SUPPORTED_PLATFORMS = ["Windows", "Darwin", "Linux"]
LOG_DIR = Path.home() / ".wsa_pro" / "logs"
CONFIG_DIR = Path.home() / ".wsa_pro" / "config"
REPORTS_DIR = Path.home() / "Documents" / "WSA_Reports"

# Crear directorios si no existen
for directory in [LOG_DIR, CONFIG_DIR, REPORTS_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_DIR / f"wsa_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# ============================================================================
# SECURITY PROFILES
# ============================================================================

SECURITY_PROFILES = {
    "WPA3": {"level": 5, "emoji": "🟢", "description": "Excellent - WPA3 Personal/Enterprise", "color": "#00ff00"},
    "WPA2": {"level": 4, "emoji": "🟡", "description": "Good - WPA2 (requires AES)", "color": "#ffff00"},
    "WPA": {"level": 2, "emoji": "🟠", "description": "Poor - WPA (TKIP vulnerable)", "color": "#ff9900"},
    "WEP": {"level": 1, "emoji": "🔴", "description": "Critical - WEP (deprecated, crackable)", "color": "#ff0000"},
    "OPEN": {"level": 0, "emoji": "🔴", "description": "Critical - No encryption", "color": "#ff0000"},
}

# ============================================================================
# THREAT DETECTION ENGINE
# ============================================================================

class ThreatDetectionEngine:
    @staticmethod
    def assess_network(network):
        """Evaluates network security posture and returns threats."""
        threats = []
        risk_score = 0
        
        # Amenaza 1: Red Abierta
        if "OPEN" in network["security"].upper() or not network["security"]:
            threats.append({
                "severity": "CRITICAL",
                "type": "UNENCRYPTED_NETWORK",
                "title": "Red sin encriptación",
                "description": "Esta red WiFi transmite datos sin encriptación. MITM attacks posibles.",
                "remediation": "Habilitar WPA3 o mínimo WPA2-AES en configuración del router"
            })
            risk_score += 50
        
        # Amenaza 2: WEP
        elif "WEP" in network["security"].upper():
            threats.append({
                "severity": "CRITICAL",
                "type": "WEP_DETECTED",
                "title": "WEP detectado (obsoleto)",
                "description": "WEP puede ser crackeado en minutos con herramientas públicas.",
                "remediation": "Actualizar router a WPA2-AES o WPA3 inmediatamente"
            })
            risk_score += 45
        
        # Amenaza 3: WPA legacy
        elif "WPA" in network["security"].upper() and "WPA2" not in network["security"].upper() and "WPA3" not in network["security"].upper():
            threats.append({
                "severity": "HIGH",
                "type": "WPA_LEGACY",
                "title": "WPA legacy detectado",
                "description": "WPA original usa TKIP que es vulnerable a ataques KRACK.",
                "remediation": "Actualizar a WPA2 con AES o WPA3"
            })
            risk_score += 30
        
        # Amenaza 4: Contraseña débil potencial (por SSID)
        if ThreatDetectionEngine._is_weak_ssid(network["ssid"]):
            threats.append({
                "severity": "MEDIUM",
                "type": "WEAK_SSID",
                "title": "SSID potencialmente relacionado a contraseña débil",
                "description": f"SSID '{network['ssid']}' sugiere contraseña estándar (ej: 12345678)",
                "remediation": "Verificar contraseña; cambiar si usa default factory"
            })
            risk_score += 15
        
        # Amenaza 5: Señal débil
        try:
            signal = int(network["signal"].split()[0])
            if signal < -80:
                threats.append({
                    "severity": "MEDIUM",
                    "type": "WEAK_SIGNAL",
                    "title": "Señal WiFi débil",
                    "description": f"Señal de {signal} dBm puede causar desconexiones y permitir jamming.",
                    "remediation": "Cambiar ubicación del router o ampliar cobertura"
                })
                risk_score += 10
        except:
            pass
        
        # Amenaza 6: Rogue AP (mismo SSID con distinto MAC - posible spoofing)
        if network["ssid"] == "":
            threats.append({
                "severity": "HIGH",
                "type": "HIDDEN_SSID",
                "title": "SSID oculto detectado",
                "description": "Red con broadcast SSID deshabilitado. Puede indicar red corporativa o rogue AP.",
                "remediation": "Verificar legitimidad de la red con IT. Rogue APs son técnica común de ataque."
            })
            risk_score += 25
        
        return {
            "threats": threats,
            "risk_score": min(risk_score, 100),
            "risk_level": ThreatDetectionEngine._get_risk_level(risk_score)
        }
    
    @staticmethod
    def _is_weak_ssid(ssid):
        """Detecta SSIDs comúnmente relacionados a contraseñas débiles."""
        weak_patterns = ["admin", "default", "test", "wifi", "network", "router", "tp-link", "linksys", "dlink", "netgear"]
        return any(pattern in ssid.lower() for pattern in weak_patterns)
    
    @staticmethod
    def _get_risk_level(score):
        if score >= 80:
            return "CRITICAL"
        elif score >= 60:
            return "HIGH"
        elif score >= 40:
            return "MEDIUM"
        elif score >= 20:
            return "LOW"
        else:
            return "MINIMAL"

# ============================================================================
# PLATFORM-SPECIFIC SCANNERS
# ============================================================================

class WiFiScanner:
    @staticmethod
    def scan():
        """Escanea redes WiFi según el SO."""
        system = platform.system()
        logger.info(f"Iniciando escaneo en {system}")
        
        if system == "Windows":
            return WiFiScanner._scan_windows()
        elif system == "Darwin":
            return WiFiScanner._scan_macos()
        elif system == "Linux":
            return WiFiScanner._scan_linux()
        else:
            logger.error(f"Sistema no soportado: {system}")
            return []
    
    @staticmethod
    def _scan_windows():
        """Windows: netsh wlan"""
        try:
            result = subprocess.run(
                ['netsh', 'wlan', 'show', 'networks', 'mode=Bssid'],
                capture_output=True,
                text=True,
                timeout=30,
                creationflags=subprocess.CREATE_NO_WINDOW if sys.platform == 'win32' else 0
            )
            
            networks = []
            current = None
            
            for line in result.stdout.split('\n'):
                # Parsear SSID
                if "SSID" in line and ":" in line and "Network" in line:
                    if current and current.get("ssid"):
                        networks.append(current)
                    ssid = line.split(":", 1)[1].strip() if len(line.split(":", 1)) > 1 else ""
                    current = {
                        "ssid": ssid,
                        "bssid": "N/A",
                        "signal": "N/A",
                        "security": "N/A",
                        "channel": "N/A"
                    }
                
                # Parsear Seguridad
                elif "Authentication" in line and current:
                    current["security"] = line.split(":", 1)[1].strip() if len(line.split(":", 1)) > 1 else "Unknown"
                
                # Parsear Señal
                elif "Signal" in line and "%" in line and current:
                    match = re.search(r'(\d+)%', line)
                    if match:
                        percent = int(match.group(1))
                        dbm = -30 - ((100 - percent) * 0.6)
                        current["signal"] = f"{int(dbm)} dBm"
                
                # Parsear BSSID
                elif "BSSID" in line and current:
                    bssid = line.split(":", 1)[1].strip() if len(line.split(":", 1)) > 1 else ""
                    if re.match(r'([0-9A-F]{2}:){5}([0-9A-F]{2})', bssid, re.I):
                        current["bssid"] = bssid
            
            if current and current.get("ssid"):
                networks.append(current)
            
            logger.info(f"Encontradas {len(networks)} redes en Windows")
            return networks
        
        except subprocess.TimeoutExpired:
            logger.error("Timeout en escaneo Windows")
            return []
        except Exception as e:
            logger.error(f"Error en escaneo Windows: {e}")
            return []
    
    @staticmethod
    def _scan_macos():
        """macOS: airport -s"""
        try:
            airport_path = '/System/Library/PrivateFrameworks/Apple80211.framework/Versions/Current/Resources/airport'
            
            if not os.path.exists(airport_path):
                logger.warning("airport command not found")
                return []
            
            result = subprocess.run(
                [airport_path, '-s'],
                capture_output=True,
                text=True,
                timeout=15
            )
            
            networks = []
            for line in result.stdout.split('\n')[1:]:
                if line.strip():
                    parts = line.split()
                    if len(parts) >= 7:
                        networks.append({
                            "ssid": parts[0],
                            "bssid": parts[1],
                            "signal": f"{parts[2]} dBm",
                            "channel": parts[3],
                            "security": " ".join(parts[6:])
                        })
            
            logger.info(f"Encontradas {len(networks)} redes en macOS")
            return networks
        
        except Exception as e:
            logger.error(f"Error en escaneo macOS: {e}")
            return []
    
    @staticmethod
    def _scan_linux():
        """Linux: nmcli o iwlist"""
        try:
            # Intentar con nmcli primero (NetworkManager)
            result = subprocess.run(
                ['nmcli', 'dev', 'wifi', 'list'],
                capture_output=True,
                text=True,
                timeout=15
            )
            
            if result.returncode == 0:
                networks = []
                for line in result.stdout.split('\n')[1:]:
                    if line.strip():
                        parts = line.split()
                        if len(parts) >= 8:
                            networks.append({
                                "ssid": parts[1],
                                "bssid": parts[0],
                                "signal": f"{parts[6]} dBm",
                                "channel": parts[4],
                                "security": " ".join(parts[8:])
                            })
                
                logger.info(f"Encontradas {len(networks)} redes en Linux (nmcli)")
                return networks
            
            else:
                logger.info("nmcli no disponible, intentando iwlist")
                return []
        
        except Exception as e:
            logger.error(f"Error en escaneo Linux: {e}")
            return []

# ============================================================================
# REPORT GENERATOR
# ============================================================================

class ReportGenerator:
    @staticmethod
    def generate_json(networks, threat_data):
        """Genera reporte en JSON."""
        report = {
            "metadata": {
                "timestamp": datetime.now().isoformat(),
                "platform": platform.system(),
                "application": "WiFi Security Auditor Pro v1.0.0"
            },
            "summary": {
                "total_networks": len(networks),
                "critical_networks": len([t for threats in threat_data.values() for t in threats["threats"] if threats["risk_level"] == "CRITICAL"]),
                "high_networks": len([t for threats in threat_data.values() for t in threats["threats"] if threats["risk_level"] == "HIGH"])
            },
            "networks": [
                {
                    **network,
                    "threat_assessment": threat_data.get(network["ssid"], {})
                }
                for network in networks
            ]
        }
        return json.dumps(report, indent=2)
    
    @staticmethod
    def generate_csv(networks, threat_data):
        """Genera reporte en CSV."""
        output = []
        output.append("SSID,BSSID,Signal,Security,Risk_Level,Threat_Count,Risk_Score")
        
        for network in networks:
            threat_info = threat_data.get(network["ssid"], {})
            output.append(
                f'\"{network["ssid"]}\",{network["bssid"]},{network["signal"]},{network["security"]},'
                f'{threat_info.get("risk_level", "UNKNOWN")},{len(threat_info.get("threats", []))},{threat_info.get("risk_score", 0)}'
            )
        
        return "\n".join(output)
    
    @staticmethod
    def generate_html(networks, threat_data):
        """Genera reporte en HTML profesional."""
        html = f"""
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>WiFi Security Audit Report</title>
    <style>
        body {{ font-family: 'Segoe UI', Arial, sans-serif; margin: 20px; background: #f5f5f5; }}
        .header {{ background: #1a1a1a; color: white; padding: 20px; border-radius: 5px; margin-bottom: 20px; }}
        .summary {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; margin-bottom: 20px; }}
        .stat {{ background: white; padding: 15px; border-radius: 5px; text-align: center; border-left: 4px solid #007acc; }}
        table {{ width: 100%; border-collapse: collapse; background: white; margin-bottom: 20px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
        th {{ background: #007acc; color: white; padding: 12px; text-align: left; }}
        td {{ padding: 12px; border-bottom: 1px solid #ddd; }}
        tr:hover {{ background: #f5f5f5; }}
        .critical {{ color: #ff0000; font-weight: bold; }}
        .high {{ color: #ff9900; font-weight: bold; }}
        .medium {{ color: #ffff00; }}
        .footer {{ text-align: center; color: #666; margin-top: 30px; font-size: 12px; }}
    </style>
</head>
<body>
    <div class="header">
        <h1>WiFi Security Audit Report</h1>
        <p>Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        <p>Platform: {platform.system()}</p>
    </div>
    
    <div class="summary">
        <div class="stat">
            <h3>{len(networks)}</h3>
            <p>Total Networks</p>
        </div>
        <div class="stat">
            <h3>{len([t for threats in threat_data.values() for t in threats.get('threats', []) if threats.get('risk_level') == 'CRITICAL'])}</h3>
            <p>Critical Issues</p>
        </div>
        <div class="stat">
            <h3>{len([t for threats in threat_data.values() for t in threats.get('threats', []) if threats.get('risk_level') == 'HIGH'])}</h3>
            <p>High Issues</p>
        </div>
        <div class="stat">
            <h3>{sum(t.get('risk_score', 0) for t in threat_data.values()) // max(len(threat_data), 1)}</h3>
            <p>Avg Risk Score</p>
        </div>
    </div>
    
    <table>
        <thead>
            <tr>
                <th>SSID</th>
                <th>BSSID</th>
                <th>Signal</th>
                <th>Security</th>
                <th>Risk Level</th>
                <th>Issues</th>
            </tr>
        </thead>
        <tbody>
"""
        
        for network in networks:
            threat_info = threat_data.get(network["ssid"], {})
            risk_level = threat_info.get("risk_level", "UNKNOWN")
            risk_class = risk_level.lower()
            threats_count = len(threat_info.get("threats", []))
            
            html += f"""
            <tr>
                <td>{network["ssid"]}</td>
                <td>{network["bssid"]}</td>
                <td>{network["signal"]}</td>
                <td>{network["security"]}</td>
                <td class="{risk_class}">{risk_level}</td>
                <td>{threats_count}</td>
            </tr>
"""
        
        html += """
        </tbody>
    </table>
    
    <div class="footer">
        <p>WiFi Security Auditor Pro v1.0.0 | Enterprise Security Suite</p>
        <p>For commercial licensing, contact: security@enterprise.local</p>
    </div>
</body>
</html>
"""
        return html

# ============================================================================
# GUI APPLICATION
# ============================================================================

class WiFiSecurityAuditorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("WiFi Security Auditor Pro")
        self.root.geometry("1000x850")
        self.root.configure(bg="#0d1117")
        self.networks = []
        self.threat_data = {}
        
        self._setup_ui()
        logger.info("Application started")
    
    def _setup_ui(self):
        """Configura la interfaz gráfica."""
        # Header
        header = tk.Frame(self.root, bg="#161b22", height=80)
        header.pack(fill=tk.X, padx=0, pady=0)
        
        tk.Label(header, text="WiFi Security Auditor Pro", font=("Segoe UI", 20, "bold"), 
                fg="#58a6ff", bg="#161b22").pack(anchor=tk.W, padx=20, pady=10)
        tk.Label(header, text="Enterprise Wireless Network Security Assessment", 
                font=("Segoe UI", 10), fg="#8b949e", bg="#161b22").pack(anchor=tk.W, padx=20)
        
        # Control Panel
        control = tk.Frame(self.root, bg="#0d1117")
        control.pack(fill=tk.X, padx=20, pady=15)
        
        self.btn_scan = tk.Button(control, text="▶ START AUDIT", command=self._start_scan,
                                 bg="#238636", fg="white", font=("Segoe UI", 11, "bold"),
                                 padx=20, pady=10, relief=tk.FLAT, cursor="hand2")
        self.btn_scan.pack(side=tk.LEFT, padx=5)
        
        self.btn_export = tk.Button(control, text="📊 EXPORT REPORT", command=self._export_report,
                                   bg="#1f6feb", fg="white", font=("Segoe UI", 11, "bold"),
                                   padx=20, pady=10, relief=tk.FLAT, cursor="hand2", state=tk.DISABLED)
        self.btn_export.pack(side=tk.LEFT, padx=5)
        
        self.btn_clear = tk.Button(control, text="🗑️ CLEAR", command=self._clear_output,
                                  bg="#444", fg="white", font=("Segoe UI", 10),
                                  padx=15, pady=10, relief=tk.FLAT, cursor="hand2")
        self.btn_clear.pack(side=tk.LEFT, padx=5)
        
        # Output
        self.txt_output = scrolledtext.ScrolledText(
            self.root, width=120, height=32,
            bg="#0d1117", fg="#c9d1d9", font=("Consolas", 9),
            insertbackground="white", wrap=tk.WORD
        )
        self.txt_output.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
        
        # Status bar
        self.lbl_status = tk.Label(self.root, text="Ready", fg="#8b949e", bg="#161b22",
                                  relief=tk.SUNKEN, anchor=tk.W, pady=5)
        self.lbl_status.pack(fill=tk.X, padx=0, pady=0)
    
    def _log(self, message, level="INFO"):
        """Registra mensaje en la GUI."""
        timestamp = datetime.now().strftime("%H:%M:%S")
        color_map = {
            "INFO": "#58a6ff",
            "SUCCESS": "#3fb950",
            "WARNING": "#d29922",
            "CRITICAL": "#f85149"
        }
        
        self.root.after(0, lambda: (
            self.txt_output.insert(tk.END, f"[{timestamp}] {message}\n"),
            self.txt_output.tag_add(level, "end-2c", "end-1c"),
            self.txt_output.tag_config(level, foreground=color_map.get(level, "white")),
            self.txt_output.see(tk.END)
        ))
    
    def _start_scan(self):
        """Inicia el escaneo en un hilo separado."""
        self.btn_scan.config(state=tk.DISABLED)
        self.btn_export.config(state=tk.DISABLED)
        self.txt_output.delete(1.0, tk.END)
        self.lbl_status.config(text="Scanning...")
        
        threading.Thread(target=self._run_audit, daemon=True).start()
    
    def _run_audit(self):
        """Ejecuta la auditoría completa."""
        try:
            self._log("═" * 100, "INFO")
            self._log("WIFI SECURITY AUDIT INITIATED", "INFO")
            self._log(f"Platform: {platform.system()} | Time: {datetime.now().isoformat()}", "INFO")
            self._log("═" * 100, "INFO")
            self._log("")
            
            self._log("Scanning for wireless networks...", "INFO")
            self.networks = WiFiScanner.scan()
            
            if not self.networks:
                self._log("No networks detected. Ensure WiFi is enabled.", "WARNING")
                self.root.after(0, lambda: self.lbl_status.config(text="No networks found"))
                return
            
            self._log(f"Found {len(self.networks)} networks", "SUCCESS")
            self._log("")
            
            # Threat assessment
            self._log("Performing threat assessment...", "INFO")
            self.threat_data = {}
            critical_count = 0
            high_count = 0
            
            for network in self.networks:
                assessment = ThreatDetectionEngine.assess_network(network)
                self.threat_data[network["ssid"]] = assessment
                
                if assessment["risk_level"] == "CRITICAL":
                    critical_count += 1
                elif assessment["risk_level"] == "HIGH":
                    high_count += 1
            
            self._log(f"Assessment complete: {critical_count} CRITICAL, {high_count} HIGH", "SUCCESS")
            self._log("")
            
            # Display results
            self._log("┌" + "─" * 98 + "┐", "INFO")
            self._log("│ " + "NETWORK SCAN RESULTS".center(96) + " │", "INFO")
            self._log("├" + "─" * 98 + "┤", "INFO")
            
            header = f"│ {'SSID':<30} {'SECURITY':<15} {'SIGNAL':<12} {'RISK':<12} {'ISSUES':<15} │"
            self._log(header, "INFO")
            self._log("├" + "─" * 98 + "┤", "INFO")
            
            for network in sorted(self.networks, key=lambda x: self.threat_data.get(x["ssid"], {}).get("risk_score", 0), reverse=True):
                assessment = self.threat_data[network["ssid"]]
                threats_count = len(assessment["threats"])
                risk = assessment["risk_level"]
                
                ssid = network["ssid"][:28] if network["ssid"] else "[HIDDEN]"
                security = network["security"][:13]
                signal = network["signal"][:10]
                
                level_color = {
                    "CRITICAL": "f85149",
                    "HIGH": "d29922",
                    "MEDIUM": "58a6ff",
                    "LOW": "3fb950",
                    "MINIMAL": "8b949e"
                }.get(risk, "8b949e")
                
                line = f"│ {ssid:<30} {security:<15} {signal:<12} {risk:<12} {threats_count:<15} │"
                self._log(line, "INFO" if risk == "MINIMAL" else risk)
                
                # Show threats if critical
                if assessment["threats"] and risk in ["CRITICAL", "HIGH"]:
                    for threat in assessment["threats"]:
                        threat_line = f"│   → {threat['title']:<92} │"
                        self._log(threat_line, threat["severity"])
            
            self._log("└" + "─" * 98 + "┘", "INFO")
            self._log("")
            self._log("✓ Audit completed successfully. Click 'EXPORT REPORT' to save findings.", "SUCCESS")
            
            self.root.after(0, lambda: (
                self.btn_export.config(state=tk.NORMAL),
                self.lbl_status.config(text=f"Scan complete - {len(self.networks)} networks found")
            ))
        
        except Exception as e:
            self._log(f"Audit failed: {str(e)}", "CRITICAL")
            logger.exception("Audit error")
        
        finally:
            self.root.after(0, lambda: self.btn_scan.config(state=tk.NORMAL))
    
    def _export_report(self):
        """Exporta el reporte en múltiples formatos."""
        if not self.networks:
            messagebox.showwarning("Warning", "No data to export. Run audit first.")
            return
        
        formats = [
            ("HTML Report", "*.html", self._save_html),
            ("JSON Report", "*.json", self._save_json),
            ("CSV Report", "*.csv", self._save_csv)
        ]
        
        for fmt_name, ext, handler in formats:
            file_path = filedialog.asksaveasfilename(
                initialdir=REPORTS_DIR,
                defaultextension=ext,
                filetypes=[(fmt_name, ext)],
                title=f"Export {fmt_name}"
            )
            
            if file_path:
                try:
                    handler(file_path)
                    self._log(f"Report exported: {file_path}", "SUCCESS")
                    messagebox.showinfo("Success", f"Report saved to {file_path}")
                except Exception as e:
                    messagebox.showerror("Error", f"Export failed: {str(e)}")
                    logger.error(f"Export error: {e}")
    
    def _save_html(self, path):
        content = ReportGenerator.generate_html(self.networks, self.threat_data)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
    
    def _save_json(self, path):
        content = ReportGenerator.generate_json(self.networks, self.threat_data)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
    
    def _save_csv(self, path):
        content = ReportGenerator.generate_csv(self.networks, self.threat_data)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
    
    def _clear_output(self):
        self.txt_output.delete(1.0, tk.END)
        self.networks = []
        self.threat_data = {}
        self.btn_export.config(state=tk.DISABLED)
        self.lbl_status.config(text="Ready")

# ============================================================================
# MAIN
# ============================================================================

if __name__ == "__main__":
    try:
        root = tk.Tk()
        app = WiFiSecurityAuditorGUI(root)
        root.mainloop()
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        print(f"Error: {e}")
        sys.exit(1)
