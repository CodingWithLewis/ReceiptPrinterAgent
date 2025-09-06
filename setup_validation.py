#!/usr/bin/env python3
"""Setup validation script to check dependencies and configuration."""

import os
import sys
from typing import Dict, List, Tuple

def check_python_version() -> Tuple[bool, str]:
    """Check if Python version is compatible."""
    version = sys.version_info
    if version.major == 3 and version.minor >= 8:
        return True, f"✅ Python {version.major}.{version.minor}.{version.micro}"
    return False, f"❌ Python {version.major}.{version.minor}.{version.micro} (requires 3.8+)"

def check_dependencies() -> Dict[str, Tuple[bool, str]]:
    """Check if required dependencies are installed."""
    dependencies = {
        "openai": "OpenAI API client",
        "dotenv": "Environment variable loading", 
        "pydantic": "Data validation",
        "agents": "AI agent framework",
        "arcadepy": "Arcade API client",
        "libsql_experimental": "Database connectivity",
        "reportlab": "PDF generation",
        "PIL": "Image processing (Pillow)",
        "escpos": "Thermal printer support",
    }
    
    optional_dependencies = {
        "imgkit": "HTML to image conversion",
        "selenium": "Web-based image generation",
        "pdf2image": "PDF to image conversion",
    }
    
    results = {}
    
    # Check required dependencies
    for package, description in dependencies.items():
        try:
            if package == "dotenv":
                import dotenv
            elif package == "PIL":
                import PIL
            else:
                __import__(package)
            results[package] = (True, f"✅ {description}")
        except ImportError:
            results[package] = (False, f"❌ {description} - Missing")
    
    # Check optional dependencies
    for package, description in optional_dependencies.items():
        try:
            __import__(package)
            results[package] = (True, f"✅ {description} (optional)")
        except ImportError:
            results[package] = (False, f"⚠️  {description} (optional) - Missing")
    
    return results

def check_environment_variables() -> Dict[str, Tuple[bool, str]]:
    """Check if required environment variables are set."""
    from dotenv import load_dotenv
    load_dotenv()
    
    required_vars = {
        "OPENAI_API_KEY": "OpenAI API access",
        "ARCADE_API_KEY": "Arcade.dev API access",
    }
    
    optional_vars = {
        "TURSO_DATABASE_URL": "Remote database URL",
        "TURSO_AUTH_TOKEN": "Remote database authentication",
        "ARCADE_USER_ID": "Arcade user identification",
    }
    
    results = {}
    
    # Check required variables
    for var, description in required_vars.items():
        value = os.getenv(var)
        if value and len(value.strip()) > 0:
            # Mask the key for security
            masked = value[:8] + "..." if len(value) > 8 else "***"
            results[var] = (True, f"✅ {description} ({masked})")
        else:
            results[var] = (False, f"❌ {description} - Not set")
    
    # Check optional variables
    for var, description in optional_vars.items():
        value = os.getenv(var)
        if value and len(value.strip()) > 0:
            masked = value[:8] + "..." if len(value) > 8 else "***"
            results[var] = (True, f"✅ {description} ({masked})")
        else:
            results[var] = (False, f"⚠️  {description} (optional) - Not set")
    
    return results

def check_database_connectivity() -> Tuple[bool, str]:
    """Test database connection and table creation."""
    try:
        from src.database.task_db import TaskDatabase
        
        # Test database initialization
        db = TaskDatabase()
        
        # Test basic operations
        recent_tasks = db.get_recent_tasks(limit=1)
        db.close()
        
        return True, "✅ Database connection successful"
    except Exception as e:
        return False, f"❌ Database connection failed: {str(e)}"

def check_thermal_printer() -> Tuple[bool, str]:
    """Check if thermal printer is available."""
    try:
        from escpos.printer import Win32Raw
        # This is just a basic import test - actual printer detection would need specific hardware
        return True, "✅ Thermal printer library available"
    except ImportError:
        return False, "❌ Thermal printer library not available"
    except Exception as e:
        return False, f"⚠️  Thermal printer library available but may have issues: {str(e)}"

def generate_env_template():
    """Generate a .env template file if it doesn't exist."""
    env_template = """# API Keys (Required)
OPENAI_API_KEY=your_openai_api_key_here
ARCADE_API_KEY=your_arcade_api_key_here

# Database Configuration (Optional - uses local SQLite if not set)
TURSO_DATABASE_URL=your_turso_database_url_here
TURSO_AUTH_TOKEN=your_turso_auth_token_here

# User Configuration (Optional)
ARCADE_USER_ID=your_email@example.com
"""
    
    if not os.path.exists('.env'):
        with open('.env', 'w') as f:
            f.write(env_template)
        return "✅ Created .env template file"
    else:
        return "⚠️  .env file already exists"

def main():
    """Run complete setup validation."""
    print("=" * 60)
    print("🔧 RECEIPT PRINTER TASK MANAGER - SETUP VALIDATION")
    print("=" * 60)
    
    all_good = True
    
    # Check Python version
    python_ok, python_msg = check_python_version()
    print(f"\n📍 PYTHON VERSION")
    print(f"   {python_msg}")
    if not python_ok:
        all_good = False
    
    # Check dependencies
    print(f"\n📦 DEPENDENCIES")
    deps = check_dependencies()
    required_missing = []
    optional_missing = []
    
    for package, (status, message) in deps.items():
        print(f"   {message}")
        if not status:
            if "optional" in message:
                optional_missing.append(package)
            else:
                required_missing.append(package)
                all_good = False
    
    # Check environment variables
    print(f"\n🔑 ENVIRONMENT VARIABLES")
    env_vars = check_environment_variables()
    for var, (status, message) in env_vars.items():
        print(f"   {message}")
        if not status and "optional" not in message:
            all_good = False
    
    # Generate .env template if needed
    env_template_msg = generate_env_template()
    print(f"   {env_template_msg}")
    
    # Check database
    print(f"\n💾 DATABASE")
    db_ok, db_msg = check_database_connectivity()
    print(f"   {db_msg}")
    if not db_ok:
        all_good = False
    
    # Check printer
    print(f"\n🖨️  THERMAL PRINTER")
    printer_ok, printer_msg = check_thermal_printer()
    print(f"   {printer_msg}")
    
    # Summary
    print(f"\n" + "=" * 60)
    if all_good:
        print("🎉 SETUP VALIDATION PASSED!")
        print("   Your system is ready to run the Receipt Printer Task Manager.")
        print("\n📋 NEXT STEPS:")
        print("   1. Run 'python main.py' to create tasks manually")
        print("   2. Run 'python agent.py' to extract tasks from Gmail")
        print("   3. Run 'python tools.py' to use Arcade tools")
    else:
        print("⚠️  SETUP VALIDATION FAILED!")
        print("   Please fix the issues above before running the application.")
        
        if required_missing:
            print(f"\n📥 INSTALL MISSING DEPENDENCIES:")
            print(f"   pip install {' '.join(required_missing)}")
        
        if optional_missing:
            print(f"\n📥 OPTIONAL DEPENDENCIES (for enhanced features):")
            print(f"   pip install {' '.join(optional_missing)}")
    
    print("=" * 60)
    
    return all_good

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)