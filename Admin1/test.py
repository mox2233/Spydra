import subprocess
import re
from scapy.all import sniff, get_if_list


def get_netadapters():
    """استخدام PowerShell لجلب معلومات الشبكات بشكل"""
    cmd = [
        "powershell",
        "-NoProfile",
        "-ExecutionPolicy", "Bypass",
        "-Command",
        "Get-NetAdapter | Format-List Name,InterfaceDescription,Status,InterfaceGuid"
    ]
    result = subprocess.run(cmd, capture_output=True)
    try:
        return result.stdout.decode("utf-8", errors="ignore")
    except UnicodeDecodeError:
        return result.stdout.decode("utf-16", errors="ignore")


def parse_adapters(raw_text):
    """تحويل النص من PowerShell لقائمة من القواميس"""
    adapters = []
    current = {}
    for line in raw_text.splitlines():
        match = re.match(r"\s*(.+?):\s*(.*)", line)
        if match:
            key, value = match.groups()
            key = key.strip()
            value = value.strip()
            if key == "Name":
                if current:
                    adapters.append(current)
                    current = {}
            current[key] = value
    if current:
        adapters.append(current)
    return adapters


def map_adapters_with_scapy(adapters):
    """ربط PowerShell adapters مع أسماء Scapy/Npcap"""
    scapy_ifaces = get_if_list()
    mapping = []

    for ad in adapters:
        guid = ad.get("InterfaceGuid", "").strip("{}").lower()
        matched_iface = None
        for iface in scapy_ifaces:
            if guid in iface.lower():
                matched_iface = iface
                break
        if matched_iface:
            ad["ScapyIface"] = matched_iface
        else:
            ad["ScapyIface"] = None
        mapping.append(ad)

    return mapping


def choose_adapter(adapters):
    """عرض الاختيارات لليوزر"""
    print("\n🔍 Available Network Adapters:\n")
    for i, ad in enumerate(adapters, 1):
        iface_status = ad.get("Status", "?")
        scapy_iface = ad.get("ScapyIface") or "❌ Not found in Scapy"
        print(f"{i}. {ad.get('Name','?')} ({ad.get('InterfaceDescription','?')}) - "
              f"Status: {iface_status} - Mapped: {scapy_iface}")

    while True:
        try:
            choice = int(input("\n👉 Select adapter number to sniff on: "))
            if 1 <= choice <= len(adapters):
                return adapters[choice - 1]
        except ValueError:
            pass
        print("⚠️ Invalid choice, try again.")


def handle_packet(pkt):
    """عرض ملخص الحزمة المستقبلة"""
    print(f"📦 {pkt.summary()}")


def start_sniffing(scapy_iface, adapter_name):
    """بدء الالتقاط على الكارت المختار"""
    print("=" * 60)
    print(" Real-Time Packet Capture ")
    print("=" * 60)
    print(f"✅ Starting sniff on: {adapter_name} ({scapy_iface})\n")

    try:
        sniff(
            iface=scapy_iface,
            prn=handle_packet,
            store=False
        )
    except Exception as e:
        print(f"❌ Error while sniffing: {e}")


if __name__ == "__main__":
    raw_output = get_netadapters()
    adapters = parse_adapters(raw_output) if raw_output else []

    if not adapters:
        print("❌ No adapters found. Make sure PowerShell + Npcap are available.")
    else:
        mapped = map_adapters_with_scapy(adapters)
        chosen = choose_adapter(mapped)
        if not chosen.get("ScapyIface"):
            print("❌ This adapter could not be mapped to any Scapy interface.")
        else:
            start_sniffing(chosen["ScapyIface"], chosen["Name"])
