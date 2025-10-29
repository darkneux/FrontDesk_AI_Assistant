#!/usr/bin/env python3
"""
Validate .env file configuration
Checks for required variables and proper format
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Colors for terminal output
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    END = '\033[0m'

def check_env_file():
    """Validate .env file"""
    print(f"{Colors.BLUE}{'='*60}{Colors.END}")
    print(f"{Colors.BLUE}🔍 Validating .env File{Colors.END}")
    print(f"{Colors.BLUE}{'='*60}{Colors.END}\n")
    
    env_path = Path(".env")
    
    if not env_path.exists():
        print(f"{Colors.RED}❌ .env file not found!{Colors.END}")
        print(f"{Colors.YELLOW}💡 Create it from .env.example:{Colors.END}")
        print(f"   cp .env.example .env")
        return False
    
    # Load environment variables
    load_dotenv()
    
    errors = []
    warnings = []
    success = []
    
    # Required variables
    required_vars = {
        "LIVEKIT_URL": {
            "required": True,
            "pattern": "wss://",
            "description": "LiveKit server URL (must start with wss://)"
        },
        "LIVEKIT_API_KEY": {
            "required": True,
            "pattern": "API",
            "description": "LiveKit API key (must start with API)"
        },
        "LIVEKIT_API_SECRET": {
            "required": True,
            "min_length": 20,
            "description": "LiveKit API secret (should be long string)"
        },
        "GOOGLE_API_KEY": {
            "required": True,
            "pattern": "AIza",
            "description": "Google Gemini API key (usually starts with AIza)"
        },
        "DATABASE_URL": {
            "required": True,
            "pattern": "postgresql",
            "description": "PostgreSQL database URL"
        },
        "REDIS_URL": {
            "required": True,
            "pattern": "redis://",
            "description": "Redis connection URL"
        }
    }
    
    # Check each required variable
    for var_name, config in required_vars.items():
        value = os.getenv(var_name)
        
        if not value:
            if config.get("required"):
                errors.append(f"❌ {var_name}: Missing (REQUIRED)")
            continue
        
        # Check for placeholder values
        placeholder_patterns = [
            "your-", "change-this", "example", "placeholder",
            "your-project", "your-api-key", "your-secret"
        ]
        if any(pattern in value.lower() for pattern in placeholder_patterns):
            errors.append(
                f"❌ {var_name}: Still contains placeholder value!\n"
                f"   Current: {value[:50]}...\n"
                f"   {config.get('description', '')}"
            )
            continue
        
        # Check pattern
        if config.get("pattern") and config["pattern"] not in value:
            warnings.append(
                f"⚠️  {var_name}: Value might be incorrect format\n"
                f"   Should contain: {config['pattern']}\n"
                f"   Current: {value[:50]}..."
            )
            continue
        
        # Check minimum length
        if config.get("min_length") and len(value) < config["min_length"]:
            warnings.append(
                f"⚠️  {var_name}: Value seems too short\n"
                f"   Current length: {len(value)}"
            )
            continue
        
        # Success
        masked_value = value[:10] + "..." + value[-5:] if len(value) > 20 else "***"
        success.append(f"✅ {var_name}: {masked_value}")
    
    # Optional but recommended
    optional_vars = {
        "SECRET_KEY": {
            "check": lambda v: v != "change-this-to-a-random-secret-key-in-production",
            "message": "Should be changed from default"
        }
    }
    
    for var_name, config in optional_vars.items():
        value = os.getenv(var_name)
        if value and not config["check"](value):
            warnings.append(f"⚠️  {var_name}: {config['message']}")
    
    # Print results
    if success:
        print(f"{Colors.GREEN}✅ Valid Configuration:{Colors.END}")
        for msg in success:
            print(f"  {msg}")
        print()
    
    if warnings:
        print(f"{Colors.YELLOW}⚠️  Warnings:{Colors.END}")
        for msg in warnings:
            print(f"  {msg}")
        print()
    
    if errors:
        print(f"{Colors.RED}❌ Errors (MUST FIX):{Colors.END}")
        for msg in errors:
            print(f"  {msg}")
        print()
    
    # Summary
    print(f"{Colors.BLUE}{'='*60}{Colors.END}")
    if errors:
        print(f"{Colors.RED}❌ Configuration has ERRORS - Fix before running!{Colors.END}")
        print(f"\n{Colors.YELLOW}💡 Quick Fix:{Colors.END}")
        print(f"   1. Edit .env file")
        print(f"   2. Replace placeholder values with real credentials")
        print(f"   3. Get credentials from:")
        print(f"      - LiveKit: https://cloud.livekit.io")
        print(f"      - Google: https://aistudio.google.com/app/apikey")
        return False
    elif warnings:
        print(f"{Colors.YELLOW}⚠️  Configuration has WARNINGS - Review suggested{Colors.END}")
        return True
    else:
        print(f"{Colors.GREEN}✅ Configuration looks GOOD!{Colors.END}")
        return True
    
    print(f"{Colors.BLUE}{'='*60}{Colors.END}\n")

if __name__ == "__main__":
    import sys
    success = check_env_file()
    sys.exit(0 if success else 1)
