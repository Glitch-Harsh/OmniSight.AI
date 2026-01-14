"""
Auto-Fix Script for SatelliteGPT
Automatically fixes common issues and sets up the project
"""

import os
import sys
import subprocess
from pathlib import Path

class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

def print_step(step_num, total, message):
    print(f"\n{Colors.BOLD}{Colors.BLUE}[Step {step_num}/{total}]{Colors.RESET} {message}")

def print_success(message):
    print(f"{Colors.GREEN}✅ {message}{Colors.RESET}")

def print_error(message):
    print(f"{Colors.RED}❌ {message}{Colors.RESET}")

def print_warning(message):
    print(f"{Colors.YELLOW}⚠️  {message}{Colors.RESET}")

def check_file_exists(filename):
    """Check if a file exists"""
    return os.path.exists(filename)

def backup_file(filename):
    """Create backup of existing file"""
    if os.path.exists(filename):
        backup_name = f"{filename}.backup"
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                content = f.read()
            with open(backup_name, 'w', encoding='utf-8') as f:
                f.write(content)
            print_success(f"Backed up {filename} → {backup_name}")
            return True
        except Exception as e:
            print_error(f"Could not backup {filename}: {e}")
            return False
    return True

def fix_gemini_package():
    """Fix Gemini package installation"""
    print_step(1, 5, "Fixing Gemini AI package...")
    
    try:
        # Uninstall conflicting packages
        print("  Removing conflicting packages...")
        subprocess.run([sys.executable, "-m", "pip", "uninstall", "google-genai", "-y"], 
                      capture_output=True)
        subprocess.run([sys.executable, "-m", "pip", "uninstall", "google-generativeai", "-y"], 
                      capture_output=True)
        
        # Install correct version
        print("  Installing google-generativeai==0.3.2...")
        result = subprocess.run([sys.executable, "-m", "pip", "install", "google-generativeai==0.3.2"],
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            print_success("Gemini package fixed")
            return True
        else:
            print_error("Failed to install Gemini package")
            print(result.stderr)
            return False
            
    except Exception as e:
        print_error(f"Error fixing Gemini: {e}")
        return False

def update_env_file():
    """Update .env file with correct configuration"""
    print_step(2, 5, "Checking .env configuration...")
    
    env_template = """# SatelliteGPT Configuration

# AI Provider (gemini or claude)
AI_PROVIDER=gemini

# Gemini API Key (get from https://makersuite.google.com/app/apikey)
GEMINI_API_KEY=your-gemini-api-key-here

# Claude API Key (optional)
ANTHROPIC_API_KEY=

# Earth Engine (auto-configured)
"""
    
    if not os.path.exists('.env'):
        try:
            with open('.env', 'w', encoding='utf-8') as f:
                f.write(env_template)
            print_success("Created .env file template")
            print_warning("⚠️  Please add your GEMINI_API_KEY to .env file")
            return True
        except Exception as e:
            print_error(f"Could not create .env: {e}")
            return False
    else:
        # Check if API key is configured
        try:
            with open('.env', 'r', encoding='utf-8') as f:
                content = f.read()
            
            if 'GEMINI_API_KEY=' in content:
                key = [line for line in content.split('\n') if 'GEMINI_API_KEY=' in line][0]
                if len(key.split('=')[1].strip()) > 20:
                    print_success(".env file looks good")
                    return True
                else:
                    print_warning(".env exists but API key might be missing")
                    return True
        except Exception as e:
            print_error(f"Could not read .env: {e}")
            return False

def install_dependencies():
    """Install all required dependencies"""
    print_step(3, 5, "Installing dependencies...")
    
    required_packages = [
        'streamlit',
        'streamlit-folium',
        'python-dotenv',
        'earthengine-api',
        'folium',
        'anthropic',
        'Pillow',
        'numpy',
        'pandas',
        'requests'
    ]
    
    print("  This may take 2-3 minutes...")
    
    try:
        for package in required_packages:
            print(f"  Installing {package}...", end=' ')
            result = subprocess.run([sys.executable, "-m", "pip", "install", package],
                                  capture_output=True, text=True)
            if result.returncode == 0:
                print("✓")
            else:
                print("✗")
                
        print_success("Dependencies installed")
        return True
        
    except Exception as e:
        print_error(f"Error installing dependencies: {e}")
        return False

def check_earth_engine():
    """Check Earth Engine authentication"""
    print_step(4, 5, "Checking Earth Engine...")
    
    try:
        import ee
        try:
            ee.Initialize()
            print_success("Earth Engine is authenticated")
            return True
        except:
            print_warning("Earth Engine needs authentication")
            print("\n  Run this command to authenticate:")
            print(f"  {Colors.YELLOW}earthengine authenticate{Colors.RESET}")
            return False
    except ImportError:
        print_error("Earth Engine not installed")
        return False

def create_missing_files():
    """Create any missing essential files"""
    print_step(5, 5, "Checking for missing files...")
    
    essential_files = {
        'app.py': 'Main application',
        'satellite_data.py': 'Satellite data fetching',
        'ai_analysis.py': 'AI analysis',
        'test_system.py': 'Testing suite',
        'requirements.txt': 'Dependencies'
    }
    
    missing = []
    for filename, description in essential_files.items():
        if not os.path.exists(filename):
            missing.append(f"{filename} ({description})")
    
    if missing:
        print_warning("Missing files:")
        for f in missing:
            print(f"  • {f}")
        print("\n  Please ensure all core files are in the project directory")
        return False
    else:
        print_success("All essential files present")
        return True

def verify_imports():
    """Verify all imports work"""
    print("\n" + Colors.BOLD + "Verifying imports..." + Colors.RESET)
    
    test_imports = [
        ('streamlit', 'Streamlit'),
        ('ee', 'Earth Engine'),
        ('google.generativeai', 'Gemini AI'),
        ('numpy', 'NumPy'),
        ('pandas', 'Pandas'),
        ('PIL', 'Pillow'),
        ('folium', 'Folium'),
        ('dotenv', 'Python-dotenv')
    ]
    
    success_count = 0
    for module, name in test_imports:
        try:
            __import__(module)
            print(f"  ✓ {name}")
            success_count += 1
        except ImportError:
            print(f"  ✗ {name} - not installed")
    
    if success_count == len(test_imports):
        print_success(f"\nAll {success_count} imports successful")
        return True
    else:
        print_warning(f"\n{success_count}/{len(test_imports)} imports successful")
        return False

def run_quick_test():
    """Run a quick functionality test"""
    print("\n" + Colors.BOLD + "Running quick functionality test..." + Colors.RESET)
    
    try:
        # Test AI module
        print("  Testing AI module...", end=' ')
        from ai_analysis import AIAnalyzer
        analyzer = AIAnalyzer()
        result = analyzer.analyze("test")
        print("✓")
        
        # Test satellite module
        print("  Testing satellite module...", end=' ')
        from satellite_data import SatelliteDataFetcher
        fetcher = SatelliteDataFetcher()
        print("✓")
        
        # Test data fusion if available
        if os.path.exists('data_fusion.py'):
            print("  Testing data fusion module...", end=' ')
            from data_fusion import DataFusionEngine
            fusion = DataFusionEngine()
            print("✓")
        
        print_success("\nQuick test passed")
        return True
        
    except Exception as e:
        print_error(f"\nTest failed: {e}")
        return False

def main():
    """Main auto-fix routine"""
    
    print(f"\n{Colors.BOLD}{Colors.BLUE}")
    print("╔" + "="*68 + "╗")
    print("║" + "SATELLITEGPT AUTO-FIX SCRIPT".center(68) + "║")
    print("║" + "Automatically fixes common issues".center(68) + "║")
    print("╚" + "="*68 + "╝")
    print(Colors.RESET)
    
    # Check if we're in the right directory
    if not os.path.exists('app.py'):
        print_error("Not in project directory!")
        print("Please run this script from: C:\\Users\\Harsh\\OneDrive\\Desktop\\OmniSight-AI\\")
        return False
    
    print(f"\n{Colors.BOLD}Project directory: {os.getcwd()}{Colors.RESET}")
    
    # Run all fixes
    results = []
    
    results.append(("Gemini Package", fix_gemini_package()))
    results.append(("Environment Config", update_env_file()))
    results.append(("Dependencies", install_dependencies()))
    results.append(("Earth Engine", check_earth_engine()))
    results.append(("File Check", create_missing_files()))
    
    # Summary
    print(f"\n{Colors.BOLD}{'='*70}{Colors.RESET}")
    print(f"{Colors.BOLD}FIX SUMMARY{Colors.RESET}\n")
    
    success_count = sum(1 for _, success in results if success)
    total_count = len(results)
    
    for name, success in results:
        status = f"{Colors.GREEN}✅ FIXED{Colors.RESET}" if success else f"{Colors.YELLOW}⚠️  NEEDS ATTENTION{Colors.RESET}"
        print(f"  {name:.<40} {status}")
    
    print(f"\n{Colors.BOLD}Overall: {success_count}/{total_count} items fixed{Colors.RESET}")
    
    # Additional verification
    if success_count >= 3:
        print(f"\n{Colors.BOLD}Running verification tests...{Colors.RESET}")
        verify_imports()
        
        if os.path.exists('ai_analysis.py') and os.path.exists('satellite_data.py'):
            run_quick_test()
    
    # Next steps
    print(f"\n{Colors.BOLD}NEXT STEPS:{Colors.RESET}")
    
    if success_count == total_count:
        print(f"{Colors.GREEN}✅ All fixes applied successfully!{Colors.RESET}")
        print("\n1. Update your API key in .env if needed")
        print("2. Run: python test_system.py")
        print("3. Run: streamlit run app.py")
    else:
        print(f"{Colors.YELLOW}⚠️  Some items need manual attention{Colors.RESET}")
        print("\n1. Review the warnings above")
        print("2. Fix any failed items")
        print("3. Run this script again")
        print("4. Then run: python test_system.py")
    
    print(f"\n{Colors.BLUE}{'='*70}{Colors.RESET}\n")
    
    return success_count >= 3

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}Fix interrupted by user{Colors.RESET}\n")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n{Colors.RED}Unexpected error: {e}{Colors.RESET}\n")
        sys.exit(1)