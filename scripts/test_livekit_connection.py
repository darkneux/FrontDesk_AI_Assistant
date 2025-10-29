#!/usr/bin/env python3
"""
Test script to verify LiveKit connection
"""
import os
import asyncio
from dotenv import load_dotenv
from livekit import api

load_dotenv()


def test_livekit_connection():
    """Test LiveKit API connection"""
    print("🔍 Testing LiveKit Connection...")
    print("-" * 50)
    
    # Get credentials from environment
    url = os.getenv("LIVEKIT_URL")
    api_key = os.getenv("LIVEKIT_API_KEY")
    api_secret = os.getenv("LIVEKIT_API_SECRET")
    
    # Check if credentials are set
    if not url:
        print("❌ LIVEKIT_URL not set in .env")
        return False
    
    if not api_key:
        print("❌ LIVEKIT_API_KEY not set in .env")
        return False
    
    if not api_secret:
        print("❌ LIVEKIT_API_SECRET not set in .env")
        return False
    
    print(f"✅ URL: {url}")
    print(f"✅ API Key: {api_key[:10]}...")
    print(f"✅ API Secret: {'*' * 20}...")
    
    try:
        # Create LiveKit API client
        lk_api = api.LiveKitAPI(url, api_key, api_secret)
        
        # Test by listing rooms (if any exist)
        print("\n📋 Testing API access...")
        rooms = lk_api.list_rooms()
        
        print(f"✅ Connection successful!")
        print(f"📊 Active rooms: {len(rooms)}")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Connection failed: {e}")
        print("\n💡 Tips:")
        print("   - Check if URL starts with 'wss://' (not 'ws://')")
        print("   - Verify API key starts with 'API'")
        print("   - Check if credentials are correct")
        return False


def test_google_api():
    """Test Google Gemini API key"""
    print("\n🔍 Testing Google API Key...")
    print("-" * 50)
    
    api_key = os.getenv("GOOGLE_API_KEY")
    
    if not api_key:
        print("❌ GOOGLE_API_KEY not set in .env")
        return False
    
    print(f"✅ API Key: {api_key[:20]}...")
    
    # Note: Actual API test would require making a request
    # Just check if key exists and has correct format
    if api_key.startswith("AIza"):
        print("✅ API key format looks correct")
        return True
    else:
        print("⚠️  API key format might be incorrect (should start with 'AIza')")
        return True  # Still return True, might be different format


async def test_database():
    """Test database connection"""
    print("\n🔍 Testing Database Connection...")
    print("-" * 50)
    
    try:
        from app.core.database import get_db_session
        from sqlalchemy import text
        
        async with get_db_session() as db:
            result = await db.execute(text("SELECT 1"))
            row = result.scalar()
            
            if row == 1:
                print("✅ Database connection successful!")
                return True
            else:
                print("❌ Database connection failed")
                return False
                
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        print("\n💡 Tips:")
        print("   - Make sure PostgreSQL is running")
        print("   - Check DATABASE_URL in .env")
        print("   - Run: docker-compose up -d postgres")
        return False


async def test_redis():
    """Test Redis connection"""
    print("\n🔍 Testing Redis Connection...")
    print("-" * 50)
    
    try:
        from app.core.cache import get_redis
        
        redis = await get_redis()
        await redis.ping()
        
        print("✅ Redis connection successful!")
        return True
        
    except Exception as e:
        print(f"❌ Redis connection failed: {e}")
        print("\n💡 Tips:")
        print("   - Make sure Redis is running")
        print("   - Check REDIS_URL in .env")
        print("   - Run: docker-compose up -d redis")
        return False


async def main():
    """Run all tests"""
    print("=" * 50)
    print("🧪 FrontDesk AI - Connection Tests")
    print("=" * 50)
    print()
    
    results = {
        "LiveKit": test_livekit_connection(),
        "Google API": test_google_api(),
        "Database": await test_database(),
        "Redis": await test_redis()
    }
    
    print("\n" + "=" * 50)
    print("📊 Test Summary")
    print("=" * 50)
    
    for service, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{service:15} {status}")
    
    all_passed = all(results.values())
    
    print("\n" + "=" * 50)
    if all_passed:
        print("🎉 All tests passed! Ready to run agent.")
    else:
        print("⚠️  Some tests failed. Fix issues before running agent.")
    print("=" * 50)
    
    return all_passed


if __name__ == "__main__":
    success = asyncio.run(main())
    exit(0 if success else 1)
