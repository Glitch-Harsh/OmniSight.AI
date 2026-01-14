# quick_setup.py - Automatic setup script

import os
import subprocess
import sys

def check_file(filename):
    """Check if file exists"""
    if os.path.exists(filename):
        print(f"✅ {filename} found")
        return True
    else:
        print(f"❌ {filename} missing")
        return False

def create_env_file():
    """Create .env file with prompts"""
    print("\n=== Setting up .env file ===")
    
    if os.path.exists('.env'):
        print("⚠️  .env file already exists")
        overwrite = input("Overwrite? (y/n): ").lower()
        if overwrite != 'y':
            return
    
    print("\nGet your Gemini API key from: https://makersuite.google.com/app/apikey")
    gemini_key = input("Enter your Gemini API Key: ").strip()
    
    env_content = f"""# SatelliteGPT Configuration

# AI Provider: 'gemini' or 'claude'
AI_PROVIDER=gemini

# Gemini API Key
GEMINI_API_KEY={gemini_key}

# Claude API Key (optional)
ANTHROPIC_API_KEY=
"""
    
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print("✅ .env file created!")

def install_requirements():
    """Install Python packages"""
    print("\n=== Installing Python packages ===")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed")
        return True
    except Exception as e:
        print(f"❌ Error installing packages: {e}")
        return False

def check_earth_engine():
    """Check Earth Engine authentication"""
    print("\n=== Checking Earth Engine ===")
    
    try:
        import ee
        ee.Initialize()
        print("✅ Earth Engine authenticated")
        return True
    except:
        print("❌ Earth Engine not authenticated")
        print("\nRun this command:")
        print("  earthengine authenticate")
        return False

def main():
    print("=" * 60)
    print("SATELLITEGPT QUICK SETUP")
    print("=" * 60)
    
    # Check files
    print("\n1. Checking files...")
    files = ['app.py', 'satellite_data.py', 'ai_analysis.py', 'test_system.py', 'requirements.txt']
    all_present = all(check_file(f) for f in files)
    
    if not all_present:
        print("\n⚠️  Some files are missing. Make sure you have all required files.")
        return
    
    # Create .env
    print("\n2. Setting up environment variables...")
    create_env_file()
    
    # Install packages
    print("\n3. Installing packages...")
    if not install_requirements():
        print("\n⚠️  Package installation failed. Try manually:")
        print("  pip install -r requirements.txt")
        return
    
    # Check Earth Engine
    print("\n4. Checking Earth Engine...")
    check_earth_engine()
    
    # Final message
    print("\n" + "=" * 60)
    print("SETUP COMPLETE!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. If Earth Engine failed, run: earthengine authenticate")
    print("2. Test the system: python test_system.py")
    print("3. Run the app: streamlit run app.py")
    print("\n🎉 Happy analyzing!")

if __name__ == "__main__":
    main()