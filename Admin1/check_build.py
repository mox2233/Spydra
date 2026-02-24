import os
import sys

print(f"🔍 Checking in directory: {os.getcwd()}")

try:
    print("🚀 Attempting to import fast_sniffer C++ module...")
    import fast_sniffer

    print("✅ SUCCESS! Module loaded correctly.")

    print("📋 Available functions:", dir(fast_sniffer))

    if hasattr(fast_sniffer, 'start') and hasattr(fast_sniffer, 'get_batch'):
        print("✅ Functions 'start' and 'get_batch' are present.")
    else:
        print("⚠️ Warning: Module loaded but functions seem missing.")

except ImportError as e:
    print("\n❌ IMPORT ERROR!")
    print(f"Details: {e}")
    print("\n💡 Troubleshooting hints:")
    print("1. Make sure you installed Npcap driver on Windows (with 'WinPcap API-compatible Mode' checked).")
    print("2. Ensure 'wpcap.dll' is in C:\\Windows\\System32.")

except Exception as e:
    print(f"\n❌ UNEXPECTED ERROR: {e}")