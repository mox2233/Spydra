import hashlib
import threading
import sqlite3
import socket
from typing import Dict, Any, Callable, Optional
from flask import Flask, request, jsonify
import multiprocessing
import random
from typing import List
import threads
import psutil
import time
from PyQt5.QtCore import QTimer
from threading import Lock
import logging
from scapy.layers.inet import IP, TCP, UDP, ICMP
from scapy.contrib.igmp import IGMP
from scapy.layers.inet6 import IPv6, ICMPv6EchoRequest, ICMPv6EchoReply
from scapy.layers.l2 import Ether, ARP
from scapy.layers.dns import DNS
from scapy.layers.http import HTTPRequest, HTTPResponse
from scapy.packet import Raw
import queue
from collections import deque
from database import get_devices
from PyQt5.QtCore import QObject, pyqtSignal
from database import DatabaseManager as BaseDatabaseManager
import traceback
import subprocess
import re
from ai import AIAttackDetector

try:
    from scapy.all import (
        Ether, IP, IPv6, ARP, TCP, UDP, ICMP,
        sniff, get_if_list
    )
except Exception as _scapy_err:
    Ether = IP = IPv6 = ARP = TCP = UDP = ICMP = None
    sniff = None
    def get_if_list(): return []
    print(f"⚠️ Scapy import warning: {_scapy_err}")
import base64
import sys
import logging
from threading import Lock
from datetime import datetime
from typing import List, Dict, Optional, Callable
import re
KNOWN_PROTOCOLS = {"TCP", "UDP", "ICMP", "ARP", "DNS", "HTTP", "HTTPS", "SSH"}
class LogsTabController(logging.Handler):
    def __init__(self, level=logging.INFO, max_logs=300):
        super().__init__(level)
        self._logs: List[Dict] = []
        self._lock = Lock()
        self._max_logs = max_logs

        logging.basicConfig(
            level=level,
            format="%(asctime)s [%(levelname)s] %(message)s",
            handlers=[]
        )
        logging.getLogger().addHandler(self)

    def emit(self, record: logging.LogRecord):
        event = {
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "status": self._map_status(record.levelno),
            "action": record.funcName,
            "details": record.getMessage(),
        }
        with self._lock:
            self._logs.append(event)
            if len(self._logs) > self._max_logs:
                self._logs.pop(0)

    def _map_status(self, level: int) -> str:
        if level >= logging.ERROR:
            return "error"
        elif level >= logging.WARNING:
            return "warning"
        else:
            return "info"

    def get_logs(self, limit: int = 200) -> List[Dict]:
        with self._lock:
            return self._logs[-limit:]

    def clear_logs(self):
        with self._lock:
            self._logs.clear()


def is_port_available(port: int) -> bool:
    """Check if port is available before starting the server"""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind(('127.0.0.1', port))
            return True
    except socket.error:
        return False


class IPAnonymizer:
    """ Hide and process IP addresses"""

    @staticmethod
    def anonymize(ip: str) -> str:
        if not ip or not isinstance(ip, str):
            return "unknown"
        return hashlib.sha256(ip.encode("utf-8")).hexdigest()[:8]


class ProtocolNormalizer:
    """ Standardize protocol names"""

    @staticmethod
    def normalize(proto: str) -> str:
        if not proto:
            return "TCP"
        proto = proto.upper()
        if proto in ("TCP", "UDP", "ICMP", "HTTP", "HTTPS", "DNS"):
            return proto
        return "OTHER"

class FlowProcessor:
    """ Process flow data"""

    def __init__(self):
        self.ip_anonymizer = IPAnonymizer()
        self.proto_normalizer = ProtocolNormalizer()

    def process(self, raw_flow: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "src_ip": self.ip_anonymizer.anonymize(str(raw_flow.get("src_ip", ""))),
            "dst_ip": self.ip_anonymizer.anonymize(str(raw_flow.get("dst_ip", ""))),
            "protocol": self.proto_normalizer.normalize(raw_flow.get("protocol", "")),
            "src_port": int(raw_flow.get("src_port", 0)) or 0,
            "dst_port": int(raw_flow.get("dst_port", 0)) or 0,
            "packet_count": int(raw_flow.get("packet_count", 0)) or 0,
        }


class DatabaseManager(BaseDatabaseManager):
     """️ Wrapper للنسخة الأساسية من DatabaseManager (database.py)"""

     def __init__(self, db_path: str = "network_data.db"):
         super().__init__(db_path)


import psutil, time, socket
from collections import deque
import time
import subprocess
import platform
import psutil



class SystemNetworkInsights:
    def __init__(self):
        self.initial_counters = psutil.net_io_counters()
        self.last_counters = self.initial_counters
        self.last_time = time.time()
        self.process = psutil.Process()

        psutil.cpu_percent(interval=None)
        self.process.cpu_percent(interval=None)

        self._cached_latency = 0.0
        self._last_ping_time = 0.0

    def get_realtime_traffic(self):
        counters = psutil.net_io_counters()
        now = time.time()
        elapsed = max(now - self.last_time, 1e-5)

        sent_rate = (counters.bytes_sent - self.last_counters.bytes_sent) / elapsed
        recv_rate = (counters.bytes_recv - self.last_counters.bytes_recv) / elapsed

        self.last_counters = counters
        self.last_time = now

        return {
            "timestamp": now,
            "upload_bps": round(sent_rate, 2),
            "download_bps": round(recv_rate, 2)
        }

    def get_volume_info(self):
        counters = psutil.net_io_counters()
        session_sent = counters.bytes_sent - self.initial_counters.bytes_sent
        session_recv = counters.bytes_recv - self.initial_counters.bytes_recv

        return {
            "total_sent_mb": round(session_sent / (1024 * 1024), 2),
            "total_recv_mb": round(session_recv / (1024 * 1024), 2)
        }

    def get_network_interfaces(self):
        interfaces = psutil.net_if_addrs()
        stats = psutil.net_if_stats()
        result = []

        for name, addrs in interfaces.items():
            ip = next((a.address for a in addrs if a.family == 2), "N/A")
            result.append({
                "name": name,
                "ip": ip,
                "is_up": stats[name].isup if name in stats else False
            })
        return result

    def get_latency(self, host="8.8.8.8"):
        now = time.time()
        if now - self._last_ping_time < 10:
            return {"latency_ms": self._cached_latency}

        self._last_ping_time = now
        param = "-n" if platform.system().lower() == "windows" else "-c"
        timeout_param = "-w" if platform.system().lower() == "windows" else "-W"
        timeout_val = "1000" if platform.system().lower() == "windows" else "1"

        try:
            result = subprocess.run(
                ["ping", param, "1", timeout_param, timeout_val, host],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                timeout=1.5
            )
            if result.returncode == 0:
                output = result.stdout.decode(errors="ignore")
                for token in output.split():
                    if "ms" in token:
                        try:
                            self._cached_latency = float(token.replace("ms", "").replace("=", ""))
                            break
                        except ValueError:
                            pass
        except Exception:
            pass

        return {"latency_ms": round(self._cached_latency, 1)}

    def get_system_usage(self):
        cpu_percent = psutil.cpu_percent(interval=None)
        mem = psutil.virtual_memory()
        return {
            "cpu_percent": round(cpu_percent, 1),
            "mem_used_mb": round(mem.used / (1024 * 1024), 1),
            "mem_total_mb": round(mem.total / (1024 * 1024), 1)
        }

    def get_app_performance(self):
        try:
            cpu_usage = self.process.cpu_percent(interval=None)
            mem_usage = self.process.memory_info().rss / (1024 * 1024)
            threads = self.process.num_threads()
            latency_info = self.get_latency()

            return {
                "app_cpu": round(cpu_usage, 1),
                "app_memory": round(mem_usage, 1),
                "threads": threads,
                "latency_ms": latency_info.get("latency_ms", 0)
            }
        except Exception:
            return {
                "app_cpu": 0.0,
                "app_memory": 0.0,
                "threads": 0,
                "latency_ms": 0
            }

    def get_all_metrics(self):
        return {
            "timestamp": time.time(),
            "traffic": self.get_realtime_traffic(),
            "volume": self.get_volume_info(),
            "latency": self.get_latency(),
            "system_usage": self.get_system_usage(),
            "app_performance": self.get_app_performance(),
            "interfaces": self.get_network_interfaces()
        }
#core.py
class NetworkMonitor(QObject):
    """
    NetworkMonitor: captures packets and processes them in a background worker.

    Usage:
        monitor = NetworkMonitor()
        monitor.start_sniffer_real(...)
        ...
        monitor.stop_sniffer()
    """
    new_flow_processed = pyqtSignal(object)

    def __init__(self, max_flows: int = 1000, queue_size: int = 10000):
        """
        :param max_flows: how many recent flows to keep in memory
        :param queue_size: max queued raw packets to buffer between sniffer and processor
        """
        super().__init__()

        # Basic configs
        self._max_flows = max_flows
        self._pkt_queue: "queue.Queue" = queue.Queue(maxsize=max(100, queue_size))

        self._live_flows = deque(maxlen=self._max_flows)
        self._live_flows_lock = threading.Lock()

        self._total_bytes = 0
        self._total_bytes_lock = threading.Lock()

        self._proto_stats: Dict[str, int] = {}
        self._proto_stats_lock = threading.Lock()

        self._talkers: Dict[str, int] = {}
        self._talkers_lock = threading.Lock()
        self._dropped_packets_count: int = 0

        self._sniffer_thread: Optional[threading.Thread] = None
        self._processor_thread: Optional[threading.Thread] = None
        self._stop_event = threading.Event()
        self._running = False

        self._mode: str = "local"
        self._agent_id: Optional[int] = None


    def get_interfaces(self) -> List[str]:
        try:
            cmd = [
                "powershell",
                "-NoProfile",
                "-ExecutionPolicy", "Bypass",
                "-Command",
                "Get-NetAdapter | Format-List Name,InterfaceDescription,InterfaceGuid"
            ]
            result = subprocess.run(cmd, capture_output=True, text=True)
            output = result.stdout

            adapters = []
            current = {}
            for line in output.splitlines():
                match = re.match(r"\s*(.+?):\s*(.*)", line)
                if match:
                    key, value = match.groups()
                    key = str(key).strip()
                    value = str(value).strip()
                    if key == "Name":
                        if current:
                            adapters.append(current)
                            current = {}
                    current[key] = value
            if current:
                adapters.append(current)

            scapy_ifaces = get_if_list()
            mapped = []
            for ad in adapters:
                guid = str(ad.get("InterfaceGuid", "")).strip("{}").lower()
                ad["ScapyIface"] = ""
                for iface in scapy_ifaces:
                    if guid in str(iface).lower():
                        ad["ScapyIface"] = str(iface)
                        break
                mapped.append(ad)

            self._iface_mapping = {str(ad["Name"]): str(ad["ScapyIface"]) for ad in mapped if ad.get("ScapyIface")}
            return list(self._iface_mapping.keys())

        except Exception as e:
            print(f"❌ Error fetching interfaces: {e}")
            return []

    def _update_statistics_batch(self, flows: List[Dict[str, Any]]):
        if not flows:
            return

        local_bytes = 0
        local_protos = {}
        local_talkers = {}

        for f in flows:
            if not f:
                continue

            packet_len = f.get("len", 0)
            local_bytes += packet_len

            proto = f.get("proto", "OTHER")
            local_protos[proto] = local_protos.get(proto, 0) + 1

            src = f.get("src", "N/A")
            if src and src != "N/A":
                local_talkers[src] = local_talkers.get(src, 0) + packet_len

        with self._total_bytes_lock:
            self._total_bytes += local_bytes

        with self._proto_stats_lock:
            for k, v in local_protos.items():
                self._proto_stats[k] = self._proto_stats.get(k, 0) + v

        with self._talkers_lock:
            for k, v in local_talkers.items():
                self._talkers[k] = self._talkers.get(k, 0) + v

        self._last_update = time.time()
    def _handle_packet_processing_error(self, error: Exception, pkt=None):
        """
        التعامل مع الأخطاء غير المتوقعة أثناء معالجة الحزم.
        الهدف: منع توقف الخيط وتسجيل تفاصيل الخطأ.

        Args:
            error (Exception): الاستثناء الذي حصل
            pkt (object, optional): الحزمة التي كانت تُعالج (لو متاحة)
        """
        print("❌ Packet processing error:", str(error))
        traceback.print_exc()

        if pkt is not None:
            try:

                if hasattr(pkt, "show"):
                    print("🔎 Faulty packet details:")
                    pkt.show()
                else:
                    print(f"Faulty packet (raw): {pkt}")
            except Exception as ex:
                print(f" Could not display packet details: {ex}")

    def start_sniffer_real(
            self,
            iface: str,
            mode: str = "local",
            bpf_filter: str = "",
            packet_callback: Optional[Callable[[Dict[str, Any]], None]] = None,
            callback: Optional[Callable[[Dict[str, Any]], None]] = None,
            error_callback: Optional[Callable[[str], None]] = None,
            can_capture_remote: Optional[Callable[[], bool]] = None,
            queue_maxsize: Optional[int] = None,
    ) -> bool:
        if packet_callback is None and callback is not None:
            packet_callback = callback

        self._mode = mode

        if getattr(self, "_running", False):
            return True

        try:
            if mode == "local":
                if 'sniff' not in globals() and 'sniff' not in locals():
                    if error_callback:
                        error_callback("Scapy is not installed or imported.")
                    return False

                self._debug_captured = 0
                self._debug_processed = 0
                self._stop_event.clear()

                def _processor_loop():
                    batch_buffer = []
                    last_emit_time = time.time()
                    while not self._stop_event.is_set():
                        try:
                            for _ in range(300):
                                try:
                                    raw_item = self._pkt_queue.get_nowait()
                                except queue.Empty:
                                    break

                                pkt = None
                                if isinstance(raw_item, dict):
                                    try:
                                        pkt = Ether(raw_item.get('raw', b''))
                                        pkt.time = raw_item.get('ts', time.time())
                                        pkt.sniffed_on = iface
                                    except Exception:
                                        self._pkt_queue.task_done()
                                        continue
                                else:
                                    pkt = raw_item

                                flow = self._pkt_to_flow(pkt, iface)

                                if flow:
                                    self._debug_processed += 1
                                    batch_buffer.append(flow)
                                    if callable(packet_callback):
                                        try:
                                            packet_callback(flow)
                                        except Exception:
                                            pass
                                self._pkt_queue.task_done()

                            current_time = time.time()
                            if (current_time - last_emit_time >= 0.5) or (len(batch_buffer) >= 2000):
                                if batch_buffer:
                                    self._update_statistics_batch(batch_buffer)
                                    with self._live_flows_lock:
                                        self._live_flows.extend(batch_buffer)
                                    self.new_flow_processed.emit(batch_buffer)
                                    batch_buffer = []
                                    last_emit_time = current_time

                            if not batch_buffer:
                                time.sleep(0.01)

                        except Exception as e:
                            self._handle_packet_processing_error(e, None)

                self._processor_thread = threading.Thread(target=_processor_loop, name=f"Processor-{iface}", daemon=True)
                self._processor_thread.start()

                using_fast_sniffer = False
                try:
                    import fast_sniffer
                    if not getattr(self, "_iface_mapping", None):
                        self.get_interfaces()

                    real_iface = self._iface_mapping.get(iface, iface) if hasattr(self, "_iface_mapping") else iface

                    if fast_sniffer.start(real_iface):
                        using_fast_sniffer = True

                        def _fast_reader_loop():
                            try:
                                while not self._stop_event.is_set():
                                    batch = fast_sniffer.get_batch()
                                    if not batch:
                                        time.sleep(0.005)
                                        continue
                                    for item in batch:
                                        try:
                                            self._pkt_queue.put_nowait(item)
                                            self._debug_captured += 1
                                        except queue.Full:
                                            self._dropped_packets_count += 1
                            finally:
                                fast_sniffer.stop()

                        self._sniffer_thread = threading.Thread(target=_fast_reader_loop, name="Cpp-Sniffer", daemon=True)
                        self._sniffer_thread.start()

                except Exception:
                    pass

                if not using_fast_sniffer:
                    def _scapy_sniffer_loop():
                        try:
                            real_iface_scapy = self._iface_mapping.get(iface, iface) if hasattr(self, "_iface_mapping") else iface
                            sniff(
                                iface=real_iface_scapy,
                                filter=bpf_filter,
                                prn=lambda x: self._pkt_queue.put_nowait(x) if not self._pkt_queue.full() else None,
                                store=False,
                                stop_filter=lambda _: self._stop_event.is_set()
                            )
                        except Exception as e:
                            if error_callback:
                                error_callback(str(e))
                        finally:
                            self._stop_event.set()

                    self._sniffer_thread = threading.Thread(target=_scapy_sniffer_loop, name="Scapy-Sniffer", daemon=True)
                    self._sniffer_thread.start()

                self._running = True

                def _diagnose_and_warn():
                    time.sleep(3)

                threading.Thread(target=_diagnose_and_warn, daemon=True).start()

                return True

            elif mode == "remote":
                if getattr(self, "_agent_id", None) is None:
                    if error_callback:
                        error_callback("Agent ID not set.")
                    return False

                self._stop_event.clear()

                ok = self._send_remote_command(
                    agent_id=self._agent_id,
                    command="start_capture",
                    params={"iface": iface, "filter": bpf_filter}
                )

                if not ok:
                    if error_callback:
                        error_callback("Failed to send start command.")
                    return False

                self._running = True
                return True

            else:
                if error_callback:
                    error_callback(f"Unknown sniffer mode: {mode}")
                return False

        except Exception as e:
            if error_callback:
                error_callback(str(e))
            return False

    def _send_remote_command(self, agent_id: int, command: str, params: dict) -> bool:
        import json
        import requests
        import traceback
        import time

        try:
            url = "http://127.0.0.1:5000/api/commands/new"
            payload = {
                "agent_id": agent_id,
                "command_type": command,
                "parameters": json.dumps(params),
                "source_user": "NetworkMonitor",
                "timestamp": time.time()
            }

            print(f"📝 [REMOTE LOG] Sending command '{command}' to Agent {agent_id} via {url}")

            resp = requests.post(url, json=payload, timeout=5)

            if resp.status_code in (200, 201):
                print(f"✅ [REMOTE LOG] Command '{command}' successfully queued for Agent {agent_id}.")
                return True

            print(f"❌ [REMOTE LOG] Failed to queue command. Server returned HTTP {resp.status_code}: {resp.text}")
            return False

        except requests.exceptions.Timeout:
            print(f"⏱️ [REMOTE LOG] Timeout Error! Could not reach API at {url} within 5 seconds.")
            return False

        except requests.exceptions.ConnectionError:
            print("🔌 [REMOTE LOG] Connection Error! Is the Flask server currently running on 127.0.0.1:5000?")
            return False

        except Exception as e:
            print(f"💥 [REMOTE LOG] Unexpected error in _send_remote_command: {e}")
            traceback.print_exc()
            return False

    def _remote_fetch_loop(self, packet_callback):
        while not self._stop_event.is_set():
            try:
                url = f"http://{SERVER_IP}:{SERVER_PORT}/api/connections?agent_id={self._agent_id}"
                resp = requests.get(url, timeout=5)
                if resp.status_code == 200:
                    flows = resp.json()
                    for flow in flows:
                        with self._live_flows_lock:
                            self._live_flows.append(flow)

                        proto = flow.get("protocol", "OTHER")
                        with self._proto_stats_lock:
                            self._proto_stats[proto] = self._proto_stats.get(proto, 0) + 1

                        src = flow.get("src_ip", "")
                        with self._talkers_lock:
                            self._talkers[src] = self._talkers.get(src, 0) + flow.get("packet_count", 0)

                        if callable(packet_callback):
                            packet_callback(flow)
            except Exception as e:
                print(f"❌ Remote fetch loop error: {e}")
            time.sleep(2)

    def set_agent(self, agent_id: int):
        self._agent_id = agent_id

    def start_sniffer(self, *args, **kwargs):
        if kwargs.get("mode") == "remote" and getattr(self, "_agent_id", None) is None:
            raise ValueError("agent_id must be set before starting remote capture")
        return self.start_sniffer_real(*args, **kwargs)

    def stop_sniffer(self, wait_timeout: float = 2.0) -> None:
        if not getattr(self, "_running", False):
            return

        if getattr(self, "_mode", "local") == "remote" and getattr(self, "_agent_id", None) is not None:
            try:
                self._send_remote_command(
                    agent_id=self._agent_id,
                    command="stop_capture",
                    params={}
                )
            except Exception as e:
                print(f"Warning: Failed to send remote stop_capture command: {e}")

        self._stop_event.set()

        if getattr(self, "_sniffer_thread", None) is not None and self._sniffer_thread.is_alive():
            self._sniffer_thread.join(timeout=wait_timeout)
            if self._sniffer_thread.is_alive():
                print(f"Warning: Sniffer thread did not terminate within {wait_timeout}s.")
            self._sniffer_thread = None

        if getattr(self, "_processor_thread", None) is not None and self._processor_thread.is_alive():
            try:
                self._pkt_queue.put_nowait(None)
            except Exception:
                pass

            self._processor_thread.join(timeout=wait_timeout)
            self._processor_thread = None

        self._running = False
        self._stop_event.clear()

        while not self._pkt_queue.empty():
            try:
                self._pkt_queue.get_nowait()
                self._pkt_queue.task_done()
            except Exception:
                break
    # -------------------------
    # Packet -> normalized flow
    # -------------------------
    def _pkt_to_flow(self, pkt, iface_hint: str) -> Optional[Dict[str, Any]]:
        try:
            timestamp = getattr(pkt, 'time', time.time())
            packet_len = len(pkt)

            common_ports = {
                80: "HTTP", 443: "HTTPS", 22: "SSH", 53: "DNS",
                67: "DHCP", 68: "DHCP", 21: "FTP", 23: "Telnet",
                25: "SMTP", 110: "POP3", 143: "IMAP", 3389: "RDP"
            }

            flow = {
                "timestamp": timestamp,
                "len": packet_len,
                "interface": getattr(pkt, "sniffed_on", None) or iface_hint,
                "src_mac": "N/A",
                "dst_mac": "N/A",
                "src": "N/A",
                "dst": "N/A",
                "proto": "OTHER",
                "protocol": "OTHER",
                "src_port": 0,
                "dst_port": 0,
                "flags": 0,
                "ttl": "N/A",
                "window": "N/A",
                "type": "Data",
                "raw": bytes(pkt)[:200]
            }

            if Ether in pkt:
                eth = pkt[Ether]
                flow["src_mac"] = eth.src
                flow["dst_mac"] = eth.dst

            ip_layer = pkt.getlayer(IP)
            if ip_layer:
                flow["src"] = ip_layer.src
                flow["dst"] = ip_layer.dst
                flow["ttl"] = ip_layer.ttl

                tcp_layer = pkt.getlayer(TCP)
                if tcp_layer:
                    flow["proto"] = "TCP"
                    flow["protocol"] = "TCP"
                    flow["src_port"] = tcp_layer.sport
                    flow["dst_port"] = tcp_layer.dport
                    flow["flags"] = int(tcp_layer.flags)
                    flow["window"] = tcp_layer.window

                    if tcp_layer.flags.S:
                        flow["type"] = "SYN"
                    elif tcp_layer.flags.F:
                        flow["type"] = "FIN"
                    elif tcp_layer.flags.R:
                        flow["type"] = "RST"
                    elif tcp_layer.flags.A and len(tcp_layer.payload) == 0:
                        flow["type"] = "ACK"

                    if tcp_layer.sport in common_ports:
                        flow["protocol"] = common_ports[tcp_layer.sport]
                    elif tcp_layer.dport in common_ports:
                        flow["protocol"] = common_ports[tcp_layer.dport]

                else:
                    udp_layer = pkt.getlayer(UDP)
                    if udp_layer:
                        flow["proto"] = "UDP"
                        flow["protocol"] = "UDP"
                        flow["src_port"] = udp_layer.sport
                        flow["dst_port"] = udp_layer.dport

                        if udp_layer.sport in common_ports:
                            flow["protocol"] = common_ports[udp_layer.sport]
                        elif udp_layer.dport in common_ports:
                            flow["protocol"] = common_ports[udp_layer.dport]

                    else:
                        if pkt.haslayer(ICMP):
                            flow["proto"] = "ICMP"
                            flow["protocol"] = "ICMP"
                            flow["type"] = "Control"

            elif IPv6 in pkt:
                ip6 = pkt[IPv6]
                flow["src"] = ip6.src
                flow["dst"] = ip6.dst
                flow["proto"] = "IPv6"
                flow["protocol"] = "IPv6"

            elif ARP in pkt:
                arp = pkt[ARP]
                flow["proto"] = "ARP"
                flow["protocol"] = "ARP"
                flow["src"] = arp.psrc
                flow["dst"] = arp.pdst
                flow["type"] = "Control"

            return flow

        except Exception:
            return None

    def inject_remote_flows(self, flows: list, agent_ip: str):
        try:
            if not flows:
                return

            if not hasattr(self, "_debug_captured"): self._debug_captured = 0
            if not hasattr(self, "_debug_processed"): self._debug_processed = 0

            common_ports = {
                80: "HTTP", 443: "HTTPS", 22: "SSH", 53: "DNS",
                67: "DHCP", 68: "DHCP", 21: "FTP", 23: "Telnet",
                25: "SMTP", 110: "POP3", 143: "IMAP", 3389: "RDP"
            }

            valid_flows = []
            for flow in flows:
                if isinstance(flow, dict):
                    flow["interface"] = f"Remote ({agent_ip})"
                    flow["is_remote"] = True
                    flow["len"] = flow.get("byte_count", 0)
                    flow["src"] = flow.get("src_ip", "N/A")
                    flow["dst"] = flow.get("dst_ip", "N/A")
                    flow["proto"] = flow.get("protocol", "OTHER")
                    flow["raw"] = flow.get("raw", "")

                    src_port = flow.get("src_port", 0)
                    dst_port = flow.get("dst_port", 0)

                    if src_port in common_ports:
                        flow["proto"] = common_ports[src_port]
                        flow["protocol"] = common_ports[src_port]
                    elif dst_port in common_ports:
                        flow["proto"] = common_ports[dst_port]
                        flow["protocol"] = common_ports[dst_port]

                    valid_flows.append(flow)

            try:
                self._update_statistics_batch(valid_flows)
            except Exception as e:
                print(f"⚠️ [STATS ERROR] {e}")

            with self._live_flows_lock:
                self._live_flows.extend(valid_flows)

            self.new_flow_processed.emit(valid_flows)
            self._debug_captured += len(valid_flows)
            print(f"🚀 [INJECT SUCCESS] {len(valid_flows)} flows added to UI buffer from {agent_ip}")

        except Exception as e:
            import traceback
            print(f"❌ [INJECT CRITICAL ERROR] {e}")
            traceback.print_exc()
    def _normalize_protocol_type(self, protocol_type: int) -> str:
        """
        توحيد أسماء أنواع البروتوكولات بناءً على أرقام الإيثريت.

        :param protocol_type: رقم نوع البروتوكول من الطبقة الإيثيرنت
        :return: اسم بروتوكول موحد
        """
        eth_types = {
            0x0800: "IP",
            0x86DD: "IPv6",
            0x0806: "ARP",
            0x88CC: "LLDP",
            0x8100: "VLAN",
        }
        return eth_types.get(protocol_type, f"ETH-{protocol_type:04X}")

    def get_recent_flows(self, limit: int = 20, bpf_filter: str = "") -> List[Dict[str, Any]]:
        with self._live_flows_lock:
            if not bpf_filter:
                return list(self._live_flows)[-limit:] if len(self._live_flows) > 0 else []

            filter_parts = bpf_filter.upper().split()
            target_proto = None

            for part in filter_parts:
                clean_part = part.replace(":", "").replace(".", "")
                if clean_part in KNOWN_PROTOCOLS:
                    target_proto = clean_part
                    break

            filtered_flows = []

            for flow in reversed(self._live_flows):
                if not isinstance(flow, dict):
                    continue

                if target_proto:
                    if flow.get("proto", "UNKNOWN").upper() != target_proto:
                        continue

                filtered_flows.append(flow)
                if len(filtered_flows) >= limit:
                    break

            return filtered_flows[::-1]

    def get_traffic_rate(self) -> int:
        """
        🔹 إرجاع معدل الترافيك الحالي (Bytes per second) منذ بداية الالتقاط.

        - يتم تحديث self._total_bytes أثناء المعالجة.
        - self._start_time تُحدد عند بدء الالتقاط لأول مرة.
        """
        if not hasattr(self, "_start_time"):
            # تعيين وقت البدء لأول مرة
            self._start_time = time.time()

        with self._total_bytes_lock:
            total_bytes = self._total_bytes

        elapsed = max(1.0, time.time() - self._start_time)
        rate_bps = int(total_bytes / elapsed)
        return rate_bps

    def get_protocol_distribution(self) -> Dict[str, int]:
        """
        🔹 إرجاع توزيع البروتوكولات المستخدمة (TCP/UDP/ICMP/...).
        """
        with self._proto_stats_lock:
            return dict(self._proto_stats)

    def get_top_talkers(self, limit: int = 10) -> List[Dict[str, Any]]:
        """
        🔹 إرجاع قائمة أعلى المضيفين (IPs) من حيث حجم البيانات المرسلة.
        """
        with self._talkers_lock:
            sorted_talkers = sorted(self._talkers.items(), key=lambda x: x[1], reverse=True)

        return [
            {"ip": ip, "bytes": bytes_, "rank": i + 1}
            for i, (ip, bytes_) in enumerate(sorted_talkers[:limit])
        ]

    def clear_stats(self):
        """
        🔹 تصفير جميع الإحصائيات والعدادات لتبدأ من جديد.
        """
        with self._live_flows_lock:
            self._live_flows.clear()

        with self._total_bytes_lock:
            self._total_bytes = 0

        with self._proto_stats_lock:
            self._proto_stats.clear()

        with self._talkers_lock:
            self._talkers.clear()

        # إعادة تعيين وقت البدء
        self._start_time = time.time()

        print("🧹 Network statistics have been reset.")

    def debug_live_flows(self):
        """
        🔹 أداة تشخيصية لعرض عدد الحزم المخزنة في الذاكرة في الوقت الفعلي.
        """
        import threading, time

        def _debug_loop():
            while True:
                with self._live_flows_lock:
                    count = len(self._live_flows)
                print(f"///////📡 [DEBUG] Current live_flows stored: {count}")
                time.sleep(1)

        threading.Thread(target=_debug_loop, daemon=True).start()



    def is_running(self) -> bool:
        """
        🔹 التحقق مما إذا كان الالتقاط قيد التشغيل حاليًا.
        """
        return self._running

    def pending_queue_size(self) -> int:
        """
        🔹 عدد الحزم غير المعالجة بعد في الـ queue.
        """
        return self._pkt_queue.qsize()

    def get_traffic_rate_data(self) -> dict:
        import time
        try:
            rate_bps = self.get_traffic_rate()
            return {
                "rate_bps": rate_bps,
                "timestamp": time.strftime("%H:%M:%S")
            }
        except Exception:
            import time
            return {"rate_bps": 0, "timestamp": time.strftime("%H:%M:%S")}

    def get_protocol_distribution_data(self) -> dict:
        try:
            proto_stats = self.get_protocol_distribution()
            if isinstance(proto_stats, list):
                proto_stats = {
                    p["protocol"]: p["count"]
                    for p in proto_stats
                    if isinstance(p, dict) and "protocol" in p
                }
            return proto_stats
        except Exception:
            return {}

    def get_top_talkers_data(self, limit: int = 10) -> list:
        try:
            return self.get_top_talkers(limit=limit)
        except Exception:
            return []
    def _fetch_remote_metric(self, metric_type: str, params: dict = None):
        """
        🔹 جلب بيانات من الوكيل (Agent) إذا كنا في وضع Remote
        :param metric_type: اسم المقياس المطلوب (traffic_rate / protocol_distribution / top_talkers)
        :param params: بارامترات إضافية
        """
        if self._agent_id is None:
            return {}

        try:
            params = params or {}
            url = f"http://{SERVER_IP}:{SERVER_PORT}/api/monitor/{metric_type}"
            params["agent_id"] = self._agent_id
            resp = requests.get(url, params=params, timeout=3)
            if resp.status_code == 200:
                return resp.json()
            else:
                print(f"⚠️ Remote metric fetch failed ({metric_type}): HTTP {resp.status_code}")
        except Exception as e:
            print(f"❌ Remote metric fetch error [{metric_type}]: {e}")

        return {}




from typing import Any, Dict, List
import threading
import time
from PyQt5.QtCore import pyqtSlot

from PyQt5.QtCore import QObject, pyqtSlot, Qt
from typing import Any, Dict, List
import threading
import time

class FlowDataMediator(QObject):
    def __init__(self, monitor_instance: Any):
        super().__init__()
        if not hasattr(monitor_instance, 'get_recent_flows'):
            raise AttributeError("monitor_instance must have get_recent_flows().")
        if not hasattr(monitor_instance, 'new_flow_processed'):
            raise AttributeError("monitor_instance must have new_flow_processed signal.")

        self._monitor = monitor_instance
        self._running = False
        self._diagnostic_thread = None
        self._ai_detector = None

        self._monitor.new_flow_processed.connect(self._on_new_flow, Qt.DirectConnection)

    def set_ai_detector(self, ai_detector: Any):
        self._ai_detector = ai_detector
        print("✅ [Mediator] Linked with AI Engine")

        required_methods = ['process_flow', 'start', 'stop']
        for method in required_methods:
            if not hasattr(ai_detector, method):
                print(f"⚠️ [Mediator] Warning: AI Engine missing method {method}()")

    @pyqtSlot(object)
    def _on_new_flow(self, flow_data):
        if self._ai_detector is not None:
            running = getattr(self._ai_detector, 'running', False)
            if running:
                try:
                    if hasattr(self._ai_detector, 'process_flow'):
                        self._ai_detector.process_flow(flow_data)
                except Exception as e:
                    print(f"❌ [Mediator] Error processing flow data: {e}")

    def get_recent_flows(self, limit: int = 20, bpf_filter: str = "") -> List[Dict[str, Any]]:
        return self._monitor.get_recent_flows(limit=limit, bpf_filter=bpf_filter)

    def get_flow_count(self) -> int:
        try:
            flows = self._monitor.get_recent_flows(limit=999999)
            return len(flows)
        except Exception as e:
            print(f"❌ Error getting flow count: {e}")
            return -1

    def _diagnostic_loop(self):
        while self._running:
            count = self.get_flow_count()
            if count > 0:
                print(f"✅ [Flow Mediator] Buffered flows: {count}")
            elif count == 0:
                print("⏳ [Flow Mediator] No flows buffered.")
            elif count == -1:
                print("⚠️ [Flow Mediator] Failed to read flows.")

            if self._ai_detector is not None:
                stats = getattr(self._ai_detector, 'get_current_stats', lambda: {})()
                total_flows = stats.get('total_flows', 0)
                total_attacks = stats.get('total_attacks', 0)
                status = "Active" if getattr(self._ai_detector, 'running', False) else "Inactive"
                print(f"🧠 [AI Status] {status} | Analyzed: {total_flows} | Attacks: {total_attacks}")

            time.sleep(3)

    def start_diagnostic(self):
        if not self._running:
            self._running = True
            self._diagnostic_thread = threading.Thread(target=self._diagnostic_loop, daemon=True)
            self._diagnostic_thread.start()
            print("🚀 Mediator diagnostic started.")

    def stop_diagnostic(self):
        if self._running:
            self._running = False
            if self._diagnostic_thread and self._diagnostic_thread.is_alive():
                self._diagnostic_thread.join(timeout=1)
            print("🛑 Mediator diagnostic stopped.")

    def start_ai_analysis(self):
        if self._ai_detector is not None:
            if hasattr(self._ai_detector, 'start'):
                self._ai_detector.start()
                print("🤖 AI Analysis Started")
                return True
            else:
                print("❌ Error: AI Engine missing start()")
        else:
            print("⚠️ Warning: AI Engine not linked")
        return False

    def stop_ai_analysis(self):
        if self._ai_detector is not None and hasattr(self._ai_detector, 'stop'):
            self._ai_detector.stop()
            print("🛑 AI Analysis Stopped")
            return True
        return False
# core.py

class MonitoredDevicesBackend(QObject):
    """Backend logic for Monitored Devices tab"""

    devices_updated = pyqtSignal(list)
    agents_updated = pyqtSignal(list)
    policy_saved = pyqtSignal()
    policy_tested = pyqtSignal(str)
    command_sent = pyqtSignal(str, str, str)
    active_agents_updated = pyqtSignal(list)
    def __init__(self):
        super().__init__()
        self.devices = []
        self.agents = []
        self.command_history = []

        # Current mode (self, all, target)
        self.mode = "self"

    # ==========================
    # Devices
    # ==========================
    def fetch_devices(self):
        """Fetch devices depending on mode"""
        if self.mode == "self":
            hostname = socket.gethostname()
            ip = socket.gethostbyname(hostname)
            self.devices = [
                {
                    "id": 1,
                    "name": hostname,
                    "ip": ip,
                    "mac": "LOCAL-MAC-ADDR",
                    "last_seen": "Now",
                    "status": "Online"
                }
            ]
        else:
            # No external devices until agents are connected
            self.devices = []
            print("[INFO] No devices are connected yet. Please connect agents to the server.")
        self.devices_updated.emit(self.devices)

    def fetch_active_agents(self):
        """Fetch currently active agents from the server"""

        def task():
            try:
                import requests
                url = f"{self.base_url}/api/agents/active"
                resp = requests.get(url, timeout=5)
                resp.raise_for_status()
                data = resp.json()

                normalized = []
                for agent in data:
                    normalized.append({
                        "id": agent.get("id"),
                        "name": agent.get("hostname", "Unknown"),
                        "ip": agent.get("ip", "Unknown"),
                        "os": agent.get("os", "Unknown"),
                        "status": agent.get("status", "Offline"),
                        "last_seen": agent.get("last_seen")
                    })

                self.active_agents_updated.emit(normalized)
            except Exception as e:
                print(f"❌ Error fetching active agents: {e}")

        import threading
        threading.Thread(target=task, daemon=True).start()


    def fetch_agents(self):
        """Fetch agents depending on mode"""
        if self.mode == "self":
            self.agents = [
                {
                    "id": "LOCAL-AGENT",
                    "version": "1.0.0",
                    "status": "Online",
                    "last_heartbeat": "Now"
                }
            ]
        else:
            # No agents connected to the server yet
            self.agents = []
            print("[INFO] No agents are connected to the server.")
        self.agents_updated.emit(self.agents)

    # ==========================
    # Policies
    # ==========================
    def save_policy(self, policy_text: str):
        self.policy_saved.emit()

    def test_policy(self, policy_text: str) -> str:
        test_results = (
            "Testing policy...\n\n"
            f"Mode: {self.mode}\n"
        )
        if self.mode != "self":
            test_results += "❌ Cannot test policy: No agents are connected to the server.\n"
        else:
            test_results += "✅ Policy successfully tested on the local device.\n"
        self.policy_tested.emit(test_results)
        return test_results

    # ==========================
    # Commands
    # ==========================
    def send_command(self, command: str, target: str):
        import threading
        threading.Thread(target=self._send_command_async, args=(command, target), daemon=True).start()

    def _send_command_async(self, command: str, target: str):
        try:
            if self.mode == "self":
                status = "Success (Local)"
            else:
                if not hasattr(self, 'connector') or not self.connector:
                    status = "Failed - Connector not initialized."
                    self.command_sent.emit(command, target, status)
                    return

                payload = {
                    "command_type": command,
                    "target_agent_id": target,
                    "source_user": socket.gethostname()
                }

                response = requests.post(
                    f"{self.connector.server_url}/commands/new",
                    json=payload,
                    headers=self.connector.get_auth_headers(),
                    timeout=5
                )
                response.raise_for_status()

                status = "Pending"

        except requests.exceptions.RequestException as e:
            status = f"Failed - API Error: {e}"
            print(f"Command '{command}' to '{target}' failed via API: {e}")

        except Exception as e:
            status = f"Failed - General Error: {e}"

        self.command_history.append((command, target, status))
        self.command_sent.emit(command, target, status)

    # ==========================
    # Device & Agent management
    # ==========================
    def remove_device(self, device_name: str):
        if self.mode == "self":
            self.devices = [d for d in self.devices if d["name"] != device_name]
        else:
            self.devices = []
            print("[INFO] No devices available to remove.")
        self.devices_updated.emit(self.devices)

    def remove_agent(self, agent_id: str):
        if self.mode == "self":
            self.agents = [a for a in self.agents if a["id"] != agent_id]
        else:
            self.agents = []
            print("[INFO] No agents available to remove.")
        self.agents_updated.emit(self.agents)

    def restart_agent(self, agent_id: str):
        if self.mode == "self":
            for agent in self.agents:
                if agent["id"] == agent_id:
                    agent["status"] = "Restarting"
                    break
        else:
            self.agents = []
            print("[INFO] Cannot restart: No agents connected.")
        self.agents_updated.emit(self.agents)

    def get_command_history(self):
        return self.command_history

class AIDetector:
    """🤖 Data analysis using AI"""

    def __init__(self):
        pass

    def analyze_flow(self, flow: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Analyze flow data and detect attacks"""
        if flow["packet_count"] > 1000:
            return {
                "type": "DDoS",
                "severity": 5,
                "message": f"Confirmed DDoS attack! Packet count: {flow['packet_count']}",
            }
        if flow["src_port"] == 0 and flow["packet_count"] > 50:
            return {
                "type": "PortScan",
                "severity": 3,
                "message": f"Suspicious port scanning activity! Packet count: {flow['packet_count']}",
            }
        if flow["dst_port"] == 80 and flow["packet_count"] > 500:
            return {
                "type": "HTTP_Flood",
                "severity": 4,
                "message": f"Possible HTTP Flood attack! Packet count: {flow['packet_count']}",
            }
        return None



import psutil
import socket
import ipaddress
from datetime import datetime
from typing import Dict, Any, List
import psutil, socket, ipaddress, logging
from datetime import datetime
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

import ipaddress
import psutil
import socket
import logging
import json
import hashlib
from datetime import datetime
from typing import List, Dict, Any



class ConnectionsTabController:

    def __init__(self, db: "DatabaseManager" = None, processor=None, ai=None, known_agents: List[str] = None):
        self.db = db
        self.processor = processor
        self.ai = ai
        self.known_agents = set(known_agents or [])

    def _categorize_connection(self, remote_ip: str) -> str:
        try:
            rip = ipaddress.ip_address(remote_ip)
            if rip.is_loopback:
                return "Loopback"
            elif str(remote_ip) in self.known_agents:
                return "Agent"
            elif rip.is_private:
                return "Local Network"
            else:
                return "External"
        except ValueError:
            return "Invalid IP"
        except Exception:
            return "Unknown"

    def _get_process_info(self, pid: int) -> Dict[str, Any]:
        info = {"name": "System", "path": "-", "create_time": 0}
        if pid <= 0:
            return info

        try:
            proc = psutil.Process(pid)
            info["name"] = proc.name()
            info["path"] = proc.exe() if hasattr(proc, 'exe') else "-"
            info["create_time"] = proc.create_time()
        except psutil.NoSuchProcess:
            info["name"] = "Terminated/No Process"
        except psutil.AccessDenied:
            info["name"] = "Access Denied"
        except Exception as e:
            logger.warning(f"Error fetching process info for PID {pid}: {e}")
            info["name"] = "Error Fetching"
        return info

    def get_active_connections(self) -> List[Dict[str, Any]]:
        connections = []
        now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        try:
            for conn in psutil.net_connections(kind="inet"):
                if not conn.laddr:
                    continue

                local_ip, local_port = conn.laddr.ip, conn.laddr.port
                remote_ip = conn.raddr.ip if conn.raddr else "0.0.0.0"
                remote_port = conn.raddr.port if conn.raddr else 0
                proto = "TCP" if conn.type == socket.SOCK_STREAM else "UDP"
                pid = conn.pid if conn.pid else 0

                process_info = self._get_process_info(pid)
                scope = self._categorize_connection(remote_ip)

                status_raw = conn.status if conn.status else "N/A"
                if conn.raddr is None and proto == "TCP":
                    status_raw = "LISTEN"

                origin = "Local System" if scope in ("Loopback", "Local Network") else (
                    "Agent" if scope == "Agent" else "External"
                )

                connections.append({
                    "timestamp": now_str,
                    "src_ip": local_ip,
                    "src_port": local_port,
                    "dst_ip": remote_ip,
                    "dst_port": remote_port,
                    "protocol": proto,
                    "status": status_raw,
                    "pid": pid,
                    "scope": scope,
                    "origin": origin,
                    "process_name": process_info["name"],
                    "process_path": process_info["path"],
                    "process_ctime": datetime.fromtimestamp(process_info["create_time"]).strftime(
                        "%Y-%m-%d %H:%M:%S") if process_info["create_time"] else "-",
                    "net_family": "IPv4" if conn.family == socket.AF_INET else "IPv6" if conn.family == socket.AF_INET6 else "Unknown"
                })

        except Exception as e:
            logger.error(f"[ConnectionsTabController] Critical error fetching connections: {e}")

        return connections

    def get_suspicious_connections(self) -> List[Dict[str, Any]]:
        all_connections = self.get_active_connections()
        suspicious_list = []

        for conn in all_connections:
            is_suspicious = False

            # منطق بسيط لاكتشاف الاشتباه: اتصال خارجي غير معروف أو غير مألوف
            if conn.get('scope') == 'External' and conn.get('status') == 'ESTABLISHED':
                # افتراض: يتم وضع مستوى خطر مبدئي ليتم تحليله بواسطة AI/Processor لاحقاً
                conn['severity'] = 'High' if conn.get('process_name') in ("python.exe", "powershell.exe") else 'Medium'
                conn['packets'] = 0  # تحتاج إلى ربط هذا بمصدر بيانات حقيقي
                is_suspicious = True

            # مثال آخر: عملية تنتهي ولكن الاتصال ما زال موجوداً
            if "terminated" in conn.get('process_name', '').lower() and conn.get('status') in (
            'ESTABLISHED', 'CLOSE_WAIT'):
                conn['severity'] = 'High'
                is_suspicious = True

            if is_suspicious:
                suspicious_list.append(conn)

        # في بيئة متقدمة، يتم تطبيق تحليل AI/ML هنا باستخدام self.ai

        return suspicious_list



class MonitorTabController:
    """📡 Real-time monitoring controller"""

    def __init__(self, ai: AIDetector):
        self.ai = ai

    def analyze_live_flow(self, raw_flow: Dict[str, Any]):
        return self.ai.analyze_flow(raw_flow)

# ==============================================================
# 🧩 SystemStatsHelper — مراقبة استهلاك الشبكة بدون Sniffer
# ==============================================================


class SystemStatsHelper:
    """كلاس مساعد لجلب حجم الترافيك من النظام مباشرة بدون التقاط حزم."""
    def __init__(self):
        counters = psutil.net_io_counters()
        self.last_total_bytes = counters.bytes_sent + counters.bytes_recv
        self.last_time = time.time()

    def get_system_network_usage(self):
        counters = psutil.net_io_counters()
        current_total = counters.bytes_sent + counters.bytes_recv
        current_time = time.time()

        delta_bytes = current_total - self.last_total_bytes
        delta_time = current_time - self.last_time

        rate_bps = (delta_bytes * 8) / delta_time if delta_time > 0 else 0

        self.last_total_bytes = current_total
        self.last_time = current_time

        return {
            "rate_bps": rate_bps,
            "bytes_sent": counters.bytes_sent,
            "bytes_recv": counters.bytes_recv,
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        }



from PyQt5.QtCore import Qt
from PyQt5.QtCore import QThread, QObject, pyqtSignal, Qt


def run_flask_server(ip: str, port: int, db: DatabaseManager, processor: FlowProcessor,
                     ai: AIAttackDetector, monitor: NetworkMonitor):
    import uuid
    import datetime
    from flask import Flask, jsonify, request
    def start_lan_discovery_responder(server_port):
        import socket
        import threading

        def responder():
            try:
                udp_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                udp_sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
                udp_sock.bind(("", 5005))
                print("📡 [LAN] Auto-Discovery Responder listening on UDP 5005...")

                while True:
                    data, addr = udp_sock.recvfrom(1024)
                    if data.decode() == "C2_DISCOVERY_PING":
                        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                        s.connect(('8.8.8.8', 80))
                        local_ip = s.getsockname()[0]
                        s.close()

                        reply = f"C2_DISCOVERY_PONG:{local_ip}:{server_port}"
                        udp_sock.sendto(reply.encode(), addr)
            except Exception:
                pass

        threading.Thread(target=responder, daemon=True, name="LAN-Discovery").start()
    def start_duckdns_updater():
        import requests
        import time
        import threading
        import socket

        DUCKDNS_DOMAIN = "my-agent-c2"
        DUCKDNS_TOKEN = "8db6b716-4218-494c-9f1a-cfca53fee7f9"

        def get_local_ip():
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                s.connect(('8.8.8.8', 80))
                ip = s.getsockname()[0]
                s.close()
                return ip
            except Exception:
                return "127.0.0.1"

        def updater():
            print(f"🌍 [DDNS] Starting DuckDNS updater for {DUCKDNS_DOMAIN}.duckdns.org...")
            while True:
                try:
                    local_ip = get_local_ip()
                    print(f"🏠 [LOCAL] Server Local IP is: {local_ip}")

                    url = f"https://www.duckdns.org/update?domains={DUCKDNS_DOMAIN}&token={DUCKDNS_TOKEN}&ip="
                    response = requests.get(url, timeout=10)

                    if response.text.strip() == "OK":
                        print(f"🌍 [DDNS] ✅ Public IP updated successfully on DuckDNS.")
                    else:
                        print(f"🌍 [DDNS] ⚠️ Failed to update IP: {response.text}")
                except Exception as e:
                    print(f"🌍 [DDNS] ❌ Error connecting to DuckDNS: {e}")

                time.sleep(300)

        threading.Thread(target=updater, daemon=True, name="DuckDNS-Updater").start()
    try:
        mediator = FlowDataMediator(monitor)
        mediator.set_ai_detector(ai)

        if not ai.running:
            ai.start()
            print("🧠 AI Engine started and linked successfully.")

        sys_helper = SystemStatsHelper()
        controller = ConnectionsTabController(db, processor, ai)

        app = Flask(__name__)

        global active_agents
        active_agents = {}

        @app.before_request
        def log_request_info():
            ignore_paths = ["/api/ping", "/favicon.ico"]
            if any(request.path.startswith(path) for path in ignore_paths):
                return
            import logging
            logger = logging.getLogger("app.requests")
            if logger.isEnabledFor(logging.INFO):
                now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                logger.info(f"[{now}] Request => {request.method} {request.path}")

        @app.route("/api/ping", methods=["GET"])
        def ping():
            return jsonify({
                "status": "ok",
                "message": "Server is alive",
                "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }), 200

        @app.route("/api/flow", methods=["POST"])
        def receive_flow():
            try:
                raw_data = request.json
                agent_ip = request.remote_addr

                if not raw_data:
                    print(f"⚠️ [FLOW LOG] Received empty flow data from Agent {agent_ip}")
                    return jsonify({"error": "No data received"}), 400

                flows_list = raw_data if isinstance(raw_data, list) else [raw_data]
                print(f"📦 [FLOW LOG] Received {len(flows_list)} packets from Agent {agent_ip}")

                monitor.inject_remote_flows(flows_list, agent_ip)

                return jsonify({"status": "success", "received_count": len(flows_list)}), 200

            except Exception as e:
                import traceback
                print(f"💥 [FLOW CRASH] Error injecting flows from Agent {request.remote_addr}: {e}")
                traceback.print_exc()
                return jsonify({"error": str(e)}), 500

        @app.route("/api/devices", methods=["GET"])
        def get_devices_route():
            try:
                devices = db.get_devices()
                devices_dict = [
                    {
                        "id": device.get("id"),
                        "name": device.get("name", "Unknown"),
                        "ip": device.get("ip", "Unknown"),
                        "mac": device.get("mac", "Unknown"),
                        "status": device.get("status", "Offline"),
                        "last_seen": device.get("last_seen", None),
                    }
                    for device in devices
                ]
                return jsonify(devices_dict), 200
            except Exception as e:
                import traceback
                print(f"❌ Error in /api/devices: {e}")
                traceback.print_exc()
                return jsonify({"error": str(e)}), 500

        @app.route("/api/alerts", methods=["GET"])
        def get_alerts_route():
            try:
                alerts = db.get_alerts(limit=20)
                alerts_dict = [
                    {
                        "id": alert["id"],
                        "flow_id": alert["flow_id"],
                        "type": alert["type"],
                        "severity": alert["severity"],
                        "message": alert["message"],
                        "timestamp": alert["timestamp"]
                    }
                    for alert in alerts
                ]
                return jsonify(alerts_dict)
            except Exception as e:
                print(f"❌ Error in /api/alerts: {e}")
                traceback.print_exc()
                return jsonify({"error": str(e)}), 500

        @app.route("/api/connections", methods=["GET"])
        def get_connections_route():
            try:
                limit = request.args.get("limit", 100, type=int)
                agent_id = request.args.get("agent_id")
                last_id = request.args.get("last_id", 0, type=int)

                if agent_id:
                    flows = db.get_agent_flows(agent_id, limit=limit, last_id=last_id)
                    new_last_id = flows[-1].get("id", last_id) if flows else last_id
                    return jsonify({"flows": flows, "last_id": new_last_id}), 200
                else:
                    flows = monitor.get_recent_flows(limit=limit)
                    return jsonify(flows), 200

            except Exception as e:
                print(f"❌ Error in /api/connections: {e}")
                traceback.print_exc()
                return jsonify({"error": str(e)}), 500

        @app.route("/api/commands", methods=["GET"])
        def get_pending_commands_route():
            import traceback
            try:
                agent_id_str = request.args.get("agent_id")

                if not agent_id_str:
                    return jsonify({"error": "Agent ID is required for command fetching"}), 400

                try:
                    agent_id = int(agent_id_str)
                except ValueError:
                    return jsonify({"error": "Invalid Agent ID format. Must be an integer."}), 400

                commands = db.get_pending_commands(agent_id)

                commands_list = []
                for cmd in commands:
                    commands_list.append({
                        "id": str(cmd.get("id", "")),
                        "type": cmd.get("command_type", cmd.get("type", "")),
                        "status": cmd.get("status", "QUEUED"),
                        "timestamp": cmd.get("timestamp", ""),
                        "output": cmd.get("output", "")
                    })

                return jsonify(commands_list), 200

            except Exception as e:
                print(f"❌ Error in /api/commands: {e}")
                traceback.print_exc()
                return jsonify({"error": str(e)}), 500
        # =====================================================
        # 🟢 2. أعلى المتحدثين (Top Talkers)
        # =====================================================
        @app.route("/api/monitor/top_talkers", methods=["GET"])
        def get_top_talkers():
            """
            🔹 إرجاع أعلى الأجهزة (IP) من حيث حجم الترافيك.
            يعتمد على بيانات NetworkMonitor مباشرة.
            """
            try:
                limit = request.args.get("limit", 10, type=int)
                talkers = monitor.get_top_talkers_data(limit=limit)
                return jsonify(talkers), 200
            except Exception as e:
                print(f"❌ Error in /api/monitor/top_talkers: {e}")
                traceback.print_exc()
                return jsonify({"error": str(e)}), 500

        # =====================================================
        # 🟢 3. توزيع البروتوكولات (Protocol Distribution)
        # =====================================================
        @app.route("/api/monitor/protocol_distribution", methods=["GET"])
        def get_protocol_distribution():
            """
            🔹 إرجاع توزيع البروتوكولات المستخدمة (TCP, UDP, ICMP, ...)
            سواء في الوضع المحلي أو البعيد.
            """
            try:
                protocols = monitor.get_protocol_distribution_data()
                # تأكد من تنسيق البيانات لتكون مناسبة للواجهة
                formatted = [
                    {"protocol": proto, "count": count}
                    for proto, count in protocols.items()
                ]
                return jsonify(formatted), 200
            except Exception as e:
                print(f"❌ Error in /api/monitor/protocol_distribution: {e}")
                traceback.print_exc()
                return jsonify({"error": str(e)}), 500


        @app.route("/api/monitor/traffic_graph", methods=["GET"])
        def get_traffic_graph():
            """
            🔹 إرجاع معدل الترافيك اللحظي (Bytes per second)
            لإظهار الرسم البياني في الواجهة الأمامية.
            """
            try:
                traffic_data = monitor.get_traffic_rate_data()
                return jsonify(traffic_data), 200
            except Exception as e:
                print(f"❌ Error in /api/monitor/traffic_graph: {e}")
                traceback.print_exc()
                return jsonify({"error": str(e)}), 500




        @app.route("/api/monitor/interfaces", methods=["GET"])
        def get_network_interfaces():

            try:
                interfaces = monitor.get_interfaces()
                return jsonify(interfaces), 200
            except Exception as e:
                print(f"❌ Error getting interfaces: {str(e)}")
                return jsonify({"error": str(e)}), 500

        @app.route("/api/monitor/start", methods=["POST"])
        def start_capture():
            try:
                data = request.json or {}
                mode = data.get("mode", request.args.get("mode", "local"))
                agent = data.get("agent", request.args.get("agent"))
                iface = data.get("iface", request.args.get("iface", "eth0"))

                success = False

                if mode == "local":
                    available_interfaces = monitor.get_interfaces()
                    if iface not in available_interfaces:
                        return jsonify({
                            "error": f"Interface '{iface}' not found",
                            "available_interfaces": available_interfaces
                        }), 400

                    success = monitor.start_sniffer_real(
                        iface=iface,
                        mode=mode,
                        bpf_filter=""
                    )

                elif mode == "remote":
                    if not agent:
                        return jsonify({"error": "Agent identifier is required for remote capture"}), 400

                    agent_id = None
                    for a in db.get_agents():
                        if str(a.get("id")) == str(agent) or str(a.get("ip")) == str(agent) or str(a.get("mac")) == str(
                                agent):
                            agent_id = a.get("id")
                            break

                    if agent_id is None:
                        return jsonify({"error": "Agent not found"}), 404

                    monitor.set_agent(agent_id)

                    try:
                        import time
                        db.save_new_command({
                            "agent_id": int(agent_id),
                            "command_type": "start_capture",
                            "parameters": {"iface": iface},
                            "status": "pending",
                            "source": "System",
                            "timestamp": str(time.time()),
                            "output": ""
                        })
                    except Exception:
                        pass

                    monitor.mode = "remote"
                    monitor._running = True
                    if hasattr(monitor, "_live_flows"):
                        with monitor._live_flows_lock:
                            monitor._live_flows.clear()
                    success = True

                if success:
                    try:
                        if hasattr(ai, 'is_alive'):
                            if not ai.is_alive():
                                ai.start()
                        elif hasattr(ai, 'running') and not getattr(ai, 'running', True):
                            ai.start()
                    except Exception:
                        pass
                    return jsonify({"status": "started", "mode": mode, "iface": iface}), 200
                else:
                    return jsonify({"error": "Failed to start capture"}), 500

            except Exception as e:
                import traceback
                traceback.print_exc()
                return jsonify({"error": str(e)}), 500

        @app.route("/api/monitor/stop", methods=["POST"])
        def stop_capture():
            try:
                if not monitor.is_running():
                    return jsonify({"error": "Capture is not running"}), 400

                if hasattr(monitor, 'mode') and monitor.mode == "remote" and hasattr(monitor,
                                                                                     'current_agent_id') and monitor.current_agent_id:
                    import time
                    db.save_new_command({
                        "agent_id": monitor.current_agent_id,
                        "command_type": "stop_capture",
                        "parameters": {},
                        "status": "pending",
                        "source": "System",
                        "timestamp": str(time.time()),
                        "output": ""
                    })

                monitor.stop_sniffer()

                try:
                    if hasattr(ai, 'stop'):
                        ai.stop()
                except Exception:
                    pass

                return jsonify({"status": "stopped"}), 200
            except Exception as e:
                import traceback
                traceback.print_exc()
                return jsonify({"error": str(e)}), 500

        @app.route("/api/monitor/packets", methods=["GET"])
        def get_packets():
            try:
                limit = request.args.get("limit", 50, type=int)
                limit = max(1, min(limit, 500))

                if not hasattr(monitor, "_live_flows") or monitor._live_flows is None:
                    return jsonify([]), 200

                with monitor._live_flows_lock:
                    if len(monitor._live_flows) == 0:
                        return jsonify([]), 200
                    recent_flows = list(monitor._live_flows)[-limit:]

                packets = []
                for i, flow in enumerate(recent_flows, start=1):
                    try:
                        if not isinstance(flow, dict):
                            continue

                        p_data = flow.copy()

                        for key, value in p_data.items():
                            if isinstance(value, bytes):
                                p_data[key] = value.hex()

                        s_ip = p_data.get("src_ip") or p_data.get("src") or "0.0.0.0"
                        d_ip = p_data.get("dst_ip") or p_data.get("dst") or "0.0.0.0"
                        proto = p_data.get("protocol") or p_data.get("proto") or "TCP"

                        raw_time = p_data.get("timestamp")
                        if isinstance(raw_time, (int, float)):
                            import datetime
                            formatted_time = datetime.datetime.fromtimestamp(raw_time).strftime("%H:%M:%S")
                        else:
                            import datetime
                            formatted_time = str(raw_time) if raw_time else datetime.datetime.now().strftime("%H:%M:%S")

                        p_data.update({
                            "ID": i,
                            "time": formatted_time,
                            "src_ip": s_ip,
                            "dst_ip": d_ip,
                            "protocol": proto,
                            "src": s_ip,
                            "dst": d_ip,
                            "proto": proto,
                            "src_port": str(p_data.get("src_port", "")),
                            "dst_port": str(p_data.get("dst_port", "")),
                            "len": p_data.get("byte_count") or p_data.get("len", 0),
                            "interface": p_data.get("interface", "Unknown")
                        })
                        packets.append(p_data)
                    except Exception:
                        continue

                return jsonify(packets), 200

            except Exception as e:
                import traceback
                traceback.print_exc()
                return jsonify([]), 200

        @app.route("/api/monitor/traffic_rate", methods=["GET"])
        def get_traffic_rate():
            try:
                traffic_data = monitor.get_traffic_rate_data()
                return jsonify(traffic_data), 200
            except Exception as e:
                import traceback
                traceback.print_exc()
                return jsonify({"error": str(e)}), 500

        @app.route("/api/logs", methods=["GET"])
        def get_system_logs():
            try:
                flows_limit = request.args.get('flows_limit', 100, type=int)
                alerts_limit = request.args.get('alerts_limit', 20, type=int)

                flows = db.fetch_all_flows(limit=flows_limit)
                alerts = db.fetch_alerts(limit=alerts_limit)

                flows_dict = [
                    {
                        "id": row["id"],
                        "src_ip": row["src_ip"],
                        "dst_ip": row["dst_ip"],
                        "protocol": row["protocol"],
                        "src_port": row["src_port"],
                        "dst_port": row["dst_port"],
                        "packet_count": row["packet_count"],
                        "timestamp": row["timestamp"],
                    }
                    for row in flows
                ]

                alerts_dict = [
                    {
                        "id": row["id"],
                        "flow_id": row["flow_id"],
                        "attack_type": row["attack_type"],
                        "severity": row["severity"],
                        "message": row["message"],
                        "timestamp": row["timestamp"],
                    }
                    for row in alerts
                ]

                return jsonify({"flows": flows_dict, "alerts": alerts_dict}), 200

            except Exception as e:
                print(f"❌ API Error: /api/logs failed with: {e}")
                traceback.print_exc()
                return jsonify({"error": str(e)}), 500
        # =====================================================
        # 🟢  NEW: Active System Connections (via Controller)
        # =====================================================
        @app.route("/api/active_connections", methods=["GET"])
        def get_active_connections_route():
            """
            🔹 Return real-time active system connections.
            Data is fetched directly from ConnectionsTabController.
            """
            try:
                connections = controller.get_active_connections()
                return jsonify(connections), 200
            except Exception as e:
                print(f"❌ Error in /api/active_connections: {e}")
                traceback.print_exc()
                return jsonify({"error": str(e)}), 500

        @app.route("/api/commands/new", methods=["POST"])
        def create_command():
            try:
                data = request.json
                if not data:
                    return jsonify({"error": "No data received"}), 400

                agent_id = data.get("agent_id")
                command_type = data.get("command_type") or data.get("type")

                if not agent_id or not command_type:
                    return jsonify({"error": "agent_id and command_type are required"}), 400

                params = data.get("parameters", {})
                if isinstance(params, str):
                    try:
                        import json
                        params = json.loads(params)
                    except:
                        params = {}

                import time
                cmd_info = {
                    "agent_id": agent_id,
                    "command_type": command_type,
                    "parameters": params,
                    "status": "pending",
                    "source": data.get("source_user", "System"),
                    "timestamp": str(time.time()),
                    "output": ""
                }

                db.save_new_command(cmd_info)
                print(f"✅ [API] Command '{command_type}' queued as 'pending' for Agent {agent_id}.")

                return jsonify({"message": "Command queued successfully"}), 201

            except Exception as e:
                import traceback
                print(f"❌ [API ERROR] Failed to create command: {e}")
                traceback.print_exc()
                return jsonify({"error": str(e)}), 500

        @app.route("/api/agent/checkin", methods=["POST"])
        def agent_checkin():
            try:
                data = request.get_json()
                agent_identifier = data.get("agent_id")
                new_ip = data.get("ip")

                if not agent_identifier:
                    return jsonify({"error": "Agent identifier required"}), 400

                cpu_usage = data.get("cpu_usage")
                memory_usage = data.get("memory_usage")
                version = data.get("version")

                db.update_agent_status(
                    agent_identifier,
                    status="Online",
                    cpu_usage=cpu_usage,
                    memory_usage=memory_usage,
                    version=version,
                    ip=new_ip
                )

                global active_agents
                now = datetime.datetime.now()

                old_ip_key = None
                for ip_key, info in list(active_agents.items()):
                    if str(info.get("id")) == str(agent_identifier):
                        old_ip_key = ip_key
                        break

                if old_ip_key:
                    agent_data = active_agents.pop(old_ip_key)
                    agent_data["ip"] = new_ip
                    agent_data["last_seen"] = now
                    agent_data["status"] = "Online"
                    if cpu_usage is not None:
                        agent_data["cpu_usage"] = cpu_usage
                    if memory_usage is not None:
                        agent_data["memory_usage"] = memory_usage
                    if version is not None:
                        agent_data["version"] = version

                    active_agents[new_ip] = agent_data
                else:
                    try:
                        all_agents = db.get_agents()
                        agent_data_from_db = next((a for a in all_agents if str(a.get("id")) == str(agent_identifier)),
                                                  None)
                        if agent_data_from_db:
                            agent_data_from_db["ip"] = new_ip
                            agent_data_from_db["last_seen"] = now
                            agent_data_from_db["status"] = "Online"
                            if cpu_usage is not None:
                                agent_data_from_db["cpu_usage"] = cpu_usage
                            if memory_usage is not None:
                                agent_data_from_db["memory_usage"] = memory_usage
                            if version is not None:
                                agent_data_from_db["version"] = version

                            active_agents[new_ip] = agent_data_from_db
                    except:
                        pass

                commands = db.get_pending_commands(agent_identifier)
                return jsonify({"status": "ok", "commands": commands}), 200

            except Exception as e:
                import traceback
                traceback.print_exc()
                return jsonify({"error": "Internal Server Error"}), 500
        @app.route("/api/agent/report", methods=["POST"])
        def agent_report():
            try:
                data = request.get_json()
                cmd_id = data.get("command_id")
                output = data.get("output", "No output provided.")
                status = data.get("status", "SUCCESS")

                if not cmd_id:
                    print("❌ [AGENT REPORT] Error: Missing command_id in payload.")
                    return jsonify({"error": "command_id is required"}), 400

                if status != "SUCCESS":
                    print(f"🚨 [AGENT ERROR REPORT] Agent failed to execute command {cmd_id}!")
                    print(f"🚨 [AGENT ERROR REPORT] Reason: {output}")
                else:
                    print(f"🟢 [AGENT SUCCESS] Agent successfully executed command {cmd_id}. Output: {output}")

                db.update_command_status(cmd_id, status=status, output=output)

                return jsonify({"message": f"Command {cmd_id} result received and processed"}), 200

            except Exception as e:
                import traceback
                print(f"💥 [AGENT REPORT CRASH] Error in /api/agent/report: {e}")
                traceback.print_exc()
                return jsonify({"error": str(e)}), 500

        @app.route("/api/agents", methods=["GET"])
        def get_agents():
            try:
                agents = db.get_agents()
                print(f"✅ Success: Fetched {len(agents)} agents from database.")
                agents_dict = [
                    {
                        "id": agent.get("id"),
                        "name": agent.get("hostname", "Unknown"),
                        "ip": agent.get("ip", "Unknown"),
                        "os": agent.get("os", "Unknown"),
                        "username": agent.get("username", "Unknown"),
                        "status": agent.get("status", "Offline"),
                        "last_seen": agent.get("last_seen"),
                        "mac": agent.get("mac", "N/A"),
                        "version": agent.get("version", "N/A"),
                        "cpu_usage": agent.get("cpu_usage", 0.0),
                        "memory_usage": agent.get("memory_usage", 0.0),
                    }
                    for agent in agents
                ]
                return jsonify(agents_dict), 200
            except Exception as e:
                import traceback
                print(f"❌ Error in /api/agents: {e}")
                traceback.print_exc()
                return jsonify({"error": str(e)}), 500

        @app.route("/api/agents/active", methods=["GET"])
        def get_active_agents():
            try:
                agents_list = list(active_agents.values())
                print(f"✅ Success: Retrieved {len(agents_list)} active agents from global memory.")
                agents_dict = [
                    {
                        "name": agent.get("hostname", "Unknown"),
                        "ip": agent.get("ip", "Unknown"),
                        "os": agent.get("os", "Unknown"),
                        "username": agent.get("username", "Unknown"),
                        "status": agent.get("status", "Offline"),
                        "last_seen": agent.get("last_seen").strftime("%Y-%m-%d %H:%M:%S") if hasattr(
                            agent.get("last_seen"), 'strftime') else str(agent.get("last_seen")),
                        "mac": agent.get("mac", "N/A"),
                        "version": agent.get("version", "N/A"),
                        "cpu_usage": agent.get("cpu_usage", 0.0),
                        "memory_usage": agent.get("memory_usage", 0.0),
                    }
                    for agent in agents_list
                ]
                return jsonify(agents_dict), 200
            except Exception as e:
                import traceback
                print(f"❌ Error in /api/agents/active: {e}")
                traceback.print_exc()
                return jsonify({"error": str(e)}), 500

        @app.route("/api/agent/register", methods=["POST"])
        def register_agent():
            try:
                data = request.json

                if not data:
                    print("[AGENT REGISTER] ERROR: No data received.")
                    return jsonify({"error": "No data received"}), 400

                ip = data.get("ip")
                mac_address = data.get("mac", "Unknown")

                if not ip:
                    print("[AGENT REGISTER] ERROR: Missing IP address.")
                    return jsonify({"error": "Missing IP address"}), 400

                agent_data = {
                    "hostname": data.get("hostname", "Unknown"),
                    "ip": ip,
                    "os": data.get("os", "Unknown"),
                    "username": data.get("username", "Unknown"),
                    "mac": mac_address,
                    "version": data.get("version", "N/A"),
                    "cpu_usage": data.get("cpu_usage", 0.0),
                    "memory_usage": data.get("memory_usage", 0.0),
                    "status": "Online",
                    "last_seen": datetime.datetime.now()
                }
                print(f"[AGENT REGISTER] Received Registration Request from IP: {ip} | MAC: {mac_address}.")

                agent_id = None
                token = None

                try:
                    existing_agents = [a for a in db.get_agents() if
                                       a.get("mac") == mac_address and mac_address != "Unknown"]

                    if not existing_agents:
                        agent_data["token"] = str(uuid.uuid4())
                        agent_id = db.save_agent(agent_data)
                        token = agent_data["token"]
                        print(f"[DB SAVE] New Agent Registered. ID: {agent_id}. Token Generated.")
                    else:
                        agent_info = existing_agents[0]
                        agent_id = agent_info["id"]
                        token = agent_info.get("token") or str(uuid.uuid4())
                        agent_data["token"] = token
                        print(f"[DB SAVE] Existing Agent Updated. ID: {agent_id}. New IP: {ip}")

                        with db._get_conn() as conn:
                            c = conn.cursor()
                            c.execute(
                                """
                                UPDATE agents SET 
                                    status=?, last_seen=CURRENT_TIMESTAMP, token=?, ip=?, 
                                    version=?, cpu_usage=?, memory_usage=? 
                                WHERE id=?
                                """,
                                (
                                    agent_data["status"], token, agent_data["ip"],
                                    agent_data["version"], agent_data["cpu_usage"],
                                    agent_data["memory_usage"], agent_id
                                )
                            )
                            conn.commit()

                    device_info = {
                        "name": agent_data["hostname"],
                        "ip": ip,
                        "mac": mac_address,
                        "status": agent_data["status"]
                    }
                    db.upsert_device(device_info)
                    print("[DB COMMIT] Database changes committed successfully.")

                except Exception as db_err:
                    print(f"[DB ERROR] Database Error: Failed to save/update agent: {db_err}")

                if agent_id is not None:
                    agent_data["id"] = agent_id
                if token is not None:
                    agent_data["token"] = token

                global active_agents

                keys_to_remove = [k for k, v in active_agents.items() if v.get("id") == agent_id]
                for k in keys_to_remove:
                    active_agents.pop(k, None)

                active_agents[ip] = agent_data
                print(
                    f"[MEMORY UPDATE] Agent {ip} added/updated in active_agents list. Total Active: {len(active_agents)}.")

                return jsonify({
                    "message": "Agent registered successfully",
                    "agent": agent_data,
                    "active_count": len(active_agents)
                }), 200

            except Exception as e:
                import traceback
                print(f"[CRITICAL ERROR] Critical Error in /api/agent/register: {e}")
                traceback.print_exc()
                return jsonify({"error": "Internal Server Error"}), 500

        insights = SystemNetworkInsights()
        @app.route("/api/system/insights", methods=["GET"])
        def get_system_insights():
            """
            🔹 جلب بيانات حية للنظام والشبكة لعرضها في Dashboard
            """
            try:
                data = insights.get_all_metrics()

                return jsonify({
                    "timestamp": data.get("timestamp"),
                    "traffic": data.get("traffic"),
                    "volume": data.get("volume"),
                    "interfaces": data.get("interfaces"),
                    "latency": data.get("latency"),
                    "system_usage": data.get("system_usage"),
                    "app_performance": data.get("app_performance"),
                }), 200

            except Exception as e:
                print(f"❌ Error in /api/system/insights: {e}")
                traceback.print_exc()
                return jsonify({"error": str(e)}), 500

        @app.errorhandler(404)
        def page_not_found(e):
            print(f"⚠️ Unknown route requested: {request.path}")
            return jsonify({
                "error": "Route not found",
                "path": request.path,
                "hint": "Make sure the endpoint is correct"
            }), 404

        def cleanup_agents():
            print("🚀 بدء تشغيل خيط تنظيف الوكلاء في الخلفية...")
            while True:
                now = datetime.datetime.now()
                expired = []

                for agent_ip, agent in list(active_agents.items()):
                    last_seen = agent.get("last_seen")
                    if not last_seen:
                        continue

                    diff = (now - last_seen).total_seconds()

                    if diff > 120:
                        expired.append(agent_ip)
                    elif diff > 5:
                        agent["status"] = "Offline"
                    else:
                        agent["status"] = "Online"

                for agent_ip in expired:
                    active_agents.pop(agent_ip, None)
                    print(f"🗑️ Removed inactive agent: {agent_ip} (Removed after 120 seconds)")

                time.sleep(1)

        threading.Thread(target=cleanup_agents, daemon=True).start()

        start_lan_discovery_responder(port)
        start_duckdns_updater()

        print(f"🚀 Flask app initialized and routing configured for {ip}:{port}")
        print("✅ Available routes:")
        for rule in app.url_map.iter_rules():
            print(f"   {rule}")

        return app

    except Exception as e:
        import traceback
        print(f"❌ General error during server startup: {str(e)}")
        traceback.print_exc()
        raise

from ai import AIAttackDetector
import threading
import socket
import traceback
from PyQt5.QtCore import QTimer

import threading
import socket
import traceback
from werkzeug.serving import make_server
from PyQt5.QtCore import QTimer


class ServerManager:
    def __init__(self, db, processor, ai, monitor):
        self.db = db
        self.processor = processor
        self.ai = ai
        self.monitor = monitor
        self.server_thread = None
        self.server = None
        self.lock = threading.Lock()
        self.is_shutting_down = False

    def _is_port_available(self, port: int) -> bool:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            return sock.connect_ex(('127.0.0.1', port)) != 0

    def start_server(self, ip: str, port: int) -> bool:
        with self.lock:
            try:
                self.is_shutting_down = False

                if not self._is_port_available(port):
                    print(f"❌ Port {port} is already in use!")
                    return False

                if self.is_running():
                    print("⚠️ Server is already running.")
                    return False

                host_ip = "0.0.0.0"

                self.server_thread = threading.Thread(
                    target=self._run_server_wrapper,
                    args=(host_ip, port),
                    daemon=True
                )
                self.server_thread.name = "Flask-Server-Thread"
                self.server_thread.start()

                QTimer.singleShot(2000, lambda: self._verify_server_status(port))
                print("🚀 Flask server thread started... waiting for confirmation.")
                return True

            except Exception as e:
                error_details = traceback.format_exc()
                print(f"❌ Failed to start Flask server: {e}\n{error_details}")
                self.server_thread = None
                return False

    def _run_server_wrapper(self, ip: str, port: int):
        try:
            app = run_flask_server(ip, port, self.db, self.processor, self.ai, self.monitor)

            if app is None:
                raise ValueError("run_flask_server must return the Flask 'app' object.")

            self.server = make_server(ip, port, app)
            print(f"🌐 Server actively serving on {ip}:{port}")
            self.server.serve_forever()

        except Exception as e:
            if not self.is_shutting_down:
                print(f"❌ Server thread crashed: {e}")
                traceback.print_exc()

    def _verify_server_status(self, port: int):
        try:
            if self.is_running():
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                    result = sock.connect_ex(('127.0.0.1', port))

                if result == 0:
                    real_ip = socket.gethostbyname(socket.gethostname())
                    print(f"✅ Flask Server confirmed running at http://{real_ip}:{port}")
                else:
                    print("❌ Flask server thread is alive but not responding to connections.")
            else:
                print("❌ Flask server failed to start or crashed during startup.")
                self.server_thread = None
                self.server = None
        except Exception as e:
            print(f"⚠️ Error verifying server status: {e}")

    def stop_server(self):
        with self.lock:
            if not self.is_running():
                print("⚠️ Server is not running.")
                return False

            print("🛑 Initiating Flask server shutdown...")
            self.is_shutting_down = True

            try:
                if self.server:
                    self.server.shutdown()
                    self.server = None

                if self.server_thread and self.server_thread.is_alive():
                    self.server_thread.join(timeout=3.0)
                    self.server_thread = None

                print("✅ Flask server stopped successfully. Port is now free.")
                return True
            except Exception as e:
                print(f"❌ Error during server shutdown: {e}")
                traceback.print_exc()
                return False

    def is_running(self):
        return bool(self.server_thread and self.server_thread.is_alive() and self.server)


def setup_backend(self):
   print("⚙️ Mock Backend disabled — Only real Flask server will run.")
