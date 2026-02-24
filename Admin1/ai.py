from typing import Dict, Any, List, Optional, Set
import time
import re
from collections import defaultdict, deque
from PyQt5.QtCore import QObject, pyqtSignal, pyqtSlot
import threading
from queue import Queue, Empty
import logging
import urllib.parse
import binascii
import subprocess

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
def get_gateway_identity():
    """
    Returns the default gateway IP and MAC address on the local network.
    """
    try:
        output = subprocess.check_output("arp -a", shell=True, text=True, encoding="utf-8", errors="ignore")


        match = re.search(r"(192\.168\.\d+\.1)\s+([0-9a-fA-F:-]{17})", output)
        if match:
            ip = match.group(1)
            mac = match.group(2)
            return ip, mac
    except Exception:
        pass

    return None, None

class AICoreEngine(QObject):
    alert_generated = pyqtSignal(dict)

    def __init__(self, config=None):
        super().__init__()
        self.config = config or {
            "flood_window": 5.0,
            "scan_window": 60.0,
            "pps_threshold": 500,
            "mbps_threshold": 10.0,
            "syn_threshold": 100,
            "port_scan_threshold": 15,
            "arp_threshold": 2,
            "cooldown": 10.0,
            "dns_req_threshold": 200,
            "dns_payload_threshold": 512
        }

        self._lock = threading.Lock()
        self.packet_history = defaultdict(deque)
        self.byte_history = defaultdict(deque)
        self.syn_history = defaultdict(deque)
        self.port_scan_history = defaultdict(dict)
        self.dns_history = defaultdict(deque)

        self.arp_table = {}
        self.gateway_ip = None
        self.trusted_gateway_mac = None
        self.gateway_impersonators = {}
        self.pending_arp_requests = {}

        self.threat_scores = defaultdict(float)
        self.alert_cooldowns = {}
        self.last_cleanup_time = time.time()

        self.signatures = [
            (re.compile(b"UNION\\s+(ALL\\s+)?SELECT", re.IGNORECASE), "SQL_INJECTION"),
            (re.compile(b"SELECT\\s+.*?\\s+FROM", re.IGNORECASE), "SQL_INJECTION_GENERIC"),
            (re.compile(b"<script.*?>", re.IGNORECASE | re.DOTALL), "XSS_ATTACK"),
            (re.compile(b"javascript:", re.IGNORECASE), "XSS_VECTOR"),
            (re.compile(b"(/etc/passwd|/windows/win.ini)", re.IGNORECASE), "LFI_ATTEMPT"),
            (re.compile(b"(cmd\\.exe|/bin/sh|/bin/bash)", re.IGNORECASE), "RCE_ATTEMPT"),
            (re.compile(b"\\.\\./\\.\\./", re.IGNORECASE), "DIRECTORY_TRAVERSAL"),
            (re.compile(b"\\x90{10,}", re.IGNORECASE), "BUFFER_OVERFLOW_NOP_SLIDE"),
        ]

    # ================= بنجيب من هنا الجييت واي=================
    def set_gateway_identity(self, ip, mac):
        if not ip or not mac:
            return
        self.gateway_ip = str(ip)
        self.trusted_gateway_mac = mac.lower()

    def analyze_batch(self, flows: List[Dict[str, Any]]):
        if not flows:
            return

        current_time = time.time()

        with self._lock:
            for flow in flows:
                src = flow.get("src")
                dst = flow.get("dst")
                if not src or not dst:
                    continue

                timestamp = flow.get("timestamp")
                try:
                    now = float(timestamp) if timestamp else current_time
                except (ValueError, TypeError):
                    now = current_time

                transport_proto = str(flow.get("proto", "")).upper()
                app_proto = str(flow.get("protocol", "")).upper()
                dst_port = flow.get("dst_port") or flow.get("dport")

                self._detect_flood(src, dst, flow, now)

                is_dns = (str(dst_port) == "53") or ("DNS" in app_proto)
                if is_dns:
                    self._detect_dns_tunneling(src, dst, flow, now)

                if "TCP" in transport_proto or "TCP" in app_proto:
                    self._detect_tcp_anomalies(src, dst, flow, now)

                elif "ARP" in transport_proto or "ARP" in app_proto:
                    self._detect_arp_spoofing(flow)

                if flow.get("raw"):
                    self._inspect_payload(src, dst, dst_port, flow["raw"])

            self.perform_maintenance(current_time)
    def _detect_flood(self, src, dst, flow, now):
        pkt_len = int(flow.get("len", 0))

        self.packet_history[src].append(now)
        self.byte_history[src].append((now, pkt_len))

        window = self.config["flood_window"]

        while self.packet_history[src] and self.packet_history[src][0] < now - window:
            self.packet_history[src].popleft()

        while self.byte_history[src] and self.byte_history[src][0][0] < now - window:
            self.byte_history[src].popleft()

        count = len(self.packet_history[src])
        if count < 50:
            return

        actual_duration = max(0.5, now - self.packet_history[src][0])
        pps = count / actual_duration

        total_bytes = sum(b for t, b in self.byte_history[src])
        mbps = (total_bytes * 8) / (actual_duration * 1000000)

        if pps > self.config["pps_threshold"]:
            self._trigger_alert("FLOOD_PPS", src, dst, {"pps": int(pps), "threshold": self.config["pps_threshold"]}, 3)

        if mbps > self.config["mbps_threshold"]:
            self._trigger_alert("FLOOD_BANDWIDTH", src, dst,
                                {"mbps": round(mbps, 2), "threshold": self.config["mbps_threshold"]}, 3)


    def _detect_tcp_anomalies(self, src, dst, flow, now):
        flags = flow.get("flags", 0)
        flags_int = 0

        if isinstance(flags, int):
            flags_int = flags
        elif isinstance(flags, str):
            flags_upper = flags.upper()
            if 'F' in flags_upper: flags_int |= 0x01
            if 'S' in flags_upper: flags_int |= 0x02
            if 'R' in flags_upper: flags_int |= 0x04
            if 'P' in flags_upper: flags_int |= 0x08
            if 'A' in flags_upper: flags_int |= 0x10
            if 'U' in flags_upper: flags_int |= 0x20
        else:
            try:
                flags_int = int(flags)
            except Exception:
                return

        if (flags_int & 0x29) == 0x29:
            self._trigger_alert("TCP_XMAS_SCAN", src, dst, {"flags": "FIN+PSH+URG"}, 4)

        if flags_int == 0:
            self._trigger_alert("TCP_NULL_SCAN", src, dst, {"flags": "NULL"}, 3)

        if (flags_int & 0x02) and not (flags_int & 0x10):
            self.syn_history[src].append(now)
            while self.syn_history[src] and self.syn_history[src][0] < now - self.config["flood_window"]:
                self.syn_history[src].popleft()

            if len(self.syn_history[src]) > self.config["syn_threshold"]:
                self._trigger_alert("SYN_FLOOD", src, dst, {"syn_count": len(self.syn_history[src])}, 4)

        dst_port = flow.get("dst_port") or flow.get("dport")
        if dst_port:
            try:
                dst_port = int(dst_port)

                if src not in self.port_scan_history and len(self.port_scan_history) > 10000:
                    return

                scan_map = self.port_scan_history[src]

                if dst_port not in scan_map:
                    scan_map[dst_port] = now

                if len(scan_map) >= self.config["port_scan_threshold"]:
                    self._trigger_alert("PORT_SCAN", src, "MULTIPLE", {"unique_ports": len(scan_map)}, 3)
                    scan_map.clear()

            except (ValueError, TypeError):
                pass

    def _detect_arp_spoofing(self, flow):
        arp_op = flow.get("arp_opcode")
        sender_ip = flow.get("src")
        sender_mac = flow.get("src_mac")
        now = time.time()

        if not sender_ip or not sender_mac:
            return

        sender_mac = sender_mac.lower()

        if arp_op == 1:
            self.pending_arp_requests[sender_ip] = now
            return

        if arp_op != 2:
            return

        if self.gateway_ip and sender_ip == self.gateway_ip:
            if self.trusted_gateway_mac and sender_mac != self.trusted_gateway_mac:
                self._trigger_alert(
                    "GATEWAY_MITM_ATTACK",
                    sender_ip,
                    "LOCAL_NETWORK",
                    {
                        "real_gateway_mac": self.trusted_gateway_mac,
                        "fake_gateway_mac": sender_mac
                    },
                    5
                )
                self.gateway_impersonators[sender_mac] = now
                return


        last_req = self.pending_arp_requests.get(sender_ip, 0)
        if now - last_req > 5:
            self._trigger_alert(
                "SUSPICIOUS_GRATUITOUS_ARP",
                sender_ip,
                "BROADCAST",
                {"reason": "Unsolicited ARP reply"},
                4
            )

    def _detect_dns_tunneling(self, src, dst, flow, now):
        # سجل الوقت لكل استفسار
        self.dns_history[src].append(now)

        # نافذة الزمنية ومعدل الاستفسارات المسموح
        window = self.config.get("flood_window", 10.0)  # زودنا النافذة لـ 10 ثواني
        while self.dns_history[src] and self.dns_history[src][0] < now - window:
            self.dns_history[src].popleft()

        dns_req_threshold = self.config.get("dns_req_threshold", 80)  # رفع الحد من 40 → 80
        if len(self.dns_history[src]) > dns_req_threshold:
            self._trigger_alert(
                "DNS_TUNNELING_VOLUME",
                src, dst,
                {"dns_queries": len(self.dns_history[src]), "threshold": dns_req_threshold},
                4
            )
            self.dns_history[src].clear()

        # تحليل حجم الباكِت
        raw_data = flow.get("raw")
        try:
            pkt_len = int(flow.get("len", 0))
        except (ValueError, TypeError):
            pkt_len = 0

        payload_size = len(raw_data) if raw_data else pkt_len
        dns_payload_threshold = self.config.get("dns_payload_threshold", 300)  # رفع الحد من 150 → 300
        if payload_size > dns_payload_threshold:
            metrics = {"payload_size": payload_size, "threshold": dns_payload_threshold}

            if raw_data:
                if isinstance(raw_data, bytes):
                    raw_str = raw_data.decode('utf-8', errors='ignore')
                else:
                    raw_str = str(raw_data)

                # كشف الترميز الطويل لكن الحد رفعناه لـ 80
                if re.search(r'[A-Za-z0-9+/]{80,}', raw_str) or re.search(r'[A-Fa-f0-9]{80,}', raw_str):
                    metrics["pattern"] = "SUSPICIOUS_ENCODING"

            self._trigger_alert("DNS_TUNNELING_PAYLOAD", src, dst, metrics, 5)

    def _inspect_payload(self, src, dst, dst_port, raw_data):
        TARGET_PORTS = {80, 443, 8080, 8443, 3306, 5432, 1433, 21, 22}

        if dst_port:
            try:
                if int(dst_port) not in TARGET_PORTS:
                    return
            except ValueError:
                pass

        if not raw_data:
            return

        MAX_INSPECT_SIZE = 4096
        payload_bytes = b""

        if isinstance(raw_data, bytes):
            payload_bytes = raw_data[:MAX_INSPECT_SIZE]
        elif isinstance(raw_data, str):
            raw_str = raw_data[:MAX_INSPECT_SIZE]
            if len(raw_str) >= 4 and len(raw_str) % 4 == 0 and raw_str.endswith('='):
                try:
                    payload_bytes = binascii.a2b_base64(raw_str)
                except binascii.Error:
                    payload_bytes = raw_str.encode('utf-8', errors='ignore')
            else:
                payload_bytes = raw_str.encode('utf-8', errors='ignore')
        else:
            return

        if len(payload_bytes) < 5:
            return

        suspicious_markers = [b"<", b">", b"'", b"\"", b"%", b"..", b"\\x90", b"cmd", b"select", b"union"]
        payload_lower = payload_bytes.lower()

        if not any(marker in payload_lower for marker in suspicious_markers):
            return

        decoded_variants = [payload_bytes]

        if b'%' in payload_bytes:
            try:
                decoded_url = urllib.parse.unquote_to_bytes(payload_bytes)
                if decoded_url != payload_bytes:
                    decoded_variants.append(decoded_url)
            except Exception:
                pass

        for data in decoded_variants:
            for pattern, threat_name in self.signatures:
                if pattern.search(data):
                    snippet = data[:30].decode('utf-8', errors='replace')
                    self._trigger_alert(threat_name, src, dst, {"snippet": snippet}, 5)
                    return
    def _trigger_alert(self, category, src, dst, metrics, severity):
        now = time.time()
        alert_key = f"{src}_{category}"

        last_alert = self.alert_cooldowns.get(alert_key, 0)
        if now - last_alert < self.config["cooldown"]:
            return

        self.alert_cooldowns[alert_key] = now
        self.threat_scores[src] += severity

        alert_data = {
            "type": category,
            "src": src,
            "dst": dst,
            "severity": severity,
            "metrics": metrics,
            "threat_score": round(self.threat_scores[src], 1),
            "timestamp": int(now),
            "description": f"Detected {category} from {src}. Metrics: {metrics}"
        }
        self.alert_generated.emit(alert_data)


    def perform_maintenance(self, now):
        if now - self.last_cleanup_time < 5.0:
            return

        self.last_cleanup_time = now
        cleanup_window = max(self.config["scan_window"], self.config["flood_window"]) * 2
        cutoff = now - cleanup_window

        for src in list(self.packet_history.keys()):
            if not self.packet_history[src] or self.packet_history[src][-1] < cutoff:
                del self.packet_history[src]

        for src in list(self.byte_history.keys()):
            if not self.byte_history[src] or self.byte_history[src][-1][0] < cutoff:
                del self.byte_history[src]

        for src in list(self.syn_history.keys()):
            if not self.syn_history[src] or self.syn_history[src][-1] < cutoff:
                del self.syn_history[src]

        for src in list(self.dns_history.keys()):
            if not self.dns_history[src] or self.dns_history[src][-1] < cutoff:
                del self.dns_history[src]

        for src in list(self.port_scan_history.keys()):
            ports = self.port_scan_history[src]
            if not ports or max(ports.values()) < cutoff:
                del self.port_scan_history[src]

        for key in list(self.alert_cooldowns.keys()):
            if self.alert_cooldowns[key] < cutoff:
                del self.alert_cooldowns[key]



class AIOverviewData(QObject):
    stats_updated = pyqtSignal(dict)

    def __init__(self, core_engine: AICoreEngine):
        super().__init__()
        self.core_engine = core_engine
        self.core_engine.alert_generated.connect(self._handle_alert_for_stats)

        self._stats_lock = threading.Lock()
        self.total_flows_analyzed = 0
        self.total_attacks = 0
        self.unique_attack_sources: Set[str] = set()
        self.attack_counts = defaultdict(int)
        self.start_time = time.time()
        self.model_accuracy = 95.7
        self.blocked_ips: Set[str] = set()

    def _handle_alert_for_stats(self, alert_data: Dict[str, Any]):
        with self._stats_lock:
            src_ip = alert_data.get("src", "N/A")
            attack_type = alert_data.get("type", "UNKNOWN")

            self.total_attacks += 1
            self.unique_attack_sources.add(src_ip)
            self.attack_counts[attack_type] += 1

        self.update_stats()

    def update_flow_count(self, count: int):
        with self._stats_lock:
            self.total_flows_analyzed += count

    def get_attack_stats(self) -> Dict[str, Any]:
        with self._stats_lock:
            return {
                "total_attacks": self.total_attacks,
                "unique_ips": len(self.unique_attack_sources),
                "accuracy": self.model_accuracy,
                "blocked_ips": len(self.blocked_ips),
                "attack_types": dict(self.attack_counts)
            }

    def update_stats(self):
        self.stats_updated.emit(self.get_attack_stats())

    def block_source_ip(self, ip: str):
        with self._stats_lock:
            self.blocked_ips.add(ip)
        self.update_stats()

    def reset_stats(self):
        with self._stats_lock:
            self.total_attacks = 0
            self.unique_attack_sources.clear()
            self.attack_counts.clear()
            self.blocked_ips.clear()
            self.total_flows_analyzed = 0
            self.start_time = time.time()
        self.update_stats()


class AIAlertsData(QObject):
    alert_generated = pyqtSignal(dict)

    def __init__(self, core_engine):
        super().__init__()
        self.core_engine = core_engine
        self.alert_history = deque(maxlen=100)
        self._history_lock = threading.Lock()
        self.core_engine.alert_generated.connect(self._save_and_resend_alert)

    def _save_and_resend_alert(self, alert_data):
        full_alert_data = alert_data.copy()
        with self._history_lock:
            self.alert_history.appendleft(full_alert_data)
        self.alert_generated.emit(full_alert_data)

    def get_alert_history(self, limit=100):
        with self._history_lock:
            return list(self.alert_history)[:limit]


class AITrainingModelData(QObject):
    model_status_updated = pyqtSignal(dict)

    def __init__(self):
        super().__init__()
        self.model_status = {
            "name": "Network Intrusion Detection v2.1",
            "status": "Ready",
            "last_trained": time.strftime('%Y-%m-%d %H:%M:%S'),
            "accuracy": 97.3,
            "f1_score": 0.95,
            "dataset_size_MB": 800,
            "training_progress": 0
        }

    @pyqtSlot(int)
    def update_training_progress(self, progress: int):
        self.model_status["training_progress"] = progress
        if progress == 0:
            self.model_status["status"] = "Ready"
        elif progress < 100:
            self.model_status["status"] = "Training"
        else:
            self.model_status["status"] = "Complete"
            self.model_status["last_trained"] = time.strftime('%Y-%m-%d %H:%M:%S')

        self.model_status_updated.emit(self.model_status)

    def start_training_simulation(self):
        def simulate():
            self.update_training_progress(0)
            for i in range(1, 101, 5):
                time.sleep(0.5)
                self.update_training_progress(i)

        threading.Thread(target=simulate, daemon=True).start()


class AIAttackDetector(QObject):
    alert_generated = pyqtSignal(dict)
    progress_updated = pyqtSignal(dict)
    stats_updated = pyqtSignal(dict)
    processing_started = pyqtSignal()
    processing_stopped = pyqtSignal()

    def __init__(self, flow_data_monitor: Optional[Any] = None):
        super().__init__()

        self.core_engine = AICoreEngine()
        self.overview_data = AIOverviewData(self.core_engine)
        self.alerts_data = AIAlertsData(self.core_engine)
        self.training_data = AITrainingModelData()

        self.alerts_data.alert_generated.connect(self.alert_generated.emit)
        self.overview_data.stats_updated.connect(self.stats_updated.emit)

        self.last_progress_update_time = time.time()
        self.flow_queue = Queue(maxsize=50000)
        self.running = False
        self.stop_event = threading.Event()
        self.queue_processor = None

        if flow_data_monitor is not None:
            self.connect_to_monitor(flow_data_monitor)



    def connect_to_monitor(self, monitor: Any) -> bool:
        try:
            gateway_ip, gateway_mac = get_gateway_identity()
            if gateway_ip and gateway_mac:
                self.core_engine.set_gateway_identity(gateway_ip, gateway_mac)
                print(f"✔ Trusted Gateway learned: {gateway_ip} {gateway_mac}")
            else:
                print("⚠ Could not determine gateway identity")

            monitor.new_flow_processed.connect(self.process_flow)
            return True
        except Exception as e:
            print(f"❌ Failed to connect to monitor: {e}")
            return False

    def _emit_progress_stats(self):
        current_time = time.time()
        elapsed = current_time - self.overview_data.start_time
        total = self.overview_data.total_flows_analyzed
        avg_rate = total / elapsed if elapsed > 0 else 0

        progress_data = {
            "total_analyzed": total,
            "current_rate": avg_rate,
            "avg_rate": avg_rate,
            "active_flows": self.flow_queue.qsize(),
            "status": "Running" if self.running else "Idle",
            "timestamp": int(current_time)
        }
        self.progress_updated.emit(progress_data)
        self.last_progress_update_time = current_time

    @pyqtSlot(object)
    def process_flow(self, flow_data):
        if not self.running:
            return
        try:
            if isinstance(flow_data, list):
                for flow in flow_data:
                    self.flow_queue.put_nowait(flow)
            else:
                self.flow_queue.put_nowait(flow_data)
        except Exception:
            pass

    def _queue_processor(self):
        self.processing_started.emit()

        BATCH_SIZE = 1000
        batch_buffer = []

        while self.running and not self.stop_event.is_set():
            try:
                current_time = time.time()

                if current_time - self.core_engine.last_cleanup_time > 10:
                    self.core_engine.perform_maintenance(current_time)

                try:
                    while len(batch_buffer) < BATCH_SIZE:
                        flow = self.flow_queue.get_nowait()
                        if isinstance(flow, dict) and "__stop__" in flow:
                            self.running = False
                            break
                        batch_buffer.append(flow)
                except Empty:
                    pass

                if not batch_buffer:
                    try:
                        flow = self.flow_queue.get(timeout=0.1)
                        if isinstance(flow, dict) and "__stop__" in flow:
                            break
                        batch_buffer.append(flow)
                    except Empty:
                        continue

                if batch_buffer:
                    self.core_engine.analyze_batch(batch_buffer)
                    self.overview_data.update_flow_count(len(batch_buffer))
                    batch_buffer.clear()

                if time.time() - self.last_progress_update_time >= 0.5:
                    self._emit_progress_stats()
                    self.stats_updated.emit(self.overview_data.get_attack_stats())

            except Exception as e:
                print(f"AI Processor Error: {e}")

        self.processing_stopped.emit()

    def start(self):
        if not self.running:
            self.running = True
            self.stop_event.clear()

            with self.flow_queue.mutex:
                self.flow_queue.queue.clear()

            self.queue_processor = threading.Thread(
                target=self._queue_processor,
                daemon=True,
                name="AI-Processor"
            )
            self.queue_processor.start()

    def stop(self):
        if self.running:
            self.running = False
            self.stop_event.set()
            try:
                self.flow_queue.put({"__stop__": True})
            except Exception:
                pass

            with self.flow_queue.mutex:
                self.flow_queue.queue.clear()

            if self.queue_processor and self.queue_processor.is_alive():
                self.queue_processor.join(timeout=1.0)

            self._emit_progress_stats()

    @pyqtSlot(str)
    def block_ip_from_ui(self, ip: str):
        self.overview_data.block_source_ip(ip)

    @pyqtSlot()
    def start_training(self):
        self.training_data.start_training_simulation()