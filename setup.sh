#!/bin/bash

################################################################################
# WiFi Security Auditor Pro - Linux/macOS Installer
################################################################################

set -e

INSTALL_DIR="$HOME/.local/share/wifi-auditor"
BIN_DIR="$HOME/.local/bin"
DESKTOP_DIR="$HOME/.local/share/applications"
APP_NAME="WiFi Security Auditor Pro"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# ============================================================================
# FUNCTIONS
# ============================================================================

print_header() {
    echo -e "${BLUE}============================================================================${NC}"
    echo -e "${BLUE}  WiFi Security Auditor Pro - Installation Wizard${NC}"
    echo -e "${BLUE}============================================================================${NC}"
    echo
}

print_success() {
    echo -e "${GREEN}[✓]${NC} $1"
}

print_error() {
    echo -e "${RED}[✗]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[!]${NC} $1"
}

print_info() {
    echo -e "${BLUE}[*]${NC} $1"
}

check_python() {
    print_info "Checking Python installation..."
    
    if ! command -v python3 &> /dev/null; then
        print_error "Python 3 is not installed"
        echo
        
        OS_TYPE=$(uname -s)
        if [[ "$OS_TYPE" == "Linux" ]]; then
            print_info "To install Python 3, run:"
            echo "  Ubuntu/Debian: sudo apt-get install python3 python3-pip"
            echo "  Fedora:        sudo dnf install python3 python3-pip"
            echo "  Arch:          sudo pacman -S python python-pip"
        elif [[ "$OS_TYPE" == "Darwin" ]]; then
            print_info "To install Python 3, run:"
            echo "  brew install python3"
        fi
        
        exit 1
    fi
    
    PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
    print_success "Python $PYTHON_VERSION found"
}

check_permissions() {
    print_info "Checking write permissions..."
    
    mkdir -p "$BIN_DIR" 2>/dev/null || {
        print_error "Cannot create $BIN_DIR"
        print_info "Trying with sudo..."
        sudo mkdir -p "$BIN_DIR"
    }
    
    print_success "Write permissions verified"
}

create_directories() {
    print_info "Creating installation directories..."
    
    mkdir -p "$INSTALL_DIR"
    mkdir -p "$BIN_DIR"
    mkdir -p "$DESKTOP_DIR"
    mkdir -p "$HOME/.wsa_pro/logs"
    mkdir -p "$HOME/Documents/WSA_Reports"
    
    print_success "Directories created"
}

copy_files() {
    print_info "Copying application files..."
    
    if [ ! -f "$SCRIPT_DIR/wifi_auditor_pro.py" ]; then
        print_error "wifi_auditor_pro.py not found in $SCRIPT_DIR"
        exit 1
    fi
    
    cp "$SCRIPT_DIR/wifi_auditor_pro.py" "$INSTALL_DIR/"
    chmod +x "$INSTALL_DIR/wifi_auditor_pro.py"
    
    print_success "Application files copied"
}

create_launcher() {
    print_info "Creating application launcher..."
    
    LAUNCHER_PATH="$BIN_DIR/wifi-auditor"
    
    cat > "$LAUNCHER_PATH" << 'EOF'
#!/bin/bash
python3 "$HOME/.local/share/wifi-auditor/wifi_auditor_pro.py" "$@"
EOF
    
    chmod +x "$LAUNCHER_PATH"
    
    print_success "Launcher created at $LAUNCHER_PATH"
}

create_desktop_entry() {
    print_info "Creating desktop entry..."
    
    DESKTOP_FILE="$DESKTOP_DIR/wsa-pro.desktop"
    
    cat > "$DESKTOP_FILE" << EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=WiFi Security Auditor Pro
Comment=Enterprise wireless network security auditing
Exec=$LAUNCHER_PATH
Icon=network-wireless
Categories=Utility;Security;System;
Terminal=false
StartupNotify=true
EOF
    
    chmod 644 "$DESKTOP_FILE"
    
    print_success "Desktop entry created"
}

create_man_page() {
    print_info "Creating man page..."
    
    MAN_DIR="$HOME/.local/share/man/man1"
    mkdir -p "$MAN_DIR"
    
    cat > "$MAN_DIR/wifi-auditor.1" << 'EOF'
.TH WIFI-AUDITOR 1 "WiFi Security Auditor Pro"
.SH NAME
wifi-auditor \- Enterprise wireless network security auditing
.SH SYNOPSIS
.B wifi-auditor
.SH DESCRIPTION
WiFi Security Auditor Pro is an enterprise-grade tool for detecting and analyzing 
security vulnerabilities in wireless networks.
.SH OPTIONS
None. Launch with GUI interface.
.SH AUTHOR
Security Engineering Team
.SH SEE ALSO
nmcli(1), iwconfig(8)
EOF
    
    chmod 644 "$MAN_DIR/wifi-auditor.1"
    
    print_success "Man page created"
}

create_uninstaller() {
    print_info "Creating uninstaller..."
    
    UNINSTALL_SCRIPT="$INSTALL_DIR/uninstall.sh"
    
    cat > "$UNINSTALL_SCRIPT" << EOF
#!/bin/bash
echo "WiFi Security Auditor Pro - Uninstaller"
echo
read -p "Are you sure you want to uninstall? (y/N): " confirm
if [[ "\$confirm" =~ ^[Yy]$ ]]; then
    rm -rf "$INSTALL_DIR"
    rm -f "$BIN_DIR/wifi-auditor"
    rm -f "$DESKTOP_DIR/wsa-pro.desktop"
    rm -f "$HOME/.local/share/man/man1/wifi-auditor.1"
    echo "Uninstall complete"
else
    echo "Uninstall cancelled"
fi
EOF
    
    chmod +x "$UNINSTALL_SCRIPT"
    
    print_success "Uninstaller created at $UNINSTALL_SCRIPT"
}

update_path() {
    print_info "Checking PATH configuration..."
    
    if [[ ":$PATH:" != *":$BIN_DIR:"* ]]; then
        SHELL_RC=""
        if [ -f "$HOME/.bashrc" ]; then
            SHELL_RC="$HOME/.bashrc"
        elif [ -f "$HOME/.zshrc" ]; then
            SHELL_RC="$HOME/.zshrc"
        fi
        
        if [ -n "$SHELL_RC" ]; then
            echo "export PATH=\"$BIN_DIR:\$PATH\"" >> "$SHELL_RC"
            print_warning "PATH updated in $SHELL_RC - please run: source $SHELL_RC"
        fi
    else
        print_success "PATH already configured"
    fi
}

# ============================================================================
# MAIN INSTALLATION
# ============================================================================

print_header

echo "System Information:"
echo "  OS: $(uname -s)"
echo "  Architecture: $(uname -m)"
echo "  Install Directory: $INSTALL_DIR"
echo
echo "Press ENTER to continue or CTRL+C to cancel..."
read

check_python
check_permissions
create_directories
copy_files
create_launcher
create_desktop_entry
create_man_page
create_uninstaller
update_path

# ============================================================================
# COMPLETION
# ============================================================================

echo
echo -e "${BLUE}============================================================================${NC}"
echo -e "${GREEN}  Installation Complete!${NC}"
echo -e "${BLUE}============================================================================${NC}"
echo
echo "Location: $INSTALL_DIR"
echo
echo "To launch the application:"
echo "  $ wifi-auditor"
echo "or"
echo "  $ python3 $INSTALL_DIR/wifi_auditor_pro.py"
echo
echo "To uninstall:"
echo "  $ bash $INSTALL_DIR/uninstall.sh"
echo
echo -e "${BLUE}============================================================================${NC}"
echo

exit 0
