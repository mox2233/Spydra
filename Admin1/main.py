import sys
import threading
import json
import hashlib
import traceback
import random
import time
import socket
import logging
import faulthandler
import os
from PyQt5.QtCore import QObject, pyqtSignal, pyqtSlot, Qt, QMetaObject, Q_ARG
from PyQt5.QtCore import QAbstractTableModel, Qt, QModelIndex, QTimer, QPropertyAnimation, QEasingCurve, QSequentialAnimationGroup, QParallelAnimationGroup
from PyQt5.QtGui import QColor, QFont
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGroupBox, QLabel,
    QComboBox, QLineEdit, QPushButton, QTableView, QHeaderView,
    QAbstractItemView, QTabWidget, QMessageBox, QDialog, QGraphicsOpacityEffect
)


from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLineEdit, QComboBox, QTableWidget, QAbstractItemView, QHeaderView, QLabel, QDialog, QFrame, QGroupBox, QTextEdit, QDialogButtonBox, QTableWidgetItem, QMessageBox
import sys
import time
import json
from datetime import datetime
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTabWidget, QLabel, QLineEdit,
    QComboBox, QPushButton, QTableWidget, QTableWidgetItem, QHeaderView,
    QAbstractItemView, QFrame, QGridLayout, QGroupBox, QTextEdit,
    QSplitter, QFormLayout, QCheckBox, QProgressBar, QMessageBox, QFileDialog
)
from PyQt5.QtCore import Qt, pyqtSlot, QPropertyAnimation, QEasingCurve
from PyQt5.QtGui import QColor, QPainter, QBrush, QFont


def fade_in_widget(widget, duration=400, delay=0):
    """Apply a smooth fade-in animation to a widget."""
    effect = QGraphicsOpacityEffect(widget)
    widget.setGraphicsEffect(effect)
    effect.setOpacity(0.0)
    anim = QPropertyAnimation(effect, b"opacity", widget)
    anim.setStartValue(0.0)
    anim.setEndValue(1.0)
    anim.setDuration(duration)
    anim.setEasingCurve(QEasingCurve.OutCubic)
    if delay > 0:
        QTimer.singleShot(delay, anim.start)
    else:
        anim.start()
    widget._fade_anim = anim
    return anim

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGroupBox, QLabel,
    QTableWidget, QTableWidgetItem, QHeaderView, QAbstractItemView,
    QPushButton, QTabWidget
)
from PyQt5.QtGui import QFont, QColor, QBrush
from PyQt5.QtCore import Qt, QTimer
import logging
import hashlib
import json
from typing import List, Dict, Any
from core import ConnectionsTabController

from collections import deque
from datetime import datetime
from typing import List, Dict, Optional, Any
import csv
import sqlite3
from PyQt5 import QtWidgets, QtGui, QtCore
from datetime import datetime
from pathlib import Path
from PyQt5.QtCore import Qt, QTimer, QThread, pyqtSignal
from flask import Flask, jsonify, request
from win10toast import ToastNotifier
from winotify import Notification
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QTabWidget,
    QLabel, QPushButton, QTableWidget, QHeaderView, QGridLayout, QFrame,
    QFormLayout, QSpinBox, QComboBox, QDateEdit, QTextEdit, QAbstractItemView,
    QAbstractScrollArea, QTableWidgetItem, QStatusBar, QMessageBox, QSplitter,
    QStackedWidget, QCheckBox, QLineEdit, QFileDialog, QGroupBox, QProgressBar,
    QTreeWidget, QScrollArea, QMenu, QDialog, QListWidget
)
from ai import AIAttackDetector
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem, QHeaderView,
    QAbstractItemView, QHBoxLayout, QPushButton, QMenu, QComboBox,
    QFrame, QLabel, QToolButton, QFileDialog, QMessageBox
)
from PyQt5.QtGui import QFont, QColor, QBrush, QIcon
from PyQt5.QtCore import Qt, QTimer, QSettings
from PyQt5.QtGui import (
    QFont, QColor, QPalette, QIcon, QLinearGradient, QBrush, QPainter, QPen,
    QPixmap, QMovie, QTextCharFormat, QSyntaxHighlighter
)
from PyQt5.QtCore import (
    QObject, pyqtSignal, Qt, QTimer, QDate, QUrl, QPoint, QSize, QRect,
    QRectF, QDateTime, QByteArray, QPropertyAnimation, QRegExp
)
from PyQt5.QtNetwork import QNetworkAccessManager, QNetworkRequest, QNetworkReply
from PyQt5.QtChart import (
    QChart, QChartView, QLineSeries, QValueAxis, QDateTimeAxis
)
from threads import ThreadManager

from PyQt5.QtSvg import QSvgRenderer
from PyQt5.QtGui import QPainterPath
from pyqtgraph import PlotWidget
import numpy as np
import pyqtgraph as pg
from database import (
    init_db, get_alerts, get_devices, save_flow, get_connections,
    DatabaseManager
)
from core import (
    DatabaseManager as CoreDatabaseManager,
    FlowProcessor, AIDetector, ServerManager, LogsTabController
)
from typing import Optional, Union
from functools import partial
from PyQt5.QtWidgets import QSizePolicy
import requests
import multiprocessing
import sys
import traceback
from PyQt5.QtWidgets import QApplication, QMessageBox
from PyQt5.QtGui import QPalette, QColor
from PyQt5.QtCore import Qt
from core import NetworkMonitor

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QFrame, QHBoxLayout, QProgressBar
from PyQt5.QtGui import QFont, QColor, QLinearGradient, QBrush, QPainter
from PyQt5.QtCore import Qt, QTimer, QRectF
from typing import TYPE_CHECKING
from core import ConnectionsTabController
import base64
if TYPE_CHECKING:
    from core import LogsTabController
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, QTableWidgetItem,
    QPushButton, QHeaderView, QAbstractItemView, QMenu, QAction,
    QLineEdit, QComboBox, QLabel, QProgressBar, QScrollArea, QFrame,
    QFileDialog, QMessageBox
)
from PyQt5.QtCore import Qt, QTimer, QEvent, QSize, QSettings
from PyQt5.QtGui import (
    QColor, QBrush, QFont, QClipboard, QKeySequence, QKeyEvent
)

import csv
import random
from datetime import datetime
from PyQt5.QtCore import (
    Qt, QTimer, QSize, QDateTime, QRegExp,
)
from PyQt5.QtGui import (
    QIcon, QBrush, QColor, QFont, QPainter, QPen, QTextCharFormat, QSyntaxHighlighter
)
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QTableWidget, QHeaderView,
    QTableWidgetItem, QAbstractItemView, QPushButton, QComboBox, QMenu,
    QMessageBox, QDialog, QFormLayout, QGroupBox, QFrame, QProgressBar,
    QFileDialog,
)
from PyQt5.QtChart import (
    QChartView, QChart, QLineSeries, QDateTimeAxis, QValueAxis,
)
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, QTableWidgetItem,
    QPushButton, QHeaderView, QAbstractItemView, QMenu, QAction,
    QLineEdit, QComboBox, QLabel, QProgressBar, QFrame,
    QFileDialog, QMessageBox
)
from PyQt5.QtCore import Qt, QTimer, QSettings
from PyQt5.QtGui import QColor, QBrush, QFont, QClipboard, QKeySequence
import logging
from typing import Dict, List
import csv
import json
from datetime import datetime

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, QTableWidgetItem,
    QPushButton, QHeaderView, QAbstractItemView, QMenu, QAction,
    QLineEdit, QComboBox, QLabel, QProgressBar, QFrame,
    QFileDialog, QMessageBox
)
from PyQt5.QtCore import Qt, QTimer, QSettings
from PyQt5.QtGui import QColor, QBrush, QFont, QClipboard, QKeySequence
import logging
from typing import Dict, List
import csv
import json
from datetime import datetime
faulthandler.enable()


def handle_exception(exc_type, exc_value, exc_traceback):
    """Handles uncaught exceptions in the application."""


    if issubclass(exc_type, KeyboardInterrupt):
        sys.__excepthook__(exc_type, exc_value, exc_traceback)
        return

    traceback_details = ''.join(traceback.format_exception(exc_type, exc_value, exc_traceback))

    if not exc_traceback:
        traceback_details += "\n📌 Current stack (debug info):\n"
        traceback_details += ''.join(traceback.format_stack())

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    error_message = f"[{timestamp}] ⚠️ Unexpected error occurred:\n\n{traceback_details}"


    with open("app_error.log", "a", encoding="utf-8") as log_file:
        log_file.write(error_message + "\n" + ("-" * 120) + "\n")


    print("\n" + "=" * 120)
    print("🚨 Unexpected Error Detected 🚨")
    print(error_message.strip())
    print("📁 A copy of the error has been saved to: app_error.log")
    print("=" * 120 + "\n")


    def show_error_dialog():
        error_dialog = QMessageBox()
        error_dialog.setIcon(QMessageBox.Critical)
        error_dialog.setWindowTitle("Application Error")
        error_dialog.setText("An unexpected error occurred in the application.")
        error_dialog.setDetailedText(error_message)
        error_dialog.setStandardButtons(QMessageBox.Ok)
        error_dialog.exec_()

    QTimer.singleShot(0, show_error_dialog)



sys.excepthook = handle_exception

def anonymize_ip(ip: str) -> str:
    """Hide IP using SHA-256 with 8-character shortening"""
    if not ip or not isinstance(ip, str):
        return "unknown"
    return hashlib.sha256(ip.encode("utf-8")).hexdigest()[:8]


def normalize_protocol(proto: str) -> str:
    """Standardize protocol name"""
    if not proto:
        return "TCP"
    proto = proto.upper()
    if proto in ("TCP", "UDP", "ICMP", "HTTP", "HTTPS", "DNS"):
        return proto
    return "OTHER"




class DataFetcher(QObject):
    """
    كلاس مركزي للاتصال بالسيرفر وإدارة طلبات الشبكة.

    هذا الكلاس يُعتبر الجسر الرئيسي بين الواجهة الأمامية والخلفية، ويضمن:
    - اتصال آمن وموثوق بالسيرفر
    - معالجة موحدة لجميع طلبات API
    - إدارة فعالة للأخطاء وحالة التحميل
    - توافق كامل مع كلاسات الواجهة الأمامية (مثل TrafficGraphSubTab)

    الميزات الرئيسية:
    - إعادة المحاولة التلقائية مع زيادة زمنية تدريجية
    - تخزين مؤقت للبيانات التي لا تتغير بسرعة
    - واجهة موحدة لجميع طلبات المراقبة
    - معالجة دقيقة لأنواع الأخطاء المختلفة
    - توثيق كامل للطلبات والاستجابات
    """


    alerts_fetched = pyqtSignal(list)
    devices_fetched = pyqtSignal(list)
    devices_updated = pyqtSignal(list)
    agents_updated = pyqtSignal(list)
    connections_fetched = pyqtSignal(list)
    logs_fetched = pyqtSignal(dict)
    agents_fetched = pyqtSignal(list)
    active_agents_updated = pyqtSignal(list)
    system_insights_fetched = pyqtSignal(dict)
    active_connections_fetched = pyqtSignal(list)
    policy_applied_result = pyqtSignal(dict)
    policy_tested_result = pyqtSignal(dict)

    top_talkers_fetched = pyqtSignal(list)
    protocol_distribution_fetched = pyqtSignal(dict)
    traffic_graph_fetched = pyqtSignal(dict)
    packets_fetched = pyqtSignal(list)
    traffic_rate_fetched = pyqtSignal(dict)
    command_result_fetched = pyqtSignal(dict)

    loading_started = pyqtSignal(str)
    loading_finished = pyqtSignal(str)
    error_occurred = pyqtSignal(str, str)
    request_succeeded = pyqtSignal(str)
    #  إشارات جديدة لبدء وإيقاف التقاط الحزم
    capture_started = pyqtSignal(bool, str)
    capture_stopped = pyqtSignal(bool, str)
    interfaces_fetched = pyqtSignal(list)

    CACHE_TTL = {
        "agents": 30,
        "devices": 30,
        "active_agents": 10,
        "top_talkers": 5,
        "protocol_distribution": 5,
        "traffic_rate": 1,
        "packets": 1,
        "connections": 5,
        "alerts": 5,
        "logs": 10,
        "system_insights": 3
    }

    MAX_RETRIES = {
        "network": 3,
        "server": 2
    }

    INITIAL_RETRY_DELAY = 0.5
    MAX_RETRY_DELAY = 5.0
    def __init__(self, parent=None, base_url="http://127.0.0.1:5000", timeout=10000):
        """
        :param parent: الكائن الأصل (لـ QObject)
        :param base_url: عنوان السيرفر الأساسي
        :param timeout: مهلة الطلب بالمللي ثانية
        """
        super().__init__(parent)

        # تهيئة المكونات الأساسية
        self.nam = QNetworkAccessManager()
        self.nam.finished.connect(self.handle_response)
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout

        # إدارة الطلبات النشطة
        self.active_requests = {}
        self.request_retries = {}
        self.last_request_time = {}

        # التخزين المؤقت
        self.cache = {}
        self.cache_timestamps = {}

        # إدارة الأخطاء
        self.error_counts = {}
        self.last_error_time = {}

        # تكوين إضافي
        self.is_connected = False
        self.connection_check_timer = QTimer(self)
        self.connection_check_timer.setInterval(5000)
        self.connection_check_timer.timeout.connect(self.check_server_connection)
        self.connection_check_timer.start()
        self._connect_signals()
        QTimer.singleShot(5000, self.check_server_connection)
        print(f"✅ DataFetcher initialized with base URL: {self.base_url}")

    def get(self, endpoint: str):
        """
        دالة عامة لإرسال طلب GET إلى السيرفر وإرجاع البيانات كـ dict
        """
        try:
            url = f"{self.base_url}{endpoint}"
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"❌ [DataFetcher.get] Error fetching {endpoint}: {e}")
            return None

    def _connect_signals(self):
        """ربط الإشارات الداخلية لتجنب فقدان الاتصالات"""
        self.devices_fetched.connect(self.devices_updated)
        self.agents_fetched.connect(self.agents_updated)


        self.error_occurred.connect(self._handle_error_display)

    def wait_until_server_ready(self, timeout: int = 10, max_retries: int = 5, backoff_factor: float = 1.5):
        from PyQt5.QtCore import QEventLoop, QTimer, QUrl
        from PyQt5.QtNetwork import QNetworkAccessManager, QNetworkRequest, QNetworkReply

        temp_nam = QNetworkAccessManager()
        url = QUrl(f"{self.base_url}/api/ping")
        attempt = 1
        delay = 1000

        print(f"⏳ Checking if server is ready at {url.toString()} ...")

        while True:
            loop = QEventLoop()
            timer = QTimer()
            timer.setSingleShot(True)
            timer.timeout.connect(loop.quit)

            request = QNetworkRequest(url)
            reply = temp_nam.get(request)
            reply.finished.connect(loop.quit)

            timer.start(timeout * 1000)
            loop.exec_()

            if reply.isFinished() and reply.error() == QNetworkReply.NoError:
                print(f"✅ Server is ready! (Attempt {attempt})")
                reply.deleteLater()
                return True

            reply.deleteLater()

            print(f"⚠️ [Attempt {attempt}] Server not ready yet.")

            if max_retries > 0 and attempt >= max_retries:
                print(f"❌ Server not ready after {attempt} attempts.")
                return False

            attempt += 1

            delay_loop = QEventLoop()
            QTimer.singleShot(int(delay), delay_loop.quit)
            delay_loop.exec_()

            delay = min(delay * backoff_factor, 10000)
    def fetch_alerts(self):
        """طلب التنبيهات من السيرفر"""
        self._make_request("/api/alerts", "GET", tag="alerts")

    def fetch_devices(self):
        """طلب أجهزة الشبكة من السيرفر"""
        self._make_request("/api/devices", "GET", tag="devices")

    def fetch_connections(self):
        """طلب اتصالات الشبكة من السيرفر"""
        self._make_request("/api/connections", "GET", tag="connections")

    def fetch_logs(self):
        """طلب سجلات النظام من السيرفر"""
        self._make_request("/api/logs", "GET", tag="logs")

    def fetch_agents(self):
        """طلب معلومات الوكلاء من السيرفر"""
        self._make_request("/api/agents", "GET", tag="agents")

    def fetch_active_agents(self):
        """طلب الوكلاء النشطين من السيرفر"""
        self._make_request("/api/agents/active", "GET", tag="active_agents")

    def fetch_top_talkers(self, limit=10):
        """طلب أفضل المتحدثين من السيرفر"""
        self._make_request(f"/api/monitor/top_talkers?limit={limit}", "GET", tag="top_talkers")

    @pyqtSlot(dict)
    def refresh_packets(self, params=None):
        if QThread.currentThread() != self.thread():
            QTimer.singleShot(0, lambda: self._fetch_packets_safe(params))
        else:
            self._fetch_packets_safe(params)

    @pyqtSlot(dict)
    def _fetch_packets_safe(self, params=None):
        try:
            if QThread.currentThread() != self.thread():
                QTimer.singleShot(0, lambda: self.fetch_packets(params=params))
            else:
                self.fetch_packets(params=params)
        except Exception as e:
            print(f"[DataFetcher] Error in _fetch_packets_safe: {e}")

    def fetch_packets(self, filter_string: str = "", limit: int = 100, params: dict = None):
        try:
            if params:
                filter_string = params.get("filter", filter_string)
                limit = params.get("limit", limit)

            endpoint = "/api/monitor/packets"
            query_params = []

            if filter_string:
                from PyQt5.QtCore import QUrl
                encoded_filter = QUrl.toPercentEncoding(filter_string).data().decode()
                query_params.append(f"filter={encoded_filter}")

            query_params.append(f"limit={limit}")

            if query_params:
                endpoint += "?" + "&".join(query_params)

            QTimer.singleShot(0, lambda: self._make_request(endpoint, "GET", tag="packets"))
        except Exception as e:
            print(f"[DataFetcher] Error in fetch_packets: {e}")

    def fetch_protocol_distribution(self):
        """طلب توزيع البروتوكولات من السيرفر"""
        self._make_request("/api/monitor/protocol_distribution", "GET", tag="protocol_distribution")

    def fetch_network_interfaces(self) -> None:
        """طلب قائمة واجهات الشبكة من السيرفر (النتيجة تجي عبر الإشارة interfaces_fetched)"""
        self._make_request("/api/monitor/interfaces", "GET", tag="interfaces")

    def fetch_active_connections(self):
        """طلب الاتصالات النشطة من السيرفر"""
        self._make_request("/api/active_connections", "GET", tag="active_connections")

    def fetch_system_insights(self):
        """
        🔹 جلب بيانات النظام والشبكة من السيرفر
        تستخدم النظام الموحد لطلبات DataFetcher (آمن وسريع)
        """
        self._make_request("/api/system/insights", method="GET", tag="system_insights")

    def _validate_capture_inputs(self, mode: str, agent: Optional[str]) -> None:
        """
        Validates the input parameters for the start_capture request.
        Raises ValueError on invalid input.
        """
        if not isinstance(mode, str) or mode not in ["local", "remote"]:
            raise ValueError(f"Invalid mode value: {mode}")

        if mode == "remote" and not agent:
            raise ValueError("The 'agent' parameter is required for remote capture mode.")

    def fetch_start_capture(self, mode: str = "local", agent: Optional[str] = None,
                            iface: str = "eth0", bpf_filter: str = "") -> None:

        try:
            # Validate inputs
            self._validate_capture_inputs(mode, agent)

            payload = {
                "mode": mode,
                "agent": agent,
                "iface": iface,
                "bpf_filter": bpf_filter
            }

            print(f"Sending start_capture request → {payload}")
            self._make_request(
                endpoint="/api/monitor/start",
                method="POST",
                data=payload,
                tag="start_capture"
            )

        except ValueError as ve:
            error_msg = f"Capture input error: {ve}"
            print(f"⚠️ {error_msg}")
            self.error_occurred.emit("input_validation", error_msg)

        except Exception as e:
            error_msg = f"Failed to send start_capture request: {e}"
            print(f"⚠️ {error_msg}")
            self.error_occurred.emit("capture", error_msg)

    def fetch_stop_capture(self) -> None:

        try:
            print("📤 Sending stop_capture request ...")
            self._make_request(
                endpoint="/api/monitor/stop",
                method="POST",
                tag="stop_capture"
            )
        except Exception as e:
            error_msg = f"⚠️ Failed to send stop_capture request: {e}"
            print(error_msg)
            self.error_occurred.emit("capture", error_msg)

    def fetch_traffic_graph(self):
        """طلب بيانات رسم الترافيك اللحظي"""
        self._make_request("/api/monitor/traffic_graph", "GET", tag="traffic_graph")

    def fetch_traffic_rate(self):
        """طلب معدل ترافيك الشبكة اللحظي"""
        self._make_request("/api/monitor/traffic_rate", "GET", tag="traffic_rate")


    def get_protocol_distribution(self):
        """اسم بديل للواجهة الأمامية (يستخدم fetch_protocol_distribution)"""
        self.fetch_protocol_distribution()

    def get_top_talkers(self, limit=10):
        """اسم بديل للواجهة الأمامية (يستخدم fetch_top_talkers)"""
        self.fetch_top_talkers(limit=limit)

    def get_traffic_rate(self):
        """اسم بديل للواجهة الأمامية (يستخدم fetch_traffic_rate)"""
        self.fetch_traffic_rate()

    def send_policy_to_server(self, policy_text: str, target_devices: list, policy_type: str):
        """
        إرسال سياسة (نص YAML) إلى الخادم لتنفيذها ('apply') أو اختبارها ('test') أو حفظها ('save').

        :param policy_type: 'apply', 'test', 'save'
        :param target_devices: قائمة الأجهزة/المجموعات المستهدفة (للتطبيق)
        """
        endpoint_map = {
            "apply": "/api/policies/apply",
            "test": "/api/policies/test",
            "save": "/api/policies/save",
        }

        payload = {
            "policy_content": policy_text,
            "target_devices": target_devices
        }

        self._make_request(
            endpoint=endpoint_map.get(policy_type, "/api/policies/apply"),
            method="POST",
            data=payload,
            tag=f"policy_{policy_type}"
        )

    def send_remote_command(self, target: str, command: str, command_type: str):
        payload = {
            "agent_id": target,
            "command_type": command_type,
            "parameters": command,
            "source_user": "Frontend",
            "timestamp": time.time()
        }

        self._make_request(
            endpoint="/api/commands/new",
            method="POST",
            data=payload,
            tag="remote_command"
        )

    def fetch_applied_policies(self):

        self._make_request("/api/policies/applied", "GET", tag="applied_policies")

    def _normalize_response(self, tag: str, json_data: Union[list, dict]) -> Union[list, dict]:
        if tag == "protocol_distribution":
            result = {}
            if isinstance(json_data, dict):
                for k, v in json_data.items():
                    try:
                        result[str(k)] = int(v) if not isinstance(v, dict) else 0
                    except:
                        result[str(k)] = 0
            elif isinstance(json_data, list):
                for item in json_data:
                    if isinstance(item, dict):
                        k = str(item.get("protocol", "Unknown"))
                        try:
                            result[k] = int(item.get("count", 0))
                        except:
                            result[k] = 0
            return result

        if tag == "top_talkers":
            if not isinstance(json_data, list): return []
            result = []
            for talker in json_data:
                if isinstance(talker, dict):
                    try:
                        result.append({
                            "ip": str(talker.get("ip", "Unknown")),
                            "bytes": int(talker.get("bytes", 0)),
                            "rank": int(talker.get("rank", 0))
                        })
                    except:
                        continue
            return result

        if tag == "traffic_rate":
            if not isinstance(json_data, dict): return {"rate_bps": 0, "timestamp": ""}
            rate_val = json_data.get("rate_bps", 0)
            if isinstance(rate_val, dict): rate_val = rate_val.get("rate_bps", 0)
            try:
                final_rate = int(rate_val)
            except:
                final_rate = 0
            return {"rate_bps": final_rate, "timestamp": str(json_data.get("timestamp", ""))}

        if tag == "traffic_graph":
            if not isinstance(json_data, dict): return {"timestamps": [], "bytes": []}
            return {
                "timestamps": list(json_data.get("timestamps", [])),
                "bytes": list(json_data.get("bytes", []))
            }

        if tag in ["connections", "agents", "active_agents", "alerts", "devices", "packets"]:
            if not isinstance(json_data, list): return []

            if tag == "packets":
                for item in json_data:
                    if isinstance(item, dict):
                        item.setdefault("src", "0.0.0.0")
                        item.setdefault("dst", "0.0.0.0")
                        item.setdefault("proto", "TCP")
                        item.setdefault("len", 0)
                        item.setdefault("type", "Data")
                        item.setdefault("flags", "-")
                        item.setdefault("ttl", "N/A")
                        item.setdefault("window", "N/A")
                        item.setdefault("src_port", "-")
                        item.setdefault("dst_port", "-")
                        item.setdefault("raw", "")
                return json_data

            return json_data

        if tag in ["system_insights", "logs"]:
            return json_data if isinstance(json_data, dict) else {}

        return json_data
    def _is_cache_valid(self, tag: str) -> bool:
        """التحقق من صلاحية البيانات المخزنة مؤقتاً"""
        if tag not in self.cache_timestamps:
            return False

        ttl = self.CACHE_TTL.get(tag, 5)
        elapsed = time.time() - self.cache_timestamps[tag]
        return elapsed < ttl

    def _get_from_cache(self, tag: str) -> Optional[Union[list, dict]]:
        """استرجاع البيانات من التخزين المؤقت إذا كانت صالحة"""
        if self._is_cache_valid(tag) and tag in self.cache:
            print(
                f"📦 Cache hit for {tag} (valid for {self.CACHE_TTL[tag] - (time.time() - self.cache_timestamps[tag]):.1f}s)")
            return self.cache[tag]
        return None

    def _store_in_cache(self, tag: str, data: Union[list, dict]):
        """تخزين البيانات في الذاكرة المؤقتة"""
        self.cache[tag] = data
        self.cache_timestamps[tag] = time.time()
        print(f" Cached data for {tag}")


    def check_server_connection(self):
        """التحقق من اتصال السيرفر بشكل دوري"""
        # تجنب إرسال طلب إذا كان هناك طلب اتصال جارٍ
        if "connection_check" in self.active_requests:
            return


        self._make_request("/api/ping", "GET", tag="connection_check", internal=True)

    def _handle_connection_status(self, is_connected: bool):
        """معالجة حالة الاتصال بالسيرفر"""
        if is_connected != self.is_connected:
            self.is_connected = is_connected
            status = "connected" if is_connected else "disconnected"
            print(f" Server connection status: {status}")


            if not is_connected:
                self.error_occurred.emit("connection", "Server is unreachable")
            else:

                self.fetch_agents()
                self.fetch_active_agents()

    # ------------------------------
    # Error Handling
    # ------------------------------
    def _handle_error_display(self, error_type: str, message: str):
        """معالجة عرض أخطاء محددة بناءً على النوع"""
        # تجاهل بعض الأخطاء المتكررة لتجنب إغراق الواجهة
        current_time = time.time()
        if error_type in self.last_error_time:
            # تجنب عرض نفس الخطأ أكثر من مرة كل 5 ثوانٍ
            if current_time - self.last_error_time[error_type] < 5:
                return

        self.last_error_time[error_type] = current_time

        # تصنيف الأخطاء وعرضها بشكل مناسب
        if error_type == "timeout":
            print(f"⏳ Timeout error: {message}")
        elif error_type == "connection":
            print(f"🔌 Connection error: {message}")
        elif error_type == "server":
            print(f"🖥️ Server error: {message}")
        else:
            print(f"⚠️ General error ({error_type}): {message}")

        self.error_occurred.emit(error_type, message)

    def _make_request(self, endpoint, method="GET", data=None, tag=None, internal=False, retry_count=0):
        current_time = time.time()

        # تقليل وقت الانتظار للبيانات الحية لضمان التحديث اللحظي
        throttle_limit = 0.2 if tag in ["packets", "traffic_rate", "traffic_graph"] else 2.0

        if tag and tag in self.last_request_time:
            if current_time - self.last_request_time[tag] < throttle_limit:
                return

        self.last_request_time[tag] = current_time

        # إلغاء الكاش تماماً للباكجات والترافيك لضمان جلب بيانات حقيقية
        if method == "GET" and tag and tag in self.CACHE_TTL:
            if tag not in ["packets", "traffic_rate", "traffic_graph"]:
                cached_data = self._get_from_cache(tag)
                if cached_data is not None:
                    self._emit_cached_data(tag, cached_data)
                    return

        try:
            url = QUrl(f"{self.base_url}/{endpoint.lstrip('/')}")
            if not url.isValid():
                self.error_occurred.emit("url", f"Invalid URL: {url.toString()}")
                return

            request = QNetworkRequest(url)
            request.setHeader(QNetworkRequest.UserAgentHeader, "NetworkMonitor/1.0")

            if method in ["POST", "PUT"]:
                request.setHeader(QNetworkRequest.ContentTypeHeader, "application/json")

            if method == "GET":
                reply = self.nam.get(request)
            elif method == "POST":
                json_data = json.dumps(data or {}).encode("utf-8")
                reply = self.nam.post(request, json_data)
            elif method == "PUT":
                json_data = json.dumps(data or {}).encode("utf-8")
                reply = self.nam.put(request, json_data)
            elif method == "DELETE":
                reply = self.nam.deleteResource(request)
            else:
                return

            full_tag = tag or endpoint
            reply.setProperty("tag", full_tag)
            reply.setProperty("retry_count", retry_count)
            reply.setProperty("internal", internal)

            timer = QTimer()
            timer.setSingleShot(True)
            timer.timeout.connect(lambda: self._handle_timeout(reply))
            timer.start(self.timeout)

            self.active_requests[reply] = {
                "timer": timer,
                "start_time": current_time,
                "retry_count": retry_count
            }

            if not internal:
                self.loading_started.emit(full_tag)

        except Exception as e:
            self.error_occurred.emit("request", str(e))

    def _handle_timeout(self, reply):
        tag = reply.property("tag") or "unknown"
        retry_count = reply.property("retry_count") or 0
        internal = reply.property("internal") or False

        reply.abort()

        if reply in self.active_requests:
            del self.active_requests[reply]

        if self._should_retry(tag, retry_count, "timeout"):
            self._retry_request(tag, retry_count + 1)
            return

        error_msg = f"Timeout while waiting for response from {tag}"

        if not internal:
            if tag == "start_capture":
                self.capture_started.emit(False, error_msg)
            elif tag == "stop_capture":
                self.capture_stopped.emit(False, error_msg)

            self.error_occurred.emit("timeout", error_msg)
            self.loading_finished.emit(tag)

        print(f"⏱️ {error_msg}")

    def _should_retry(self, tag: str, retry_count: int, error_type: str) -> bool:
        max_retries = self.MAX_RETRIES.get("server", 2) if error_type == "server" else self.MAX_RETRIES.get("network",
                                                                                                            3)

        if tag in ["connection_check", "start_capture", "stop_capture"]:
            return False

        return retry_count < max_retries

    def _retry_request(self, tag: str, retry_count: int):
        """إعادة إرسال الطلب مع تأخير متزايد"""
        # حساب زمن التأخير باستخدام exponential backoff
        delay = min(
            self.INITIAL_RETRY_DELAY * (2 ** retry_count),
            self.MAX_RETRY_DELAY
        )

        print(f"🔄 Retrying {tag} (attempt {retry_count + 1}) in {delay:.2f}s")

        # إعداد مؤقت لإعادة المحاولة
        QTimer.singleShot(int(delay * 1000),
                          lambda: self._recreate_request(tag, retry_count))

    def _recreate_request(self, tag: str, retry_count: int, filter_string: str = ""):
        """إعادة إنشاء الطلب الأصلي"""

        if tag == "packets":
            self.fetch_packets(filter_string=filter_string)
        elif tag == "top_talkers":
            self.fetch_top_talkers()
        elif tag == "protocol_distribution":
            self.fetch_protocol_distribution()
        elif tag == "traffic_rate":
            self.fetch_traffic_rate()
        # أضف باقي التاغات حسب الحاجة

    # ------------------------------
    # Response Handling
    # ------------------------------
    def handle_response(self, reply):
        tag = reply.property("tag") or "unknown"
        retry_count = reply.property("retry_count") or 0
        internal = reply.property("internal") or False

        request_info = self.active_requests.pop(reply, None)
        if request_info and "timer" in request_info:
            request_info["timer"].stop()

        try:
            request_url = reply.url().toString()
            print(f"🌐 Handling response for {tag} | URL={request_url} | Error={reply.error()}")

            if reply.error() != QNetworkReply.NoError:
                print(
                    f"❌ Network error details: Code={reply.error()} | String={reply.errorString()} | URL={request_url}")
                self._handle_network_error(reply, tag, retry_count, internal)
                return

            self._handle_successful_response(reply, tag, internal)

        except Exception as e:
            error_msg = f"Response handling error for {tag}: {str(e)}"
            self.error_occurred.emit("processing", error_msg)
            print(f"❌ {error_msg}")

        finally:
            reply.deleteLater()
            if not internal and tag != "connection_check":
                self.loading_finished.emit(tag)

    def _handle_network_error(self, reply, tag: str, retry_count: int, internal: bool):
        error_code = reply.error()
        error_string = reply.errorString()
        status_code = reply.attribute(QNetworkRequest.HttpStatusCodeAttribute)

        error_type = "network"
        if status_code and 500 <= status_code < 600:
            error_type = "server"
        elif status_code == 404:
            error_type = "client"

        if status_code:
            error_msg = f"HTTP {status_code}: {error_string}"
        else:
            error_msg = f"Network error {error_code}: {error_string}"

        if self._should_retry(tag, retry_count, error_type):
            self._retry_request(tag, retry_count + 1)
            return

        if not internal:
            if tag == "start_capture":
                self.capture_started.emit(False, error_msg)
                self.error_occurred.emit(tag, error_msg)
            elif tag == "stop_capture":
                self.capture_stopped.emit(False, error_msg)
                self.error_occurred.emit(tag, error_msg)
            else:
                self.error_occurred.emit(error_type, error_msg)

            if tag == "connection_check":
                self._handle_connection_status(False)

        print(f"❌ {error_msg}")

    def _handle_successful_response(self, reply, tag: str, internal: bool):
        data = bytes(reply.readAll()).strip()
        if not data:
            print(f"📭 Empty response for {tag}")
            return

        try:
            json_data = json.loads(data.decode("utf-8"))

            if tag in ["connection_check"]:
                self._handle_connection_check(json_data)
            else:
                self._process_api_response(tag, json_data)

        except json.JSONDecodeError as e:
            error_msg = f"JSON decoding failed for {tag}: {str(e)}"
            self.error_occurred.emit("parsing", error_msg)
            print(f"❌ {error_msg}")

    def _handle_connection_check(self, response_data):
        self._handle_connection_status(True)

    def _process_api_response(self, tag: str, json_data: Union[list, dict]):
        try:
            if tag == "start_capture":
                success = self._handle_capture_response(tag, json_data, "started", "Capture started successfully")
                if success:
                    self.request_succeeded.emit(tag)
                    print(f"✅ API Response Processed: {tag}")
                return

            elif tag == "stop_capture":
                success = self._handle_capture_response(tag, json_data, "stopped", "Capture stopped successfully")
                if success:
                    self.request_succeeded.emit(tag)
                    print(f"✅ API Response Processed: {tag}")
                return

            normalized_data = self._normalize_response(tag, json_data)
            self._emit_response(tag, normalized_data)
            self.request_succeeded.emit(tag)
            print(f"✅ API Response Processed: {tag}")

        except Exception as e:
            import traceback
            print(f"❌ ERROR processing API response for {tag}. Exception: {e}")
            traceback.print_exc()
            self.error_occurred.emit(tag, str(e))

    def _handle_capture_response(self, tag: str, json_data: Union[list, dict],
                                 success_status: str, success_message: str) -> bool:
        if isinstance(json_data, dict) and json_data.get("status") == success_status:
            if tag == "start_capture":
                self.capture_started.emit(True, success_message)
            else:
                self.capture_stopped.emit(True, success_message)
            print(f"✅ {success_message}")
            return True
        else:
            error_msg = json_data.get("error", f"Failed to {tag.split('_')[1]} capture")

            if tag == "start_capture":
                self.capture_started.emit(False, error_msg)
            else:
                self.capture_stopped.emit(False, error_msg)

            self.error_occurred.emit(tag, error_msg)
            print(f"❌ {error_msg}")
            return False
    def _emit_response(self, tag: str, data: Union[list, dict]) -> None:
        try:
            signal_map = {
                "agents": self.agents_fetched,
                "active_agents": self.active_agents_updated,
                "alerts": self.alerts_fetched,
                "devices": self.devices_fetched,
                "connections": self.connections_fetched,
                "logs": self.logs_fetched,
                "top_talkers": self.top_talkers_fetched,
                "protocol_distribution": self.protocol_distribution_fetched,
                "traffic_graph": self.traffic_graph_fetched,
                "packets": self.packets_fetched,
                "traffic_rate": self.traffic_rate_fetched,
                "interfaces": self.interfaces_fetched,
                "active_connections": self.active_connections_fetched,
                "system_insights": self.system_insights_fetched,
            }

            if tag in signal_map:
                signal = signal_map[tag]
                if data is None:
                    print(f"⚠️ Emit Warning: Data for '{tag}' is None.")
                    return

                try:
                    signal.emit(data)
                    print(f"✅ Data Emitted: {tag}")
                except Exception as e:
                    print(f"❌ Emit Failure for '{tag}': {e}")
                    import traceback
                    traceback.print_exc()
                return

            elif tag in ["start_capture", "stop_capture"]:
                print(f"⏯ Control Tag Handled: {tag}")
                return

            else:
                print(f"❓ Unknown Tag: {tag}")
                return

        except Exception as e:
            import traceback
            print(f"💥 Emit Error for '{tag}': {e}")
            traceback.print_exc()

    def _emit_cached_data(self, tag: str, data: Union[list, dict, None]):
        try:
            if tag in ["start_capture", "stop_capture"]:
                if isinstance(data, dict):
                    status = data.get("status")
                    if (tag == "start_capture" and status == "started") or \
                            (tag == "stop_capture" and status == "stopped"):
                        success_msg = "Capture started successfully (cached)" if tag == "start_capture" else "Capture stopped successfully (cached)"
                        if tag == "start_capture":
                            self.capture_started.emit(True, success_msg)
                        else:
                            self.capture_stopped.emit(True, success_msg)
                        print(f"✅ Cached Data Emitted: {tag} (Success)")
                    else:
                        error_msg = data.get("error", f"Failed to {tag.split('_')[1]} capture (cached)")
                        if tag == "start_capture":
                            self.capture_started.emit(False, error_msg)
                        else:
                            self.capture_stopped.emit(False, error_msg)
                        self.error_occurred.emit("capture", error_msg)
                        print(f"❌ Cached Data Emitted: {tag} (Error)")
                return

            if data is None:
                data = [] if tag in ["connections", "agents", "active_agents", "alerts", "devices",
                                     "top_talkers", "interfaces"] else {}

            elif not isinstance(data, (list, dict)):
                print(f"⚠️ Cached Data Warning: Invalid type for {tag}")
                data = [] if tag in ["connections", "agents", "active_agents", "alerts", "devices",
                                     "top_talkers", "interfaces"] else {}

            normalized_data = self._normalize_response(tag, data)
            self._emit_response(tag, normalized_data)
            self.request_succeeded.emit(tag)
            print(f"📼 Cached Data Emitted: {tag}")

        except Exception as e:
            print(f"💥 Cache Emit Error for {tag}: {e}")




WINDOW_SIZE = QSize(1200, 800)
MIN_WINDOW_SIZE = QSize(800, 600)
WINDOW_POSITION = QPoint(100, 100)
CSS_PATH = Path(__file__).resolve().parent / "static" / "style.css"


class DashboardTab(QWidget):
    COLOR_PRIMARY = "#00BCD4"
    COLOR_BACKGROUND_DARK = "#1A252F"
    COLOR_CARD_BG = "#1A2539"
    COLOR_TEXT_SECONDARY = "#B0BEC5"
    COLOR_DANGER = "#FF5252"
    COLOR_SUCCESS = "#69F0AE"

    def __init__(self, data_fetcher):
        super().__init__()
        self.data_fetcher = data_fetcher
        self.data_fetcher.system_insights_fetched.connect(self.handle_system_insights)
        self.data_fetcher.loading_started.connect(self.show_loading)
        self.data_fetcher.loading_finished.connect(self.hide_loading)
        self.data_fetcher.error_occurred.connect(self.show_error)

        self.max_points = 100
        self.counter = 0
        self._last_packets, self._last_risk = 0, 0

        self.metric_labels = {}

        self._setup_ui()
        self._setup_timer()
        self.refresh_data()

    def _setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)

        self._create_header(main_layout)
        self._create_metric_cards(main_layout)
        self._create_charts_section(main_layout)
        self._create_performance_group(main_layout)
        self._create_status_controls(main_layout)

        main_layout.addStretch(1)

    def _cleanup(self):
        for view in [getattr(self, 'chart_view', None), getattr(self, 'speed_chart_view', None)]:
            if view:
                view.close()
                view.deleteLater()
        self.timer.stop()

    def closeEvent(self, event):
        self._cleanup()
        super().closeEvent(event)

    def _create_header(self, layout: QVBoxLayout):
        header_layout = QHBoxLayout()

        icon_label = QLabel()
        if os.path.exists("icons/dashboard.png"):
            icon_label.setPixmap(
                QPixmap("icons/dashboard.png").scaled(28, 28, Qt.KeepAspectRatio, Qt.SmoothTransformation))

        title_label = QLabel("Dashboard Overview")
        title_label.setFont(QFont("Segoe UI", 18, QFont.Bold))
        title_label.setStyleSheet(f"color: {self.COLOR_PRIMARY}; letter-spacing: 1px;")

        self.last_update_label = QLabel("Last updated: —")
        self.last_update_label.setStyleSheet(
            f"color: {self.COLOR_TEXT_SECONDARY}; font-style: italic; font-size: 12px;")

        header_layout.addWidget(icon_label, alignment=Qt.AlignLeft)
        header_layout.addWidget(title_label, alignment=Qt.AlignLeft)
        header_layout.addStretch()
        header_layout.addWidget(self.last_update_label, alignment=Qt.AlignRight)

        layout.addLayout(header_layout)

    def create_metric_card(self, title: str, value: str, color: str, icon_str: str = ""):
        card = QWidget()
        card.setObjectName("metric-card")
        card.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        card.setMinimumHeight(130)
        card.setStyleSheet(f"""
            QWidget#metric-card {{
                background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #1a263d, stop:1 #121a2f);
                border-radius: 12px;
                border: 1px solid rgba(255, 255, 255, 0.08);
            }}
            QWidget#metric-card:hover {{
                background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #1f2d47, stop:1 #152038);
                border: 1px solid {color};
            }}
            QLabel#metric-title {{
                color: #aeb9cc;
                font-size: 14px;
                font-weight: 700;
                background: transparent;
                border: none;
            }}
            QLabel#metric-icon {{
                color: {color};
                font-size: 24px;
                background: transparent;
                border: none;
            }}
            QLabel#metric-value {{
                color: {color};
                font-size: 34px;
                font-weight: 900;
                background: transparent;
                border: none;
            }}
        """)

        layout = QVBoxLayout(card)
        layout.setSpacing(12)
        layout.setContentsMargins(20, 16, 20, 16)

        top_layout = QHBoxLayout()
        icon_label = QLabel(icon_str)
        icon_label.setObjectName("metric-icon")
        title_label = QLabel(title)
        title_label.setObjectName("metric-title")
        
        top_layout.addWidget(icon_label)
        top_layout.addWidget(title_label)
        top_layout.addStretch()

        value_label = QLabel(value)
        value_label.setObjectName("metric-value")
        value_label.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        value_label.setWordWrap(True)

        layout.addLayout(top_layout)
        layout.addWidget(value_label)
        layout.addStretch(1)

        return card, value_label

    def create_small_metric_card(self, title: str, value: str, color: str, icon_str: str = ""):
        card = QWidget()
        card.setObjectName("small-metric-card")
        card.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        card.setMinimumHeight(100)
        card.setStyleSheet(f"""
            QWidget#small-metric-card {{
                background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #1a263d, stop:1 #121a2f);
                border-radius: 10px;
                border: 1px solid rgba(255, 255, 255, 0.05);
            }}
            QWidget#small-metric-card:hover {{
                background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #1f2d47, stop:1 #152038);
                border: 1px solid {color};
            }}
            QLabel#small-metric-title {{
                color: #8899b5;
                font-size: 12px;
                font-weight: 600;
                background: transparent;
                border: none;
            }}
            QLabel#small-metric-icon {{
                color: {color};
                font-size: 18px;
                background: transparent;
                border: none;
            }}
            QLabel#small-metric-value {{
                color: {color};
                font-size: 26px;
                font-weight: 800;
                background: transparent;
                border: none;
            }}
        """)

        layout = QVBoxLayout(card)
        layout.setSpacing(8)
        layout.setContentsMargins(16, 12, 16, 12)

        top_layout = QHBoxLayout()
        icon_label = QLabel(icon_str)
        icon_label.setObjectName("small-metric-icon")
        title_label = QLabel(title)
        title_label.setObjectName("small-metric-title")
        
        top_layout.addWidget(icon_label)
        top_layout.addWidget(title_label)
        top_layout.addStretch()

        value_label = QLabel(value)
        value_label.setObjectName("small-metric-value")
        value_label.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)

        layout.addLayout(top_layout)
        layout.addWidget(value_label)
        layout.addStretch(1)

        return card, value_label

    def _create_metric_cards(self, layout: QVBoxLayout):
        grid = QGridLayout()
        grid.setSpacing(18)
        grid.setContentsMargins(0, 0, 0, 10)

        self.alerts_card, self.metric_labels["alerts"] = self.create_metric_card("Total Alerts", "0", self.COLOR_DANGER)
        self.devices_card, self.metric_labels["devices"] = self.create_metric_card("Active Devices", "0", "#40c4ff")
        self.traffic_card, self.metric_labels["traffic"] = self.create_metric_card("Traffic Volume", "0 Mbps", self.COLOR_SUCCESS)
        
        self.flows_card, self.metric_labels["flows"] = self.create_metric_card("Flows / Volume", "0 / 0 MB", "#FFB74D")
        self.cpu_card, self.metric_labels["cpu"] = self.create_metric_card("System CPU", "0%", "#F06292")
        self.memory_card, self.metric_labels["memory"] = self.create_metric_card("System Memory", "0 MB", "#9575CD")

        # Dense 3-column layout
        grid.addWidget(self.alerts_card, 0, 0)
        grid.addWidget(self.devices_card, 0, 1)
        grid.addWidget(self.traffic_card, 0, 2)
        grid.addWidget(self.flows_card, 1, 0)
        grid.addWidget(self.cpu_card, 1, 1)
        grid.addWidget(self.memory_card, 1, 2)

        # Staggered fade-in animations
        cards = [self.alerts_card, self.devices_card, self.traffic_card,
                 self.flows_card, self.cpu_card, self.memory_card]
        for i, card in enumerate(cards):
            fade_in_widget(card, duration=500, delay=80 * i)

        layout.addLayout(grid)

    def _create_performance_group(self, layout: QVBoxLayout):
        perf_group = QGroupBox(" Application & Network Metrics")
        perf_group.setStyleSheet(f"""
            QGroupBox {{
                color: {self.COLOR_PRIMARY};
                font-weight: bold;
                border: 1px solid rgba(0, 188, 212, 0.2);
                border-radius: 12px;
                margin-top: 24px;
                padding: 24px 18px 18px 18px;
                background-color: #0b111e;
            }}
            QGroupBox::title {{
                subcontrol-origin: margin;
                subcontrol-position: top left;
                padding: 6px 18px;
                margin-left: 14px;
                color: #00e5ff;
                font-weight: 700;
                font-size: 13px;
                background-color: #16243d;
                border: 1px solid rgba(0, 188, 212, 0.3);
                border-radius: 8px;
            }}
        """)

        perf_layout = QHBoxLayout(perf_group)
        perf_layout.setSpacing(15)

        self.app_cpu_card, self.metric_labels["app_cpu"] = self.create_small_metric_card("App CPU", "0%", "#F06292")
        self.app_mem_card, self.metric_labels["app_mem"] = self.create_small_metric_card("App Memory", "0 MB", "#9575CD")
        self.app_threads_card, self.metric_labels["app_threads"] = self.create_small_metric_card("Threads", "0", "#FFB74D")
        self.app_latency_card, self.metric_labels["app_latency"] = self.create_small_metric_card("Total Latency", "0 ms", "#FFD54F")

        perf_layout.addWidget(self.app_cpu_card)
        perf_layout.addWidget(self.app_mem_card)
        perf_layout.addWidget(self.app_threads_card)
        perf_layout.addWidget(self.app_latency_card)

        layout.addWidget(perf_group, 0)

    def _create_charts_section(self, layout: QVBoxLayout):
        charts_container = QWidget()
        charts_container.setStyleSheet("background-color: transparent;")
        charts_layout = QHBoxLayout(charts_container)
        charts_layout.setContentsMargins(0, 0, 0, 0)
        charts_layout.setSpacing(22)

        self.packet_series, self.risk_series, self.chart, self.axis_x, self.axis_y = self._create_packet_risk_chart()
        self.upload_series, self.download_series, self.speed_chart, _, speed_axis_y = self._create_speed_chart()

        self.speed_chart.addAxis(QValueAxis(), Qt.AlignBottom)
        self.speed_chart.addAxis(speed_axis_y, Qt.AlignLeft)
        self.upload_series.attachAxis(self.speed_chart.axes(Qt.Horizontal)[0])
        self.upload_series.attachAxis(speed_axis_y)
        self.download_series.attachAxis(self.speed_chart.axes(Qt.Horizontal)[0])
        self.download_series.attachAxis(speed_axis_y)

        self.chart_view = self._create_chart_view(self.chart, min_height=280)
        self.speed_chart_view = self._create_chart_view(self.speed_chart, min_height=280)

        self.chart_view.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.speed_chart_view.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        charts_layout.addWidget(self.chart_view)
        charts_layout.addWidget(self.speed_chart_view)

        layout.addWidget(charts_container, 3)

    def _create_chart_view(self, chart: QChart, min_height: int) -> QChartView:
        chart_view = QChartView(chart)
        chart_view.setRenderHint(QPainter.Antialiasing)
        chart_view.setMinimumHeight(min_height)
        chart_view.setStyleSheet(f"""
            QChartView {{
                border-radius: 14px;
                background-color: {self.COLOR_CARD_BG};
                border: none;
            }}
        """)
        return chart_view

    def _create_packet_risk_chart(self):
        packet_series = QLineSeries()
        packet_series.setName("Packets/sec")
        packet_series.setPen(QPen(QColor("#40c4ff"), 2.5, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))

        risk_series = QLineSeries()
        risk_series.setName("Risk Level (0-100)")
        risk_series.setPen(QPen(QColor(self.COLOR_DANGER), 2.5, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))

        chart = self._configure_base_chart("Network Packets & Risk Level")
        chart.addSeries(packet_series)
        chart.addSeries(risk_series)

        axis_x = self._create_value_axis("Time (s)", "%d")
        axis_y = self._create_value_axis("Packets / Risk", "%d", range_min=0, range_max=5000, tick_count=6)

        chart.addAxis(axis_x, Qt.AlignBottom)
        chart.addAxis(axis_y, Qt.AlignLeft)
        packet_series.attachAxis(axis_x)
        packet_series.attachAxis(axis_y)
        risk_series.attachAxis(axis_x)
        risk_series.attachAxis(axis_y)

        return packet_series, risk_series, chart, axis_x, axis_y

    def _create_speed_chart(self):
        upload_series = QLineSeries()
        upload_series.setName("Upload (Mbps)")
        upload_series.setPen(QPen(QColor(self.COLOR_SUCCESS), 2.5, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))

        download_series = QLineSeries()
        download_series.setName("Download (Mbps)")
        download_series.setPen(QPen(QColor("#29b6f6"), 2.5, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))

        speed_chart = self._configure_base_chart("Network Speed (Upload / Download)")
        speed_chart.addSeries(upload_series)
        speed_chart.addSeries(download_series)

        axis_x = self._create_value_axis("Time (s)", "%d")
        axis_y = self._create_value_axis("Speed (Mbps)", "%.1f", range_min=0, range_max=50, tick_count=6)

        return upload_series, download_series, speed_chart, axis_x, axis_y

    def _configure_base_chart(self, title: str) -> QChart:
        chart = QChart()
        chart.setTitle(title)
        chart.setTitleBrush(QColor(self.COLOR_PRIMARY))
        chart.setTitleFont(QFont("Segoe UI", 12, QFont.Bold))
        chart.setAnimationOptions(QChart.NoAnimation)
        chart.legend().setVisible(True)
        chart.legend().setLabelColor(QColor("#E0F7FA"))
        chart.legend().setAlignment(Qt.AlignBottom)
        chart.setBackgroundBrush(QColor(self.COLOR_CARD_BG))
        chart.setPlotAreaBackgroundVisible(True)
        chart.setPlotAreaBackgroundBrush(QColor("#22303F"))
        return chart

    def _create_value_axis(self, title: str, format_str: str, range_min: float = 0, range_max: float = 0,
                           tick_count: int = 0) -> QValueAxis:
        axis = QValueAxis()
        axis.setTitleText(title)
        axis.setLabelFormat(format_str)
        axis.setLabelsColor(QColor("#E0F7FA"))
        axis.setTitleBrush(QColor(self.COLOR_TEXT_SECONDARY))
        if range_max > 0:
            axis.setRange(range_min, range_max)
        if tick_count > 0:
            axis.setTickCount(tick_count)
        return axis

    def _create_status_controls(self, layout: QVBoxLayout):
        refresh_btn = QPushButton("⟳ Refresh")
        refresh_btn.setCursor(Qt.PointingHandCursor)
        refresh_btn.setFixedSize(120, 32)
        refresh_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {self.COLOR_PRIMARY};
                color: {self.COLOR_BACKGROUND_DARK};
                font-weight: 600;
                border: none;
                border-radius: 8px;
                font-size: 13px;
                letter-spacing: 0.3px;
            }}
            QPushButton:hover {{ background-color: #00ACC1; }}
            QPushButton:pressed {{ background-color: #00838F; }}
            QPushButton:disabled {{ background-color: #B0BEC5; color: #ECEFF1; }}
        """)
        refresh_btn.clicked.connect(self.refresh_data)

        status_layout = QHBoxLayout()
        status_layout.setContentsMargins(0, 0, 0, 0)
        status_layout.setSpacing(8)

        self.spinner = QLabel()
        self.spinner.setFixedSize(22, 22)
        if os.path.exists("icons/loading.gif"):
            spinner_gif = QMovie("icons/loading.gif")
            spinner_gif.setScaledSize(QSize(22, 22))
            self.spinner.setMovie(spinner_gif)
            spinner_gif.start()
        else:
            self.spinner.setText("⏳")
        self.spinner.setVisible(False)

        self.loading_label = QLabel("Loading data from server...")
        self.loading_label.setStyleSheet(f"color: {self.COLOR_TEXT_SECONDARY}; font-style: italic; font-size: 12px;")
        self.loading_label.setVisible(False)

        self.error_label = QLabel()
        self.error_label.setStyleSheet(f"color: {self.COLOR_DANGER}; font-weight: bold; font-size: 12px;")
        self.error_label.setVisible(False)

        controls_layout = QHBoxLayout()
        controls_layout.addStretch()
        controls_layout.addWidget(self.spinner, alignment=Qt.AlignCenter)
        controls_layout.addWidget(self.loading_label, alignment=Qt.AlignCenter)
        controls_layout.addWidget(self.error_label, alignment=Qt.AlignLeft)
        controls_layout.addStretch()
        controls_layout.addWidget(refresh_btn, alignment=Qt.AlignRight)

        layout.addLayout(controls_layout)

    def _setup_timer(self):
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.fetch_system_insights)
        self.timer.start(2000)

    def fetch_system_insights(self):

        if not self.isVisible():
            return

        try:
            self.data_fetcher.fetch_system_insights()
        except Exception as e:
            self.show_error("system_insights", str(e))

    def handle_system_insights(self, data: dict):
        try:
            self._update_traffic_metrics(data)

            system_usage = data.get("system_usage", {})
            app_perf = data.get("app_performance", {})

            merged = {
                "system": {
                    "cpu_percent": system_usage.get("cpu_percent", 0.0),
                    "memory_mb": system_usage.get("mem_used_mb", 0.0),
                    "latency_ms": app_perf.get("latency_ms", 0.0),
                    "threads": app_perf.get("threads", 0)
                }
            }

            self._update_performance_metrics(merged)
            self._update_chart_data(data)
            self.last_update_label.setText(f"Last updated: {time.strftime('%H:%M:%S')}")

        except Exception as e:
            self.show_error("system_insights_handler", str(e))

    def _update_performance_metrics(self, data: dict):
        system = data.get("system", {})
        cpu = system.get("cpu_percent", 0.0)
        memory = system.get("memory_mb", 0.0)
        latency = system.get("latency_ms", 0.0)
        threads = system.get("threads", 0)

        if "cpu" in self.metric_labels: self.metric_labels["cpu"].setText(f"{cpu:.1f}%")
        if "memory" in self.metric_labels: self.metric_labels["memory"].setText(f"{memory:.1f} MB")

        if "app_cpu" in self.metric_labels: self.metric_labels["app_cpu"].setText(f"{cpu:.1f}%")
        if "app_mem" in self.metric_labels: self.metric_labels["app_mem"].setText(f"{memory:.1f} MB")
        if "app_threads" in self.metric_labels: self.metric_labels["app_threads"].setText(f"{threads}")
        if "app_latency" in self.metric_labels: self.metric_labels["app_latency"].setText(f"{latency:.1f} ms")

    def _update_traffic_metrics(self, data: dict):
        traffic = data.get("traffic", {})
        volume = data.get("volume", {})

        upload_mbps = traffic.get("upload_bps", 0) / 1_000_000
        download_mbps = traffic.get("download_bps", 0) / 1_000_000
        total_sent = volume.get("total_sent_mb", 0)
        total_recv = volume.get("total_recv_mb", 0)

        if "traffic" in self.metric_labels:
            self.metric_labels["traffic"].setText(f"{download_mbps:.2f} Mbps ↓ / {upload_mbps:.2f} Mbps ↑")

        if "flows" in self.metric_labels:
            self.metric_labels["flows"].setText(f"{total_recv:.1f} MB ↓ / {total_sent:.1f} MB ↑")

    def _update_chart_data(self, data: dict):
        try:
            latency = data.get("latency", {})
            traffic = data.get("traffic", {})

            upload_mbps = traffic.get("upload_bps", 0) / 1_000_000
            download_mbps = traffic.get("download_bps", 0) / 1_000_000

            packets = int((download_mbps + upload_mbps) * 1000)
            latency_ms = latency.get("latency_ms", 0)
            risk = min(100, max(0, int(latency_ms / 2)))

            self.update_realtime_chart(packets, risk)

            self.upload_series.append(self.counter, upload_mbps)
            self.download_series.append(self.counter, download_mbps)

            self._trim_series_data_secondary()
            self._update_speed_chart_axes(upload_mbps, download_mbps)

        except Exception as e:
            self.show_error("chart_update", str(e))

    def update_realtime_chart(self, packets: int, risk: int):
        packets = max(0, min(packets, 10_000_000))
        risk = max(0, min(risk, 100))

        self.counter += 1

        packets = int((self._last_packets * 0.7) + (packets * 0.3))
        risk = int((self._last_risk * 0.6) + (risk * 0.4))
        self._last_packets, self._last_risk = packets, risk

        self.packet_series.append(self.counter, packets)
        self.risk_series.append(self.counter, risk)

        self._trim_series_data_primary()
        self._update_packet_risk_chart_axes()

    def _trim_series_data_primary(self):
        if self.packet_series.count() > self.max_points:
            self.packet_series.removePoints(0, self.packet_series.count() - self.max_points)
        if self.risk_series.count() > self.max_points:
            self.risk_series.removePoints(0, self.risk_series.count() - self.max_points)

    def _trim_series_data_secondary(self):
        if self.upload_series.count() > self.max_points:
            self.upload_series.removePoints(0, self.upload_series.count() - self.max_points)
        if self.download_series.count() > self.max_points:
            self.download_series.removePoints(0, self.download_series.count() - self.max_points)

    def _update_packet_risk_chart_axes(self):
        x_min = max(0, self.counter - self.max_points)
        self.axis_x.setRange(x_min, self.counter)

        packet_points = self.packet_series.pointsVector()
        if len(packet_points) > 0:
            max_y = 0
            for p in packet_points:
                if p.y() > max_y: max_y = p.y()
            target_range = max(1000, int(max_y * 1.3))
            self.axis_y.setRange(0, target_range)

    def _update_speed_chart_axes(self, upload_mbps: float, download_mbps: float):
        speed_axis_x = self.speed_chart.axes(Qt.Horizontal)[0]
        speed_axis_y = self.speed_chart.axes(Qt.Vertical)[0]

        speed_axis_x.setRange(max(0, self.counter - self.max_points), self.counter)

        current_max_speed = max(upload_mbps, download_mbps)
        target_range = max(10, int(current_max_speed * 1.5))

        current_max_y = speed_axis_y.max()
        if current_max_y > 0:
            smooth_range = int((current_max_y * 0.85) + (target_range * 0.15))
            if abs(smooth_range - current_max_y) > 5:
                speed_axis_y.setRange(0, smooth_range)
        else:
            speed_axis_y.setRange(0, target_range)

    def refresh_data(self):
        self.counter = 0
        self.packet_series.clear()
        self.risk_series.clear()
        self.upload_series.clear()
        self.download_series.clear()

        if self.axis_y:
            self.axis_y.setRange(0, 10000)
        speed_axis_y = self.speed_chart.axes(Qt.Vertical)[0]
        if speed_axis_y:
            speed_axis_y.setRange(0, 100)

        self.fetch_system_insights()

    def show_loading(self, tag: str):
        if tag in {"system_insights"}:
            self.spinner.setVisible(True)
            self.loading_label.setVisible(True)
            self.error_label.setVisible(False)

    def hide_loading(self, tag: str):
        if tag in {"system_insights"}:
            self.spinner.setVisible(False)
            self.loading_label.setVisible(False)

    def show_error(self, error_type: str, message: str):
        self.error_label.setText(f"⚠ Error ({error_type}): {message[:80]}{'...' if len(message) > 80 else ''}")
        self.error_label.setVisible(True)
        self.spinner.setVisible(False)
        self.loading_label.setVisible(False)
        QTimer.singleShot(6000, lambda: self.error_label.setVisible(False))



class LogsTab(QWidget):
    """
    Professional System Logs Viewer
    - Fixed auto-refresh issue with proper state tracking
    - Enhanced filtering with accurate state management
    - Optimized performance for continuous logging
    - Robust error handling and recovery
    """

    def __init__(self, controller: "LogsTabController"):
        super().__init__()
        self.controller = controller
        self.logger = logging.getLogger(self.__class__.__name__)
        self._settings = QSettings("NetworkMonitor", "LogsTab")

        # Track state for proper refresh logic
        self._last_log_count = 0
        self._last_filter_hash = None
        self._last_visible_row = 0
        self._filter_enabled = False
        self._refresh_in_progress = False

        # Setup UI
        self._setup_ui()
        self._connect_signals()
        self._setup_auto_refresh()
        self._load_settings()

        # Initial log
        self.logger.info("Professional logs interface initialized")
        self.refresh_data()

    def _setup_ui(self):
        """Set up the professional user interface"""
        # Main layout
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(15, 15, 15, 10)
        main_layout.setSpacing(12)

        # Top toolbar (filtering and search)
        toolbar = self._create_toolbar()
        main_layout.addLayout(toolbar)

        # Main logs table
        self.table = self._create_log_table()
        main_layout.addWidget(self.table, 1)

        # Bottom status bar
        status_layout = self._create_status_bar()
        main_layout.addLayout(status_layout)

    def _create_toolbar(self) -> QHBoxLayout:
        """Create advanced top toolbar with filtering and search options"""
        toolbar = QHBoxLayout()
        toolbar.setSpacing(10)

        # Search field
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("🔍 Search logs... (Ctrl+F)")
        self.search_input.setClearButtonEnabled(True)
        self.search_input.setMinimumWidth(250)
        self.search_input.setMaximumWidth(350)
        toolbar.addWidget(self.search_input)

        # Filter dropdown
        self.filter_combo = QComboBox()
        self.filter_combo.addItems([
            "Show All",
            "Only Successes",
            "Only Warnings",
            "Only Errors",
            "Errors & Warnings Only"
        ])
        self.filter_combo.setCurrentIndex(0)
        self.filter_combo.setFixedWidth(180)
        toolbar.addWidget(self.filter_combo)

        # Log counter
        self.log_counter = QLabel("0 logs")
        self.log_counter.setStyleSheet("""
            QLabel {
                background-color: #161b22;
                color: #58a6ff;
                padding: 4px 10px;
                border-radius: 4px;
                font-weight: bold;
            }
        """)
        toolbar.addWidget(self.log_counter)

        # Stretch spacer
        toolbar.addStretch()

        # Control buttons
        self.export_btn = self._create_icon_button("📤 Export", "Export logs to file")
        self.copy_all_btn = self._create_icon_button("📋 Copy All", "Copy all logs to clipboard")
        self.clear_btn = self._create_icon_button("🗑 Clear", "Clear all logs")

        toolbar.addWidget(self.export_btn)
        toolbar.addWidget(self.copy_all_btn)
        toolbar.addWidget(self.clear_btn)

        return toolbar

    def _create_log_table(self) -> QTableWidget:
        """Create professional logs table with enhanced features"""
        table = QTableWidget()
        table.setColumnCount(4)
        table.setHorizontalHeaderLabels(["Time", "Status", "Type", "Details"])
        table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeToContents)
        table.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeToContents)
        table.horizontalHeader().setSectionResizeMode(3, QHeaderView.Stretch)

        # Basic table settings
        table.setAlternatingRowColors(True)
        table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        table.setSelectionBehavior(QAbstractItemView.SelectRows)
        table.setSelectionMode(QAbstractItemView.ExtendedSelection)
        table.setShowGrid(False)
        table.setWordWrap(True)
        table.setTextElideMode(Qt.ElideRight)
        table.setContextMenuPolicy(Qt.CustomContextMenu)

        # Professional styling
        table.setStyleSheet("""
            QTableWidget {
                background-color: #0d1117;
                color: #c9d1d9;
                border: none;
                font-family: 'Segoe UI', sans-serif;
                font-size: 13px;
                alternate-background-color: #12161b;
                gridline-color: #21262d;
            }
            QHeaderView::section {
                background-color: #161b22;
                color: #58a6ff;
                padding: 6px 8px;
                border: none;
                font-weight: 600;
                font-size: 14px;
            }
            QTableWidget::item {
                padding: 7px 6px;
                border-bottom: 1px solid #161b22;
            }
            QTableWidget::item:selected {
                background-color: #214a80;
                color: #ffffff;
            }
            QScrollBar:vertical {
                background: #0d1117;
                width: 12px;
                border-radius: 6px;
            }
            QScrollBar::handle:vertical {
                background: #30363d;
                min-height: 30px;
                border-radius: 6px;
            }
            QScrollBar::handle:vertical:hover {
                background: #444c56;
            }
        """)

        # Add context menu
        table.customContextMenuRequested.connect(self._show_context_menu)

        return table

    def _create_status_bar(self) -> QHBoxLayout:
        """Create bottom status bar with clean, minimal indicators"""
        status_layout = QHBoxLayout()
        status_layout.setSpacing(8)

        # Status indicators with clean design
        self.status_indicators = {
            "success": self._create_status_indicator("Successes", "#2ecc71"),
            "warning": self._create_status_indicator("Warnings", "#f1c40f"),
            "error": self._create_status_indicator("Errors", "#e74c3c")
        }

        for indicator in self.status_indicators.values():
            status_layout.addWidget(indicator)

        # Auto-refresh indicator (minimal)
        self.auto_refresh_label = QLabel("Auto-refresh: 1.5s")
        self.auto_refresh_label.setStyleSheet("color: #8b949e; font-size: 12px;")
        status_layout.addWidget(self.auto_refresh_label)

        return status_layout

    def _create_status_indicator(self, text: str, color: str) -> QLabel:
        """Create clean, minimal status indicator"""
        label = QLabel(f"{text}: 0")
        label.setStyleSheet(f"""
            QLabel {{
                color: {color};
                padding: 0 8px;
                font-size: 12px;
            }}
        """)
        return label

    def _create_icon_button(self, text: str, tooltip: str) -> QPushButton:
        """Create icon button with clean styling"""
        btn = QPushButton(text)
        btn.setToolTip(tooltip)
        btn.setStyleSheet("""
            QPushButton {
                background-color: #161b22;
                color: #c9d1d9;
                border: 1px solid #30363d;
                padding: 5px 10px;
                border-radius: 4px;
                font-size: 12px;
                min-width: 80px;
            }
            QPushButton:hover {
                background-color: #21262d;
                border-color: #58a6ff;
            }
            QPushButton:pressed {
                background-color: #2d333b;
            }
        """)
        return btn

    def _connect_signals(self):
        """Connect signals with minimal event handling"""
        # Search and filter signals
        self.search_input.textChanged.connect(self._apply_filters)
        self.filter_combo.currentIndexChanged.connect(self._apply_filters)

        # Button signals
        self.clear_btn.clicked.connect(self.clear_logs)
        self.copy_all_btn.clicked.connect(self.copy_all_logs)
        self.export_btn.clicked.connect(self.export_logs)

        # Keyboard signals
        self.search_input.keyPressEvent = self._search_key_handler
        self.table.keyPressEvent = self._table_key_handler

        # Scroll signal
        self.table.verticalScrollBar().valueChanged.connect(self._update_visible_row)

    def _update_visible_row(self, value):
        """Track the last visible row for smart auto-scroll"""
        self._last_visible_row = value

    def _setup_auto_refresh(self):
        """Set up smooth, unobtrusive auto-refresh with proper state tracking"""
        self.timer = QTimer(self)
        self.timer.timeout.connect(self._auto_refresh_logs)
        self.timer.start(1500)  # Every 1.5 seconds

    def _auto_refresh_logs(self):
        """
        Enhanced auto-refresh mechanism for log updates.
        - Detects both new entries and content changes even if count stays constant.
        - Prevents refresh blocking when log count reaches limit.
        - Handles filter updates, auto-scrolling, and status indicators intelligently.
        """
        if self._refresh_in_progress:
            return

        self._refresh_in_progress = True

        try:
            # Fetch logs (adjust limit as needed for performance)
            logs = self.controller.get_logs(limit=1000)
            current_count = len(logs)
            needs_refresh = False

            # Detect change in log count
            if current_count != self._last_log_count:
                needs_refresh = True

            # Detect change in last log content (not just count)
            if logs:
                last_log_id = logs[-1].get("id", None)
                if getattr(self, "_last_log_id", None) != last_log_id:
                    needs_refresh = True
                    self._last_log_id = last_log_id

            # Detect change in active filters
            current_filter_hash = self._get_current_filter_hash()
            if current_filter_hash != self._last_filter_hash:
                needs_refresh = True
                self._last_filter_hash = current_filter_hash

            # Perform refresh if needed
            if needs_refresh:
                self._last_log_count = current_count
                self.log_counter.setText(f"{current_count} logs")
                self._update_status_indicators(logs)
                self._apply_filters(logs)

                # Smooth auto-scroll if user is near bottom
                scroll_bar = self.table.verticalScrollBar()
                if scroll_bar.value() >= scroll_bar.maximum() - 3:
                    self.table.scrollToBottom()

        except Exception as e:
            self.logger.error(f"[AutoRefresh] Error: {e}")
        finally:
            self._refresh_in_progress = False

    def _get_current_filter_hash(self) -> str:
        """Generate a hash representing current filter state"""
        search_text = self.search_input.text().strip().lower()
        filter_index = self.filter_combo.currentIndex()
        return f"{filter_index}:{search_text}"

    def refresh_data(self):
        """Refresh logs table from controller with proper state management"""
        try:
            logs = self.controller.get_logs(limit=500)
            current_count = len(logs)

            # Update state
            self._last_log_count = current_count
            self.log_counter.setText(f"{current_count} logs")

            # Update indicators
            self._update_status_indicators(logs)

            # Apply filters
            self._apply_filters(logs)

        except Exception as e:
            self.logger.error(f"Error refreshing logs: {str(e)}")
            self.table.setRowCount(0)
            self.log_counter.setText("Error loading logs")

    def _apply_filters(self, logs=None):
        """Apply filtering to logs with proper state tracking"""
        if logs is None:
            logs = self.controller.get_logs(limit=500)

        try:
            filtered_logs = self._filter_logs(logs)

            # Update filter state
            self._last_filter_hash = self._get_current_filter_hash()

            # Update the table
            self._update_table_with_logs(filtered_logs)

        except Exception as e:
            self.logger.error(f"Error applying filters: {str(e)}")
            # Display error in table
            self.table.setRowCount(1)
            error_item = QTableWidgetItem("Error applying filters. Please try again.")
            error_item.setForeground(QBrush(QColor("#e74c3c")))
            self.table.setItem(0, 3, error_item)

    def _update_table_with_logs(self, logs: List[Dict]):
        """Update table with logs while preserving user's scroll position"""
        try:
            # Save current scroll position
            scroll_position = self.table.verticalScrollBar().value()
            is_at_bottom = scroll_position >= self.table.verticalScrollBar().maximum() - 3

            # Preserve selection
            selected_rows = {item.row() for item in self.table.selectedItems()}

            # Update table
            self.table.setRowCount(0)
            self.table.setRowCount(len(logs))

            for row, log in enumerate(logs):
                # Time
                time_item = self._create_log_item(log.get("time", ""), "time")
                self.table.setItem(row, 0, time_item)

                # Status (clean emoji only)
                status_item = self._create_status_item(log["status"])
                self.table.setItem(row, 1, status_item)

                # Type
                action_item = self._create_action_item(log.get("action", ""))
                self.table.setItem(row, 2, action_item)

                # Details
                details_item = self._create_log_item(log.get("details", ""), "details")
                self.table.setItem(row, 3, details_item)

                # Restore selection if possible
                if row in selected_rows and row < len(logs):
                    self.table.selectRow(row)

            # Restore scroll position or scroll to bottom
            if is_at_bottom:
                self.table.scrollToBottom()
            else:
                self.table.verticalScrollBar().setValue(scroll_position)

        except Exception as e:
            self.logger.error(f"Error updating table: {str(e)}")

    def _filter_logs(self, logs: List[Dict]) -> List[Dict]:
        """Filter logs based on search and filters with robust error handling"""
        try:
            # Handle empty inputs safely
            search_text = self.search_input.text().strip().lower()
            filter_index = self.filter_combo.currentIndex()

            # Determine if filter is active
            self._filter_enabled = (filter_index > 0 or bool(search_text))

            # Initialize filtered list
            filtered = []

            # Process special case for "Show All" with search
            if filter_index == 0 and search_text:
                for log in logs:
                    # Ensure log is valid dictionary
                    if not isinstance(log, dict):
                        continue

                    details = str(log.get("details", "") or "").lower()
                    if search_text in details:
                        filtered.append(log)
                return filtered

            # Process other filters
            for log in logs:
                # Verify log is valid
                if not isinstance(log, dict):
                    continue

                # Ensure required fields exist
                status = str(log.get("status", "") or "")
                details = str(log.get("details", "") or "").lower()

                # Check type filtering
                if filter_index == 1:  # Only successes
                    if not self._is_success_status(status):
                        continue
                elif filter_index == 2:  # Only warnings
                    if not self._is_warning_status(status):
                        continue
                elif filter_index == 3:  # Only errors
                    if not self._is_error_status(status):
                        continue
                elif filter_index == 4:  # Errors & warnings only
                    if self._is_success_status(status):
                        continue

                # Check search text
                if search_text and search_text not in details:
                    continue

                # If passed all checks, add the log
                filtered.append(log)

            return filtered

        except Exception as e:
            self.logger.error(f"Error in log filtering: {str(e)}")
            # Return all logs on error to prevent data loss
            return logs

    def _is_success_status(self, status: str) -> bool:
        """Check if status indicates success"""
        return "success" in status.lower() or "✓" in status

    def _is_warning_status(self, status: str) -> bool:
        """Check if status indicates warning"""
        return "warning" in status.lower() or "⚠" in status or "!" in status

    def _is_error_status(self, status: str) -> bool:
        """Check if status indicates error"""
        return "failed" in status.lower() or "error" in status.lower() or "✗" in status

    def _update_status_indicators(self, logs: List[Dict]):
        """Update status indicators in status bar with accurate counting"""
        try:
            # Initialize counters
            success_count = 0
            warning_count = 0
            error_count = 0

            # Accurate counting
            for log in logs:
                if not isinstance(log, dict):
                    continue

                status = str(log.get("status", "") or "")

                if self._is_success_status(status):
                    success_count += 1
                elif self._is_warning_status(status):
                    warning_count += 1
                elif self._is_error_status(status):
                    error_count += 1

            # Update indicators
            self.status_indicators["success"].setText(f"Successes: {success_count}")
            self.status_indicators["warning"].setText(f"Warnings: {warning_count}")
            self.status_indicators["error"].setText(f"Errors: {error_count}")

        except Exception as e:
            self.logger.error(f"Error updating status indicators: {str(e)}")
            # Set default values on error
            self.status_indicators["success"].setText("Successes: ?")
            self.status_indicators["warning"].setText("Warnings: ?")
            self.status_indicators["error"].setText("Errors: ?")

    def _create_log_item(self, text: str, item_type: str) -> QTableWidgetItem:
        """Create log item with clean formatting"""
        item = QTableWidgetItem(text)
        item.setFlags(Qt.ItemIsSelectable | Qt.ItemIsEnabled)

        if item_type == "time":
            item.setForeground(QBrush(QColor("#8b949e")))
            item.setFont(QFont("Consolas", 12))
        elif item_type == "details":
            item.setToolTip(text)

        return item

    def _create_status_item(self, status: str) -> QTableWidgetItem:
        """Create status item with clean emoji visualization"""
        item = QTableWidgetItem()
        item.setFlags(Qt.ItemIsSelectable | Qt.ItemIsEnabled)
        item.setTextAlignment(Qt.AlignCenter)

        # Use only emoji for status visualization
        if "Success" in status:
            item.setForeground(QBrush(QColor("#2ecc71")))
            item.setText("✓")
            item.setToolTip("Success")
        elif "Failed" in status:
            item.setForeground(QBrush(QColor("#e74c3c")))
            item.setText("✗")
            item.setToolTip("Error")
        elif "Warning" in status:
            item.setForeground(QBrush(QColor("#f1c40f")))
            item.setText("!")
            item.setToolTip("Warning")
        else:
            item.setForeground(QBrush(QColor("#c9d1d9")))
            item.setText("?")
            item.setToolTip("Unknown")

        return item

    def _create_action_item(self, action: str) -> QTableWidgetItem:
        """Create action item with clean categorization"""
        item = QTableWidgetItem(action)
        item.setFlags(Qt.ItemIsSelectable | Qt.ItemIsEnabled)

        # Clean color scheme for action types
        action_colors = {
            "Network": "#3498db",
            "File": "#9b59b6",
            "Database": "#e67e22",
            "API": "#1abc9c",
            "Security": "#e74c3c",
            "System": "#8b949e"
        }

        color = action_colors.get(action, "#c9d1d9")
        item.setForeground(QBrush(QColor(color)))

        return item

    def _show_context_menu(self, position):
        """Show context menu on right-click"""
        menu = QMenu(self)

        # Copy options
        copy_action = QAction("Copy selected logs", self)
        copy_action.setShortcut(QKeySequence.Copy)
        copy_action.triggered.connect(self.copy_selected_logs)

        copy_all_action = QAction("Copy all logs", self)
        copy_all_action.triggered.connect(self.copy_all_logs)

        # Filter options
        filter_menu = QMenu("Filter by type", self)

        success_filter = QAction("Show only successes", self)
        success_filter.triggered.connect(lambda: self._set_filter(1))

        warning_filter = QAction("Show only warnings", self)
        warning_filter.triggered.connect(lambda: self._set_filter(2))

        error_filter = QAction("Show only errors", self)
        error_filter.triggered.connect(lambda: self._set_filter(3))

        filter_menu.addActions([success_filter, warning_filter, error_filter])

        # Export options
        export_menu = QMenu("Export logs", self)

        export_csv = QAction("Export as CSV", self)
        export_csv.triggered.connect(lambda: self.export_logs("csv"))

        export_txt = QAction("Export as Text", self)
        export_txt.triggered.connect(lambda: self.export_logs("txt"))

        export_json = QAction("Export as JSON", self)
        export_json.triggered.connect(lambda: self.export_logs("json"))

        export_menu.addActions([export_csv, export_txt, export_json])

        # Add options to menu
        menu.addAction(copy_action)
        menu.addAction(copy_all_action)
        menu.addSeparator()
        menu.addMenu(filter_menu)
        menu.addMenu(export_menu)
        menu.addSeparator()

        # Clear option
        clear_action = QAction("Clear logs", self)
        clear_action.triggered.connect(self.clear_logs)
        menu.addAction(clear_action)

        menu.exec_(self.table.viewport().mapToGlobal(position))

    def _set_filter(self, index: int):
        """Set specific filter from context menu"""
        self.filter_combo.setCurrentIndex(index)
        self._apply_filters()

    def copy_selected_logs(self):
        """Copy selected logs to clipboard"""
        selected_rows = set()
        for item in self.table.selectedItems():
            selected_rows.add(item.row())

        if not selected_rows:
            return

        clipboard = QApplication.clipboard()
        logs = [self.table.item(row, 3).text() for row in selected_rows]
        clipboard.setText("\n".join(logs))
        self._show_notification("Selected logs copied to clipboard", duration=1500)

    def copy_all_logs(self):
        """Copy all logs to clipboard"""
        logs = [self.table.item(row, 3).text() for row in range(self.table.rowCount())]
        if not logs:
            return

        clipboard = QApplication.clipboard()
        clipboard.setText("\n".join(logs))
        self._show_notification("All logs copied to clipboard", duration=1500)

    def _show_notification(self, message: str, duration: int = 2000):
        """Show subtle notification in top-right corner"""
        notification = QLabel(message, self)
        notification.setStyleSheet("""
            background-color: #161b22;
            color: #c9d1d9;
            padding: 6px 12px;
            border-radius: 4px;
            border: 1px solid #30363d;
            font-size: 12px;
        """)
        notification.setAlignment(Qt.AlignCenter)

        # Position notification
        x = self.width() - 250
        y = 40
        notification.setGeometry(x, y, 230, 30)
        notification.show()

        # Hide notification after duration
        QTimer.singleShot(duration, notification.deleteLater)

    def export_logs(self, format_type: str = None):
        """Export logs to file in specified format"""
        if format_type is None:
            format_type = "txt"

        # Choose location
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save Logs",
            f"logs_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{format_type}",
            f"{format_type.upper()} Files (*.{format_type});;All Files (*.*)"
        )

        if not file_path:
            return

        # Get all logs (without filtering)
        logs = self.controller.get_logs(limit=5000)

        try:
            if format_type == "csv":
                self._export_to_csv(file_path, logs)
            elif format_type == "json":
                self._export_to_json(file_path, logs)
            else:
                self._export_to_txt(file_path, logs)

            self._show_notification(f"Logs exported to:\n{file_path}", duration=2000)
        except Exception as e:
            QMessageBox.critical(self, "Export Error", f"Failed to export logs:\n{str(e)}")

    def _export_to_csv(self, file_path: str, logs: List[Dict]):
        """Export logs to CSV file"""
        with open(file_path, 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f)
            writer.writerow(["Time", "Status", "Type", "Details"])

            for log in logs:
                status = "Success" if "Success" in log["status"] else \
                    "Warning" if "Warning" in log["status"] else \
                        "Error"
                writer.writerow([
                    log.get("time", ""),
                    status,
                    log.get("action", ""),
                    log.get("details", "")
                ])

    def _export_to_json(self, file_path: str, logs: List[Dict]):
        """Export logs to JSON file"""
        formatted_logs = []
        for log in logs:
            status = "Success" if "Success" in log["status"] else \
                "Warning" if "Warning" in log["status"] else \
                    "Error"
            formatted_logs.append({
                "time": log.get("time", ""),
                "status": status,
                "action": log.get("action", ""),
                "details": log.get("details", "")
            })

        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(formatted_logs, f, ensure_ascii=False, indent=2)

    def _export_to_txt(self, file_path: str, logs: List[Dict]):
        """Export logs to text file"""
        with open(file_path, 'w', encoding='utf-8') as f:
            for log in logs:
                status = "Success" if "Success" in log["status"] else \
                    "Warning" if "Warning" in log["status"] else \
                        "Error"
                f.write(f"[{log.get('time', '')}] [{status}] [{log.get('action', '')}] {log.get('details', '')}\n")

    def clear_logs(self):
        """Clear all logs with confirmation"""
        reply = QMessageBox.question(
            self,
            "Confirm Clear Logs",
            "Are you sure you want to clear all logs?\nThis action cannot be undone.",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            self.controller.clear_logs()
            self.table.setRowCount(0)
            self._last_log_count = 0
            self._last_filter_hash = None
            self.log_counter.setText("0 logs")
            self._update_status_indicators([])
            self._show_notification("All logs cleared", duration=1500)

    def _search_key_handler(self, event: QKeyEvent):
        """Handle keyboard events for search input"""
        if event.key() == Qt.Key_Escape:
            self.search_input.clear()
        elif event.key() == Qt.Key_Return and self.search_input.text():
            self._apply_filters()
        else:
            QLineEdit.keyPressEvent(self.search_input, event)

    def _table_key_handler(self, event: QKeyEvent):
        """Handle keyboard events for logs table"""
        if event.matches(QKeySequence.Copy):
            self.copy_selected_logs()
        elif event.key() == Qt.Key_F and (event.modifiers() & Qt.ControlModifier):
            self.search_input.setFocus()
            self.search_input.selectAll()
        else:
            QTableWidget.keyPressEvent(self.table, event)

    def _load_settings(self):
        """Load interface settings from memory"""
        self.filter_combo.setCurrentIndex(self._settings.value("filter_index", 0, type=int))
        self.search_input.setText(self._settings.value("search_text", "", type=str))

        # Apply settings
        self._apply_filters()

    def closeEvent(self, event):
        """Save settings when closing window"""
        self._settings.setValue("filter_index", self.filter_combo.currentIndex())
        self._settings.setValue("search_text", self.search_input.text())

        if hasattr(self, 'timer') and self.timer.isActive():
            self.timer.stop()

        super().closeEvent(event)

class FlowsLogSubTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["Flow ID", "Src IP", "Dst IP", "Protocol", "Packets", "Timestamp"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setAlternatingRowColors(True)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setShowGrid(False)
        self.table.verticalHeader().setVisible(False)

        layout.addWidget(self.table)


class AlertsLogSubTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Alert ID", "Type", "Severity", "Message", "Timestamp"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setAlternatingRowColors(True)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setShowGrid(False)
        self.table.verticalHeader().setVisible(False)

        layout.addWidget(self.table)


class ExportImportSubTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        # Export section
        export_group = QGroupBox("Export")
        export_layout = QHBoxLayout()
        self.export_format = QComboBox()
        self.export_format.addItems(["CSV", "Excel", "PDF"])
        export_btn = QPushButton("Export")
        export_btn.clicked.connect(self.export_data)
        export_layout.addWidget(QLabel("Format:"))
        export_layout.addWidget(self.export_format)
        export_layout.addWidget(export_btn)
        export_group.setLayout(export_layout)

        # Import section
        import_group = QGroupBox("Import")
        import_layout = QHBoxLayout()
        self.import_file = QLineEdit()
        browse_btn = QPushButton("Browse")
        browse_btn.clicked.connect(self.browse_file)
        import_btn = QPushButton("Import")
        import_btn.clicked.connect(self.import_data)
        import_layout.addWidget(self.import_file)
        import_layout.addWidget(browse_btn)
        import_layout.addWidget(import_btn)
        import_group.setLayout(import_layout)

        layout.addWidget(export_group)
        layout.addWidget(import_group)

    def export_data(self):
        format = self.export_format.currentText()
        # Add actual export logic here

    def browse_file(self):
        filename, _ = QFileDialog.getOpenFileName(self, "Select File")
        self.import_file.setText(filename)

    def import_data(self):
        filename = self.import_file.text()
        # Add actual import logic here



class AlertsTab(QWidget):
    def __init__(self, data_fetcher):
        super().__init__()
        self.data_fetcher = data_fetcher
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)

        # Create table
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["ID", "Type", "Severity", "Message", "Timestamp", "Flow ID"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setAlternatingRowColors(True)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setShowGrid(False)
        self.table.verticalHeader().setVisible(False)

        # Add table to layout
        layout.addWidget(self.table)

        # Add refresh button
        refresh_btn = QPushButton("Refresh Alerts")
        refresh_btn.clicked.connect(self.load_alerts)
        layout.addWidget(refresh_btn)

        # Connect signals
        self.data_fetcher.alerts_fetched.connect(self.update_alerts_table)
        self.data_fetcher.error_occurred.connect(self.handle_error)

        # Load initial data
        self.load_alerts()

    def load_alerts(self):
        self.table.setRowCount(0)
        self.data_fetcher.fetch_alerts()

    def update_alerts_table(self, alerts):
        self.table.setRowCount(0)
        for i, alert in enumerate(alerts):
            self.table.insertRow(i)
            self.table.setItem(i, 0, QTableWidgetItem(str(alert["id"])))
            self.table.setItem(i, 1, QTableWidgetItem(alert["type"]))

            # Severity color coding
            severity_item = QTableWidgetItem(str(alert["severity"]))
            if alert["severity"] >= 4:
                severity_item.setBackground(QColor("#e74c3c"))  # Red for high severity
            elif alert["severity"] >= 2:
                severity_item.setBackground(QColor("#f39c12"))  # Orange for medium
            else:
                severity_item.setBackground(QColor("#2ecc71"))  # Green for low
            self.table.setItem(i, 2, severity_item)

            self.table.setItem(i, 3, QTableWidgetItem(alert["message"]))
            self.table.setItem(i, 4, QTableWidgetItem(alert["timestamp"]))
            self.table.setItem(i, 5, QTableWidgetItem(str(alert["flow_id"])))

    def handle_error(self, error_message):
        """Show error message to user"""
        QMessageBox.warning(self, "خطأ في البيانات", error_message)


class NetworkMonitoringTab(QWidget):
    def __init__(self, data_fetcher):
        super().__init__()
        self.data_fetcher = data_fetcher

        # التصميم الرئيسي
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(4, 4, 4, 4)
        main_layout.setSpacing(0)


        # إعداد التبويبات
        self.sub_tabs = QTabWidget()
        self.sub_tabs.setFont(QFont("Segoe UI", 10))
        self.sub_tabs.setDocumentMode(True)


        # --- التبويب: Live Monitor ---
        self.live_monitor_tab = LiveMonitorTab(self.data_fetcher)
        self.sub_tabs.addTab(self.live_monitor_tab, "Live Monitor")

        # --- التبويب: Connections ---
        self.connections_tab = ConnectionsTab(self.data_fetcher)
        self.sub_tabs.addTab(self.connections_tab, "Connections")

        # ✅ أضف فقط التبويبات للواجهة
        main_layout.addWidget(self.sub_tabs)

TABLE_HEADERS = [
    "ID", "Timestamp", "Interface", "Src IP", "Dst IP", "Protocol",
    "Port", "Flags", "TTL", "Window Size", "Length", "Type",
    "Src MAC", "Dst MAC"
]

PROTOCOL_COLORS: Dict[str, QColor] = {
    "HTTP": QColor("#2B5B84"),
    "HTTPS": QColor("#006666"),
    "TCP": QColor("#4B0082"),
    "UDP": QColor("#2E8B57"),
    "ICMP": QColor("#B8860B"),
    "DNS": QColor("#C0392B"),
    "FTP": QColor("#DAA520"),
    "SSH": QColor("#1E90FF"),
    "ARP": QColor("#A9A9A9"),     
    "SMB": QColor("#556B7F"),
    "OTHERS": QColor("#D3D3D3"),
}


MAX_PACKET_ROWS = 5000


class PacketTableModel(QAbstractTableModel):
    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._data: List[Dict[str, Any]] = []

    def rowCount(self, parent: QModelIndex = QModelIndex()) -> int:
        return len(self._data) if not parent.isValid() else 0

    def columnCount(self, parent: QModelIndex = QModelIndex()) -> int:
        return len(TABLE_HEADERS)

    def headerData(self, section: int, orientation: Qt.Orientation, role: int = Qt.DisplayRole) -> Any:
        if role == Qt.DisplayRole:
            if orientation == Qt.Horizontal:
                return TABLE_HEADERS[section]
            if orientation == Qt.Vertical:
                return str(section + 1)
        return None

    def data(self, index: QModelIndex, role: int = Qt.DisplayRole) -> Any:
        if not index.isValid() or index.row() >= len(self._data):
            return None

        pkt = self._data[index.row()]
        col = index.column()

        if role == Qt.DisplayRole:
            if col == 0:
                return str(index.row() + 1)
            if col == 1:
                return str(pkt.get("_disp_time") or pkt.get("time") or "N/A")
            if col == 2:
                return str(pkt.get("interface", "Unknown"))
            if col == 3:
                return str(pkt.get("src") or pkt.get("src_ip") or "N/A")
            if col == 4:
                return str(pkt.get("dst") or pkt.get("dst_ip") or "N/A")
            if col == 5:
                return str(pkt.get("_disp_proto") or pkt.get("protocol") or pkt.get("proto") or "TCP").upper()
            if col == 6:
                val = pkt.get("_disp_port")
                if not val or ":" not in str(val):
                    val = f"{pkt.get('src_port', '')}:{pkt.get('dst_port', '')}"
                return str(val)
            if col == 7:
                return str(pkt.get("flags", "-"))
            if col == 8:
                return str(pkt.get("_disp_ttl") or pkt.get("ttl", "N/A"))
            if col == 9:
                return str(pkt.get("_disp_win") or pkt.get("window", "N/A"))
            if col == 10:
                return str(pkt.get("_disp_len") or pkt.get("len") or pkt.get("byte_count") or "0")
            if col == 11:
                return str(pkt.get("type") or pkt.get("packet_type", "Data"))
            if col == 12:
                return str(pkt.get("src_mac", "-"))
            if col == 13:
                return str(pkt.get("dst_mac", "-"))

        elif role == Qt.BackgroundRole:
            return pkt.get("_bg_color")

        elif role == Qt.ForegroundRole:
            return pkt.get("_fg_color")

        elif role == Qt.FontRole:
            if col in (5, 7, 11):
                font = QFont()
                font.setBold(True)
                return font

        return None

    def _preprocess_packet(self, pkt: Dict[str, Any]) -> Dict[str, Any]:
        proto = str(pkt.get("proto") or pkt.get("protocol") or "OTHERS").upper()
        pkt["_disp_proto"] = proto

        pkt["_disp_time"] = str(pkt.get("time") or pkt.get("timestamp") or "N/A")

        s_port = pkt.get("src_port") or pkt.get("sport") or ""
        d_port = pkt.get("dst_port") or pkt.get("dport") or ""
        pkt["_disp_port"] = f"{s_port}:{d_port}" if (s_port or d_port) else "N/A"

        pkt["_disp_ttl"] = str(pkt.get("ttl") or pkt.get("ttl_value") or "N/A")
        pkt["_disp_win"] = str(pkt.get("window") or pkt.get("win") or "N/A")
        pkt["_disp_len"] = str(pkt.get("len") or pkt.get("byte_count") or "0")

        bg_color = PROTOCOL_COLORS.get(proto, PROTOCOL_COLORS.get("OTHERS", QColor("#2c3e50")))
        pkt["_bg_color"] = bg_color

        lum = (0.299 * bg_color.red() + 0.587 * bg_color.green() + 0.114 * bg_color.blue()) / 255
        pkt["_fg_color"] = QColor(Qt.white) if lum < 0.5 else QColor(Qt.black)

        return pkt
    def add_packets(self, new_packets: List[Dict[str, Any]]) -> int:
        if not new_packets:
            return 0

        processed_packets = [self._preprocess_packet(p) for p in new_packets]

        current_count = len(self._data)
        count_to_add = len(processed_packets)

        if current_count + count_to_add > MAX_PACKET_ROWS:
            remove_count = (current_count + count_to_add) - MAX_PACKET_ROWS
            if remove_count > 0:
                self.beginRemoveRows(QModelIndex(), 0, remove_count - 1)
                del self._data[:remove_count]
                self.endRemoveRows()
                current_count = len(self._data)

        self.beginInsertRows(QModelIndex(), current_count, current_count + count_to_add - 1)
        self._data.extend(processed_packets)
        self.endInsertRows()

        return count_to_add

    def get_packet_by_row(self, row: int) -> Optional[Dict[str, Any]]:
        if 0 <= row < len(self._data):
            return self._data[row]
        return None

    def clear(self):
        self.beginResetModel()
        self._data.clear()
        self.endResetModel()
class LiveMonitorTab(QWidget):


    def __init__(self, data_fetcher: Any, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self.data_fetcher = data_fetcher
        self.data_fetcher.packets_fetched.connect(self._update_packet_table, Qt.QueuedConnection)
        self.capturing: bool = False
        self.current_filter: str = ""
        self.packet_model = PacketTableModel(self)
        self.packet_timer = QTimer(self)
        self.packet_timer.setInterval(2000)
        self.packet_timer.timeout.connect(self._execute_safe_fetch)
        self.is_active = True
        self.last_seen_timestamp = 0.0
        self.is_fetching = False
        self._connect_signals()
        self._setup_ui()
        self.refresh_interfaces()

    from PyQt5.QtCore import Qt

    def _connect_signals(self):
        from PyQt5.QtCore import Qt

        slots_to_disconnect = [
            (self.data_fetcher.request_succeeded, self._on_request_success),
            (self.data_fetcher.error_occurred, self._on_request_error),
            (self.data_fetcher.packets_fetched, self._update_packet_table),
            (self.data_fetcher.packets_fetched, self.on_packets_fetched)
        ]

        for signal, slot in slots_to_disconnect:
            try:
                signal.disconnect(slot)
            except (TypeError, RuntimeError):
                pass

        if hasattr(self.data_fetcher, "interfaces_fetched"):
            try:
                self.data_fetcher.interfaces_fetched.disconnect(self.handle_interfaces)
            except (TypeError, RuntimeError):
                pass

        self.data_fetcher.request_succeeded.connect(self._on_request_success)
        self.data_fetcher.error_occurred.connect(self._on_request_error)
        self.data_fetcher.packets_fetched.connect(self._update_packet_table, Qt.QueuedConnection)

        if hasattr(self.data_fetcher, "interfaces_fetched"):
            self.data_fetcher.interfaces_fetched.connect(self.handle_interfaces)
    def showEvent(self, event):
        super().showEvent(event)
        self.is_active = True
        if self.capturing:
            self.packet_timer.start()

    def hideEvent(self, event):
        super().hideEvent(event)
        self.is_active = False
        self.packet_timer.stop()

    def _is_tab_active(self):
        try:
            if not self.isVisible():
                return False

            parent = self.parent()
            if parent and hasattr(parent, "currentWidget"):
                return parent.currentWidget() is self

            return True
        except Exception:
            return False

    def _setup_ui(self):
        """🎨 إعداد واجهة المستخدم لعلامة التبويب Live Monitor"""
        # 🧭 التخطيط الرئيسي
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(8, 8, 8, 8)
        main_layout.setSpacing(6)

        controls = self._build_controls()
        main_layout.addWidget(controls, 0)

        table_view = self._build_table_view()
        main_layout.addWidget(table_view, 7)

        subtabs = self._build_subtabs()
        main_layout.addWidget(subtabs, 3)

        self.setLayout(main_layout)

    def _build_controls(self) -> QtWidgets.QGroupBox:
        grp = QtWidgets.QGroupBox("Live Capture Controls")
        grp.setStyleSheet("""
            QGroupBox {
                font-weight: 700;
                color: #00bcd4;
                border: 1px solid #152540;
                border-radius: 14px;
                margin-top: 8px;
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #0e1830, stop:1 #0a1222);
                padding: 18px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 14px;
                padding: 5px 16px;
                color: #00e5ff;
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #0e1830, stop:1 #101e35);
                border: 1px solid #152540;
                border-radius: 8px;
                font-size: 13px;
            }
        """)

        layout = QtWidgets.QHBoxLayout()
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(10)

        lbl_s = "color: #6880a0; font-weight: 600; font-size: 12px; border: none; padding: 0 4px;"
        combo_s = """QComboBox {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #0c1525, stop:1 #0a1220);
            border: 1px solid #1a2d50;
            border-radius: 8px;
            padding: 8px 14px;
            color: #d0d8e8;
            font-size: 13px;
        }
        QComboBox:hover { border-color: rgba(0, 188, 212, 0.25); }
        QComboBox:focus { border-color: rgba(0, 188, 212, 0.5); background: #0e1a30; }
        QComboBox::drop-down { border: none; width: 26px; }"""

        input_s = """QLineEdit {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #0c1525, stop:1 #0a1220);
            border: 1px solid #1a2d50;
            border-radius: 8px;
            padding: 8px 14px;
            color: #d0d8e8;
            font-size: 13px;
        }
        QLineEdit:hover { border-color: rgba(0, 188, 212, 0.25); }
        QLineEdit:focus { border-color: rgba(0, 188, 212, 0.5); background: #0e1a30; }"""

        btn_b = "border: 1px solid transparent; border-radius: 8px; font-weight: 600; font-size: 12px; padding: 9px 16px;"

        self.mode_combo = QtWidgets.QComboBox()
        self.mode_combo.addItems(["Local Capture", "Remote Capture"])
        self.mode_combo.currentIndexChanged.connect(self.toggle_remote_ip_field)
        self.mode_combo.setFixedWidth(140)
        self.mode_combo.setStyleSheet(combo_s)
        ml = QtWidgets.QLabel("Mode:")
        ml.setStyleSheet(lbl_s)
        layout.addWidget(ml)
        layout.addWidget(self.mode_combo)

        self.agent_ip_input = QtWidgets.QLineEdit()
        self.agent_ip_input.setPlaceholderText("Agent IP...")
        self.agent_ip_input.setVisible(False)
        self.agent_ip_input.setFixedWidth(130)
        self.agent_ip_input.setStyleSheet(input_s)
        layout.addWidget(self.agent_ip_input)

        self.interface_combo = QtWidgets.QComboBox()
        self.interface_combo.setFixedWidth(190)
        self.interface_combo.setStyleSheet(combo_s)
        il = QtWidgets.QLabel("Iface:")
        il.setStyleSheet(lbl_s)
        layout.addWidget(il)
        layout.addWidget(self.interface_combo)

        self.filter_input = QtWidgets.QLineEdit()
        self.filter_input.setPlaceholderText("Filter (e.g. tcp port 80)")
        self.filter_input.setMinimumWidth(220)
        self.filter_input.setStyleSheet(input_s)
        self.filter_input.returnPressed.connect(self._apply_filter)
        fl = QtWidgets.QLabel("Filter:")
        fl.setStyleSheet(lbl_s)
        layout.addWidget(fl)
        layout.addWidget(self.filter_input, 1)

        apply_filter_btn = QtWidgets.QPushButton("Apply")
        apply_filter_btn.setFixedWidth(78)
        apply_filter_btn.setStyleSheet(f"QPushButton {{ background-color: rgba(63, 81, 181, 0.12); color: #7986cb; border: 1px solid rgba(63, 81, 181, 0.15); {btn_b} }} QPushButton:hover {{ background-color: rgba(63, 81, 181, 0.25); color: #9fa8da; border-color: rgba(63, 81, 181, 0.30); }}")
        apply_filter_btn.clicked.connect(self._apply_filter)
        layout.addWidget(apply_filter_btn)

        self.start_btn = QtWidgets.QPushButton("Start")
        self.start_btn.setFixedWidth(80)
        self.start_btn.setStyleSheet(f"QPushButton {{ background-color: rgba(16, 185, 129, 0.10); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.12); {btn_b} }} QPushButton:hover {{ background-color: rgba(16, 185, 129, 0.22); color: #6ee7b7; border-color: rgba(16, 185, 129, 0.30); }}")
        self.start_btn.clicked.connect(self.start_capture)
        layout.addWidget(self.start_btn)

        self.stop_btn = QtWidgets.QPushButton("Stop")
        self.stop_btn.setFixedWidth(80)
        self.stop_btn.setEnabled(False)
        self.stop_btn.setStyleSheet(f"QPushButton {{ background-color: rgba(239, 68, 68, 0.10); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.12); {btn_b} }} QPushButton:hover {{ background-color: rgba(239, 68, 68, 0.22); color: #fca5a5; border-color: rgba(239, 68, 68, 0.30); }}")
        self.stop_btn.clicked.connect(self.stop_capture)
        layout.addWidget(self.stop_btn)

        self.export_btn = QtWidgets.QPushButton("Export")
        self.export_btn.setFixedWidth(80)
        self.export_btn.setStyleSheet(f"QPushButton {{ background-color: rgba(0, 188, 212, 0.08); color: #4dd0e1; border: 1px solid rgba(0, 188, 212, 0.10); {btn_b} }} QPushButton:hover {{ background-color: rgba(0, 188, 212, 0.18); color: #80deea; border-color: rgba(0, 188, 212, 0.25); }}")
        self.export_btn.clicked.connect(self.export_to_csv)
        layout.addWidget(self.export_btn)

        self.clear_btn = QtWidgets.QPushButton("Clear")
        self.clear_btn.setFixedWidth(72)
        self.clear_btn.setStyleSheet(f"QPushButton {{ background-color: rgba(148, 163, 184, 0.06); color: #94a3b8; border: 1px solid rgba(148, 163, 184, 0.08); {btn_b} }} QPushButton:hover {{ background-color: rgba(148, 163, 184, 0.14); color: #cbd5e1; border-color: rgba(148, 163, 184, 0.20); }}")
        self.clear_btn.clicked.connect(self.clear_table)
        layout.addWidget(self.clear_btn)

        refresh_btn = QtWidgets.QPushButton("Refresh")
        refresh_btn.setFixedWidth(72)
        refresh_btn.setStyleSheet(f"QPushButton {{ background-color: rgba(148, 163, 184, 0.04); color: #4e6b8a; border: 1px solid rgba(148, 163, 184, 0.06); {btn_b} }} QPushButton:hover {{ background-color: rgba(0, 188, 212, 0.10); color: #4dd0e1; border-color: rgba(0, 188, 212, 0.15); }}")
        refresh_btn.clicked.connect(self.refresh_interfaces)
        layout.addWidget(refresh_btn)

        grp.setLayout(layout)
        return grp

    def _build_table_view(self) -> QTableView:
        table = QTableView()
        table.setModel(self.packet_model)
        table.setAlternatingRowColors(True)
        table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        table.setSelectionBehavior(QAbstractItemView.SelectRows)
        table.verticalHeader().setVisible(False)

        header = table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Interactive)
        header.setStretchLastSection(False)

        for i in [3, 4, 5, 6, 7, 8, 9, 10, 12, 13]:
            header.setSectionResizeMode(i, QHeaderView.ResizeToContents)

        header.setSectionResizeMode(1, QHeaderView.Stretch)
        header.setSectionResizeMode(0, QHeaderView.Interactive)
        header.setSectionResizeMode(2, QHeaderView.Interactive)
        header.setSectionResizeMode(11, QHeaderView.Interactive)

        table.setColumnWidth(0, 70)
        table.setColumnWidth(2, 200)

        table.doubleClicked.connect(self._on_table_double_click)
        table.selectionModel().currentRowChanged.connect(self._on_row_selected)

        self.table_view = table
        return table

    def _on_row_selected(self, current: QModelIndex, previous: QModelIndex):
        if not current.isValid():
            return

        pkt = self.packet_model.get_packet_by_row(current.row())


        if pkt and hasattr(self, "packet_inspector_tab"):
            self.packet_inspector_tab.display_packet(pkt)

    def _on_table_double_click(self, index: QModelIndex):
        if not index.isValid():
            return

        pkt = self.packet_model.get_packet_by_row(index.row())
        if not pkt:
            return

        # Create and setup the dialog window
        dlg = QDialog(self)
        dlg.setWindowTitle(f"Packet Details - {index.row() + 1}")
        dlg.resize(900, 600)

        # Create the inspector viewer and display the packet
        viewer = PacketInspectorTab()
        viewer.display_packet(pkt)

        # Set the layout and show the dialog
        layout = QVBoxLayout(dlg)
        layout.addWidget(viewer)
        dlg.setLayout(layout)
        dlg.exec_()

    def _build_subtabs(self) -> QTabWidget:
        self.sub_tabs = QTabWidget()
        self.sub_tabs.setTabPosition(QTabWidget.North)

        # Set size policy to allow free resizing
        self.sub_tabs.setMinimumHeight(250)
        self.sub_tabs.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        def create_tab(cls, name: str, is_inspector: bool = False):
            try:
                if is_inspector:
                    tab = cls()
                    self.packet_inspector_tab = tab
                else:
                    tab = cls(self.data_fetcher)

                tab.setMinimumHeight(130)
                return tab
            except Exception:
                # Fallback to a dummy widget on initialization failure
                dummy = QWidget()
                dummy.setMinimumHeight(100)
                return dummy

        # Analysis sub-tabs
        self.sub_tabs.addTab(create_tab(TrafficGraphSubTab, "Traffic Graph"), "Traffic Graph")
        self.sub_tabs.addTab(create_tab(ProtocolDistributionSubTab, "Protocols"), "Protocols")
        self.sub_tabs.addTab(create_tab(TopTalkersSubTab, "Top Talkers"), "Top Talkers")
        self.sub_tabs.addTab(create_tab(PacketInspectorTab, "Packet Inspector", is_inspector=True),
                             "Packet Inspector")

        return self.sub_tabs

    def refresh_interfaces(self):
        self.interface_combo.clear()
        self.interface_combo.addItem("Loading...")
        self.data_fetcher.fetch_network_interfaces()

    def handle_interfaces(self, interfaces: List[str]):
        self.interface_combo.clear()

        items_to_add = interfaces if interfaces else ["No Interfaces Found"]
        self.interface_combo.addItems(items_to_add)

    def export_to_csv(self):
        import csv
        from datetime import datetime
        from PyQt5.QtWidgets import QFileDialog, QMessageBox

        row_count = self.packet_model.rowCount()
        if row_count == 0:
            QMessageBox.warning(self, "تنبيه", "لا توجد حزم ملتقطة لتصديرها حالياً.")
            return

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        default_name = f"spydera_packets_{timestamp}.csv"

        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "حفظ سجل الحزم",
            default_name,
            "CSV Files (*.csv);;All Files (*)"
        )

        if not file_path:
            return

        try:
            with open(file_path, 'w', newline='', encoding='utf-8-sig') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow(TABLE_HEADERS)

                for row in range(row_count):
                    pkt = self.packet_model.get_packet_by_row(row)
                    if pkt:
                        writer.writerow([
                            row + 1,
                            pkt.get("time") or pkt.get("timestamp", "N/A"),
                            pkt.get("interface", "Unknown"),
                            pkt.get("src", "N/A"),
                            pkt.get("dst", "N/A"),
                            pkt.get("proto", "OTHER"),
                            f"{pkt.get('src_port', '')}:{pkt.get('dst_port', '')}",
                            pkt.get("flags", "-"),
                            pkt.get("ttl", "N/A"),
                            pkt.get("window", "N/A"),
                            pkt.get("len", 0),
                            pkt.get("type", "Data"),
                            pkt.get("src_mac", "N/A"),
                            pkt.get("dst_mac", "N/A")
                        ])

            QMessageBox.information(self, "نجاح التصدير", f"تم حفظ {row_count} حزمة بنجاح في:\n{file_path}")

        except Exception as e:
            QMessageBox.critical(self, "خطأ في التصدير", f"حدث خطأ أثناء محاولة حفظ الملف:\n{str(e)}")
    def toggle_remote_ip_field(self, index: int):
        is_remote = (self.mode_combo.currentText() == "Remote Capture")
        self.agent_ip_input.setVisible(is_remote)
        self.interface_combo.setEnabled(not is_remote)

    def _restart_packet_timer(self):
        self.packet_timer.stop()
        if self.capturing:
            self.packet_timer.start()

    def _apply_filter(self):
        filter_string = self.filter_input.text().strip()
        if not filter_string:
            self.current_filter = ""
            self.clear_table()
            QMessageBox.information(self, "Filter Cleared", "Packet filter has been cleared. Capturing all traffic.")
            if self.capturing:
                self._restart_packet_timer()
            return

        self.current_filter = filter_string

        if self.capturing:
            self.clear_table()
            self._restart_packet_timer()
        else:
            QMessageBox.information(self, "Filter Stored", f"Filter '{filter_string}' stored. It will be applied on capture start.")

    def _execute_safe_fetch(self):
        if not self._is_tab_active() or not self.capturing:
            return
        self.data_fetcher.fetch_packets(filter_string=self.current_filter, limit=100)

    def _set_input_controls_enabled(self, enabled: bool):
        self.mode_combo.setEnabled(enabled)
        self.interface_combo.setEnabled(enabled)
        self.agent_ip_input.setEnabled(enabled)

    def start_capture(self):
        if self.capturing:
            return

        mode = self.mode_combo.currentText()
        iface, agent = None, None

        if mode == "Remote Capture":
            agent = self.agent_ip_input.text().strip()
            if not agent:
                QMessageBox.warning(self, "Input Error", "Please enter a valid Agent IP.")
                return
        else:
            iface = self.interface_combo.currentText().strip()
            if not iface or iface.lower().startswith("no"):
                QMessageBox.warning(self, "Input Error", "Please select a valid network interface.")
                return

        self._set_input_controls_enabled(False)
        self.start_btn.setEnabled(False)
        self.stop_btn.setEnabled(True)
        self._set_ui_state_starting()
        self.table_view.setSortingEnabled(False)
        self.last_seen_timestamp = 0.0

        try:
            self.data_fetcher.fetch_start_capture(
                mode="local" if mode == "Local Capture" else "remote",
                agent=agent,
                iface=iface or "",
                bpf_filter=self.current_filter
            )
        except Exception as e:
            QMessageBox.critical(self, "Capture Request Error", f"Failed to send start request to server:\n{e}")
            self._reset_buttons()
            self._set_input_controls_enabled(True)
            self.table_view.setSortingEnabled(True)

    def stop_capture(self):
        if not self.capturing:
            return

        self.start_btn.setEnabled(False)
        self.stop_btn.setEnabled(False)
        self._set_ui_state_stopping()

        try:
            self.packet_timer.stop()
            self.data_fetcher.fetch_stop_capture()
            self.capturing = False
            self.table_view.setSortingEnabled(True)
        except Exception as e:
            QMessageBox.critical(self, "Stop Error", f"Failed to send stop request:\n{e}")
            self._reset_buttons()
            self._set_input_controls_enabled(True)
            self.table_view.setSortingEnabled(True)
            return

        QTimer.singleShot(5000, self._check_and_force_reset)

    def _check_and_force_reset(self):
        if not self.start_btn.isEnabled():
            self._reset_buttons()
            self._set_input_controls_enabled(True)

    def clear_table(self):
        self.packet_model.clear()
        self.last_seen_timestamp = 0.0

    def _on_request_success(self, tag: str):
        if tag == "start_capture":
            self.capturing = True
            self.packet_timer.start()
            self._set_ui_state_running()
        elif tag == "stop_capture":
            self.packet_timer.stop()
            self.capturing = False
            self._reset_buttons()
            self._set_input_controls_enabled(True)

    def _on_request_error(self, error_type: str, message: str):
        self.is_fetching = False
        QMessageBox.critical(self, f"API Error ({error_type})", message)
        self.packet_timer.stop()
        self.capturing = False
        self._reset_buttons()
        self._set_input_controls_enabled(True)

    def on_packets_fetched(self, packets: List[Dict[str, Any]]):
        try:
            if not packets:
                return
            from PyQt5.QtCore import QTimer
            QTimer.singleShot(0, lambda: self._update_packet_table(packets))
        except Exception:
            pass

    def _update_packet_table(self, packets: List[Dict[str, Any]]):
        try:
            if not packets or not isinstance(packets, list):
                return

            if not hasattr(self, "_last_batch"):
                self._last_batch = []

            def make_sig(p):
                if not isinstance(p, dict):
                    return ""
                return (
                    str(p.get('time') or p.get('timestamp') or ""),
                    str(p.get('src') or p.get('src_ip') or ""),
                    str(p.get('dst') or p.get('dst_ip') or ""),
                    str(p.get('proto') or p.get('protocol') or ""),
                    str(p.get('len') or p.get('byte_count') or ""),
                    str(p.get('src_port') or ""),
                    str(p.get('dst_port') or ""),
                    str(p.get('flags') or "")
                )

            new_sigs = [make_sig(p) for p in packets if isinstance(p, dict)]
            old_sigs = [make_sig(p) for p in self._last_batch if isinstance(p, dict)]

            overlap_idx = 0
            for i in range(len(old_sigs)):
                if old_sigs[i:] == new_sigs[:len(old_sigs) - i]:
                    overlap_idx = len(old_sigs) - i
                    break

            new_unique_packets = packets[overlap_idx:]

            self._last_batch = packets.copy()

            if not new_unique_packets:
                return

            import copy
            safe_packets = copy.deepcopy(new_unique_packets)

            scrollbar = self.table_view.verticalScrollBar()
            was_at_bottom = scrollbar.value() >= (scrollbar.maximum() - 50)

            self.packet_model.add_packets(safe_packets)

            if was_at_bottom:
                self.table_view.scrollToBottom()

        except Exception as e:
            import traceback
            print(f"⚠️ UI Update Error: {e}")
            traceback.print_exc()
    def _set_ui_state_starting(self):
        self.start_btn.setEnabled(False)
        self.start_btn.setText("⏳ Starting...")
        self.stop_btn.setEnabled(False)

    def _set_ui_state_stopping(self):
        self.stop_btn.setEnabled(False)
        self.stop_btn.setText("⏳ Stopping...")
        self.start_btn.setEnabled(False)

    def _set_ui_state_running(self):
        self.start_btn.setEnabled(False)
        self.start_btn.setText("▶ Start Capture")
        self.stop_btn.setEnabled(True)
        self.stop_btn.setText("⏹ Stop Capture")

    def _reset_buttons(self):
        self.start_btn.setEnabled(True)
        self.start_btn.setText("▶ Start Capture")
        self.stop_btn.setEnabled(False)
        self.stop_btn.setText("⏹ Stop Capture")

    def closeEvent(self, event):
        try:
            if hasattr(self, 'packet_timer') and self.packet_timer:
                self.packet_timer.stop()
        except Exception:
            pass
        event.accept()
class TrafficGraphSubTab(QtWidgets.QWidget):
    """
    Elegant real-time traffic graph sub-tab.
    Shows live upload/download rates with animated updates.
    """

    def __init__(self, data_fetcher, parent=None):
        super().__init__(parent)
        self.data_fetcher = data_fetcher
        self._setup_ui()
        self._connect_signals()
        self.traffic_data = []
        self.max_points = 60
        self._setup_timer()


    def _setup_ui(self):
        main_layout = QtWidgets.QVBoxLayout(self)
        main_layout.setContentsMargins(8, 8, 8, 8)
        main_layout.setSpacing(8)

        # ====== Graph Container ======
        self.graph_container = QtWidgets.QFrame()
        self.graph_container.setStyleSheet("""
            QFrame {
                background-color: qlineargradient(
                    x1:0, y1:0, x2:0, y2:1,
                    stop:0 #1b2735, stop:1 #141c27
                );
                border-radius: 10px;
                border: 1px solid #00e5ff33;
            }
        """)
        graph_layout = QtWidgets.QVBoxLayout(self.graph_container)
        graph_layout.setContentsMargins(6, 6, 6, 6)

        self.graph_widget = pg.PlotWidget()
        self.graph_widget.setBackground(None)
        self.graph_widget.showGrid(x=True, y=True, alpha=0.15)
        self.graph_widget.setLabel('left', 'Speed', units='B/s', color='#00e5ff')
        self.graph_widget.setLabel('bottom', 'Time (s)', color='#aaaaaa')
        self.graph_widget.getAxis('left').setStyle(tickFont=QtGui.QFont("Segoe UI", 8))
        self.graph_widget.getAxis('bottom').setStyle(tickFont=QtGui.QFont("Segoe UI", 8))
        self.graph_widget.setYRange(0, 1024 * 1024)

        pen = pg.mkPen(color='#00e5ff', width=2)
        brush = pg.mkBrush(QtGui.QColor(0, 229, 255, 50))
        self.curve = self.graph_widget.plot(pen=pen, fillLevel=0, brush=brush)

        graph_layout.addWidget(self.graph_widget)
        main_layout.addWidget(self.graph_container)

        # ====== Info Labels ======
        info_layout = QtWidgets.QHBoxLayout()
        info_layout.setSpacing(10)

        self.download_label = QtWidgets.QLabel("⬇ Download: 0 KB/s")
        self.upload_label = QtWidgets.QLabel("⬆ Upload: 0 KB/s")

        label_style = """
            color: #00e5ff;
            font-size: 13px;
            font-weight: bold;
            font-family: 'Segoe UI';
        """
        self.download_label.setStyleSheet(label_style)
        self.upload_label.setStyleSheet(label_style)

        info_layout.addWidget(self.download_label)
        info_layout.addWidget(self.upload_label)
        info_layout.addStretch()
        main_layout.addLayout(info_layout)

        # ====== Status Area ======
        self.status_label = QtWidgets.QLabel("")
        self.status_label.setStyleSheet("color: #aaaaaa; font-size: 11px;")
        self.status_label.setAlignment(QtCore.Qt.AlignRight)
        main_layout.addWidget(self.status_label)

    def _setup_timer(self):
        """Setup timer to regularly fetch traffic data"""
        self.update_timer = QtCore.QTimer(self)
        self.update_timer.setInterval(2000)  # Update every second
        self.update_timer.timeout.connect(self._fetch_traffic_rate)
        self.update_timer.start()

    def _fetch_traffic_rate(self):
        if not self.isVisible(): return
        self.data_fetcher.fetch_traffic_rate()


    def _connect_signals(self):
        # استخدم الإشارات الصحيحة من DataFetcher
        self.data_fetcher.traffic_rate_fetched.connect(self.update_graph)
        self.data_fetcher.error_occurred.connect(self.handle_error)
        self.data_fetcher.loading_started.connect(self.show_loading)
        self.data_fetcher.loading_finished.connect(self.hide_loading)

    # =============================
    def update_graph(self, rate_data):
        """Update the graph with new traffic rate data"""
        try:
            rate_bps = rate_data.get("rate_bps", 0)

            # تحويل البايت إلى KB/s أو MB/s حسب الحجم
            if rate_bps < 1024:
                rate_str = f"{rate_bps:.1f} B/s"
            elif rate_bps < 1024 * 1024:
                rate_str = f"{rate_bps / 1024:.1f} KB/s"
            else:
                rate_str = f"{rate_bps / (1024 * 1024):.1f} MB/s"

            # نفترض أن 70% تحميل و30% رفع كمثال
            download_rate = rate_bps * 0.7
            upload_rate = rate_bps * 0.3

            # تحديث الرسم البياني
            self.traffic_data.append(rate_bps)
            if len(self.traffic_data) > self.max_points:
                self.traffic_data.pop(0)

            # Update graph
            self.curve.setData(self.traffic_data)
            max_value = max(self.traffic_data) if self.traffic_data else 1024 * 8
            self.graph_widget.setYRange(0, int(max(1024 * 8, max_value * 1.2)))

            # Update labels
            self.download_label.setText(f"⬇ {self._format_speed(download_rate)}")
            self.upload_label.setText(f"⬆ {self._format_speed(upload_rate)}")

            # Add subtle animation
            self._animate_label(self.download_label)
            self._animate_label(self.upload_label)

            self.status_label.setText(f"Live traffic: {rate_str}")
            self.status_label.setStyleSheet("color: #aaaaaa; font-size: 11px;")
        except Exception as e:
            self.handle_error("traffic", str(e))

    # =============================
    # ⚠️ Error Handling
    # =============================
    def handle_error(self, error_type, message):
        self.status_label.setText(f"Error: {message}")
        self.status_label.setStyleSheet("color: #ff4d4f; font-size: 11px;")

    def show_loading(self, tag):
        if tag == "traffic_rate":
            self.status_label.setText("Loading traffic data...")
            self.status_label.setStyleSheet("color: #94a3b8; font-size: 11px;")

    def hide_loading(self, tag):
        if tag == "traffic_rate":
            self.status_label.setStyleSheet("color: #aaaaaa; font-size: 11px;")

    # =============================
    # 💡 Helper Functions
    # =============================
    def _format_speed(self, bytes_per_sec: float) -> str:
        if bytes_per_sec < 1024:
            return f"{bytes_per_sec:.0f} B/s"
        elif bytes_per_sec < 1024 ** 2:
            return f"{bytes_per_sec / 1024:.1f} KB/s"
        else:
            return f"{bytes_per_sec / (1024 ** 2):.2f} MB/s"

    def _animate_label(self, label: QtWidgets.QLabel):
        # Simple fade-in animation for updates
        effect = QtWidgets.QGraphicsOpacityEffect()
        label.setGraphicsEffect(effect)
        anim = QtCore.QPropertyAnimation(effect, b"opacity")
        anim.setDuration(250)
        anim.setStartValue(0.4)
        anim.setEndValue(1.0)
        anim.start(QtCore.QAbstractAnimation.DeleteWhenStopped)


class ProtocolDistributionSubTab(QWidget):
    def __init__(self, data_fetcher: DataFetcher):
        super().__init__()
        self.data_fetcher = data_fetcher
        self.total_packets = 0
        self.protocol_colors: Dict[str, str] = {}

        # إعداد الواجهة
        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 6, 8, 6)
        layout.setSpacing(6)

        # معلومات إضافية
        info_layout = QHBoxLayout()
        info_layout.setSpacing(12)

        self.total_label = QLabel("Total: 0")
        self.total_label.setStyleSheet("color: #94a3b8; font-size: 12px;")
        info_layout.addWidget(self.total_label)

        self.peak_label = QLabel("Top: N/A")
        self.peak_label.setStyleSheet("color: #00e5ff; font-size: 12px;")
        info_layout.addWidget(self.peak_label)

        layout.addLayout(info_layout)

        # منطقة العرض الرئيسية (لإطار الخلفية والتظليل)
        self.content_area = QFrame()
        self.content_area.setStyleSheet("""
            background-color: #1e293b;
            border-radius: 6px;
            border: 1px solid #334155;
        """)
        self.content_area.setContentsMargins(0, 0, 0, 0)

        # حاوية رئيسية داخل content_area
        content_layout = QVBoxLayout(self.content_area)
        content_layout.setContentsMargins(4, 4, 4, 4)
        content_layout.setSpacing(1)

        # منطقة التمرير
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setFrameShape(QFrame.NoFrame)
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scroll_area.setStyleSheet("background-color: transparent; border: none;")

        # الحاوية التي ستوضع داخل منطقة التمرير (الكونتينر الفعلي لقائمة البروتوكولات)
        self.scroll_content = QWidget()
        self.scroll_content.setStyleSheet("background-color: transparent;")
        self.scroll_area.setWidget(self.scroll_content)

        # تخطيط قائمة البروتوكولات (QVBoxLayout) داخل الحاوية القابلة للتمرير
        self.protocol_list = QVBoxLayout(self.scroll_content)
        self.protocol_list.setContentsMargins(0, 0, 0, 0)
        self.protocol_list.setSpacing(1)
        self.protocol_list.setAlignment(Qt.AlignTop)  # لضمان أن العناصر تتراص للأعلى

        content_layout.addWidget(self.scroll_area)
        layout.addWidget(self.content_area, 1)

        # مؤشر التحميل
        self.loading_indicator = QLabel("Loading...")
        self.loading_indicator.setAlignment(Qt.AlignCenter)
        self.loading_indicator.setStyleSheet("color: #94a3b8; font-size: 12px;")
        self.loading_indicator.hide()
        layout.addWidget(self.loading_indicator)

        # حالة الخطأ
        self.error_label = QLabel("❌ Failed")
        self.error_label.setAlignment(Qt.AlignCenter)
        self.error_label.setStyleSheet("color: #ef4444; font-size: 12px;")
        self.error_label.hide()
        layout.addWidget(self.error_label)

        # ربط الإشارات
        self.data_fetcher.protocol_distribution_fetched.connect(self.update_protocol_distribution)
        self.data_fetcher.error_occurred.connect(self.handle_error)
        self.data_fetcher.loading_started.connect(self.show_loading)
        self.data_fetcher.loading_finished.connect(self.hide_loading)

        # بدء التحديثات
        self.update_timer = QTimer(self)
        self.update_timer.setInterval(2000)
        self.update_timer.timeout.connect(self.fetch_protocol_distribution)
        self.update_timer.start()

        self.show_loading("protocol_distribution")

    def fetch_protocol_distribution(self):
        if not self.isVisible(): return
        self.data_fetcher.fetch_protocol_distribution()
    def update_protocol_distribution(self, protocols: dict):
        self.error_label.hide()
        self.loading_indicator.hide()

        if not protocols:
            for i in range(self.protocol_list.count()):
                item = self.protocol_list.itemAt(i)
                if item and item.widget():
                    item.widget().hide()
            self.total_packets = 0
            self.total_label.setText("Total: 0")
            self.peak_label.setText("Top: N/A")
            return

        self.total_packets = sum(protocols.values())
        self.total_label.setText(f"Total: {self.total_packets}")

        sorted_protocols = sorted(protocols.items(), key=lambda x: x[1], reverse=True)

        if sorted_protocols:
            self.peak_label.setText(f"Top: {sorted_protocols[0][0]}")

        self._generate_protocol_colors(protocols)

        existing_count = self.protocol_list.count()

        for i, (protocol, count) in enumerate(sorted_protocols):
            percentage = (count / self.total_packets) * 100 if self.total_packets > 0 else 0
            color = self.protocol_colors.get(protocol, '#00e5ff')
            percentage_int = max(1, int(percentage))

            if i < existing_count:
                item = self.protocol_list.itemAt(i)
                if item and item.widget():
                    widget = item.widget()
                    widget.show()

                    layout = widget.layout()

                    color_box = layout.itemAt(0).widget()
                    color_box.setStyleSheet(f"background-color: {color}; border-radius: 2px;")

                    name_label = layout.itemAt(1).widget()
                    name_label.setText(protocol)
                    name_label.setStyleSheet(f"color: {color};")

                    count_label = layout.itemAt(2).widget()
                    count_label.setText(f"{count}")

                    bar_container = layout.itemAt(3).widget()
                    bar_layout = bar_container.layout()
                    bar_widget = bar_layout.itemAt(0).widget()
                    bar_widget.setStyleSheet(f"background-color: {color}; border-radius: 3px;")

                    bar_layout.setStretch(0, percentage_int)
                    bar_layout.setStretch(1, 100 - percentage_int)

                    percent_label = layout.itemAt(4).widget()
                    percent_label.setText(f"{percentage:.1f}%")
            else:
                self._add_protocol_item(protocol, count, self.total_packets)

        for i in range(len(sorted_protocols), existing_count):
            item = self.protocol_list.itemAt(i)
            if item and item.widget():
                item.widget().hide()

    def _add_empty_message(self):
        empty_item = QWidget()
        empty_layout = QHBoxLayout(empty_item)
        empty_layout.setContentsMargins(8, 8, 8, 8)

        empty_label = QLabel("No data")
        empty_label.setStyleSheet("color: #94a3b8;")
        empty_label.setAlignment(Qt.AlignCenter)
        empty_layout.addWidget(empty_label)

        self.protocol_list.addWidget(empty_item)

    def _generate_protocol_colors(self, protocols: dict):
        """Create a consistent color for each protocol."""
        if not self.protocol_colors:
            base_colors = [
                "#00e5ff", "#00b0ff", "#0080ff", "#448aff", "#8c9eff",
                "#f44336", "#e91e63", "#9c27b0", "#673ab7", "#3f51b5",
                "#2196f3", "#03a9f4", "#00bcd4", "#009688", "#4caf50"
            ]

            # Ensure new protocols get a color without changing existing ones
            protocol_names = list(protocols.keys())
            existing_count = len(self.protocol_colors)

            for protocol in protocol_names:
                if protocol not in self.protocol_colors:
                    index = existing_count % len(base_colors)
                    self.protocol_colors[protocol] = base_colors[index]
                    existing_count += 1

    def _add_protocol_item(self, protocol: str, count: int, total: int):
        percentage = (count / total) * 100 if total > 0 else 0
        color = self.protocol_colors.get(protocol, '#00e5ff')

        # إنشاء عنصر واجهة المستخدم
        item_widget = QWidget()
        item_widget.setStyleSheet("border-radius: 3px;")
        item_widget.setFixedHeight(30)  # لتنظيم ارتفاع الصف

        item_layout = QHBoxLayout(item_widget)
        item_layout.setContentsMargins(4, 3, 4, 3)
        item_layout.setSpacing(8)

        # مربع لون البروتوكول
        color_box = QLabel()
        color_box.setFixedSize(10, 10)
        color_box.setStyleSheet(
            f"background-color: {color}; border-radius: 2px;")
        item_layout.addWidget(color_box)

        # اسم البروتوكول
        protocol_label = QLabel(protocol)
        protocol_label.setStyleSheet(f"color: {color};")
        protocol_label.setFont(QFont("Segoe UI", 9))
        item_layout.addWidget(protocol_label, 3)

        # العدد
        count_label = QLabel(f"{count}")
        count_label.setStyleSheet("color: #e2e8f0;")
        count_label.setFont(QFont("Consolas", 9))
        count_label.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        item_layout.addWidget(count_label, 2)

        # الرسم البياني الصغير (شريط أفقي)
        bar_container = QFrame()
        bar_container.setFixedHeight(6)
        bar_container.setStyleSheet("""
            background-color: #334155;
            border-radius: 3px;
        """)

        # تخطيط لشريط النسبة
        bar_layout = QHBoxLayout(bar_container)
        bar_layout.setContentsMargins(0, 0, 0, 0)
        bar_layout.setSpacing(0)

        bar = QFrame()
        bar.setFixedHeight(6)
        bar.setStyleSheet(f"""
            background-color: {color};
            border-radius: 3px;
        """)

        # لضمان عدم وجود مشكلة عند نسبة 0% أو 100%
        percentage_int = max(1, int(percentage)) if percentage > 0 else 0

        bar_layout.addWidget(bar, percentage_int)
        bar_layout.addStretch(100 - percentage_int)  # باقي المساحة

        item_layout.addWidget(bar_container, 4)

        # النسبة المئوية
        percent_label = QLabel(f"{percentage:.1f}%")
        percent_label.setStyleSheet("color: #94a3b8; font-size: 9px;")
        percent_label.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        item_layout.addWidget(percent_label, 1)

        self.protocol_list.addWidget(item_widget)

    def show_loading(self, tag: str):
        if tag == "protocol_distribution":
            self.loading_indicator.show()
            self.content_area.hide()
            self.total_label.hide()
            self.peak_label.hide()
            self.error_label.hide()

    def hide_loading(self, tag: str):
        if tag == "protocol_distribution":
            self.loading_indicator.hide()
            self.content_area.show()
            self.total_label.show()
            self.peak_label.show()

    def handle_error(self, error_msg: str):
        self.error_label.setText(f"❌ {error_msg}")
        self.error_label.show()
        self.content_area.hide()
        self.total_label.hide()
        self.peak_label.hide()
        self.loading_indicator.hide()

class TopTalkersSubTab(QWidget):
    def __init__(self, data_fetcher: "DataFetcher"):
        super().__init__()
        self.data_fetcher = data_fetcher
        self.is_frozen = False
        self.current_talkers = []
        self.blocked_ips = set()
        self.settings = QSettings("NetworkMonitor", "TopTalkers")

        # تحميل الإعدادات المحفوظة
        self.load_settings()

        # إعداد الواجهة
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(8)

        # منطقة التحكم
        controls_layout = QHBoxLayout()

        # زر التجميد
        self.freeze_btn = QPushButton("⏸ Freeze")
        self.freeze_btn.setCheckable(True)
        self.freeze_btn.setChecked(False)
        self.freeze_btn.clicked.connect(self.toggle_freeze)
        self.freeze_btn.setStyleSheet("""
            QPushButton {
                background-color: #334155;
                color: #e2e8f0;
                border: none;
                border-radius: 4px;
                padding: 5px 10px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #475569;
            }
            QPushButton:checked {
                background-color: #00e5ff;
                color: #0f172a;
            }
        """)
        controls_layout.addWidget(self.freeze_btn)

        # قائمة تحديد الحد
        controls_layout.addWidget(QLabel("Show:"))
        self.limit_combo = QComboBox()
        self.limit_combo.addItems(["Top 5", "Top 10", "Top 20", "Top 50"])
        self.limit_combo.setCurrentIndex(1)  # Top 10 كافتراضي
        self.limit_combo.setStyleSheet("""
            QComboBox {
                background-color: #334155;
                color: #e2e8f0;
                border: 1px solid #475569;
                border-radius: 4px;
                padding: 2px 5px;
            }
            QComboBox:hover {
                border-color: #00e5ff;
            }
        """)
        self.limit_combo.currentIndexChanged.connect(self.update_limit)
        controls_layout.addWidget(self.limit_combo)

        # زر التحديث اليدوي
        refresh_btn = QPushButton("🔄 Refresh")
        refresh_btn.clicked.connect(self.manual_refresh)
        refresh_btn.setStyleSheet("""
            QPushButton {
                background-color: #334155;
                color: #e2e8f0;
                border: none;
                border-radius: 4px;
                padding: 5px 10px;
            }
            QPushButton:hover {
                background-color: #475569;
            }
        """)
        controls_layout.addWidget(refresh_btn)

        # قائمة الخيارات
        options_btn = QToolButton()
        options_btn.setText("⋮")
        options_btn.setPopupMode(QToolButton.InstantPopup)
        options_btn.setStyleSheet("""
            QToolButton {
                width: 24px;
                height: 24px;
                background-color: #334155;
                color: #e2e8f0;
                border-radius: 12px;
                font-weight: bold;
                font-size: 14px;
            }
            QToolButton:hover {
                background-color: #475569;
            }
        """)

        options_menu = QMenu(options_btn)

        # خيار حظر IP
        block_action = options_menu.addAction("Block Selected IPs")
        block_action.triggered.connect(self.block_selected_ips)

        # خيار إزالة الحظر
        unblock_action = options_menu.addAction("Unblock All IPs")
        unblock_action.triggered.connect(self.unblock_all_ips)

        # خيار تصدير البيانات
        export_action = options_menu.addAction("Export to CSV")
        export_action.triggered.connect(self.export_to_csv)

        # خيار تصفية النتائج
        filter_action = options_menu.addAction("Filter by Protocol...")
        filter_action.triggered.connect(self.show_filter_dialog)

        options_btn.setMenu(options_menu)
        controls_layout.addWidget(options_btn)

        controls_layout.addStretch()

        # معلومات الحظر
        self.blocked_info = QLabel()
        self.update_blocked_info()
        self.blocked_info.setStyleSheet("color: #ef4444; font-size: 12px;")
        self.blocked_info.hide()
        controls_layout.addWidget(self.blocked_info)

        layout.addLayout(controls_layout)

        # =====================
        # جدول Top Talkers
        # =====================
        self.table = QTableWidget()
        self.table.setColumnCount(4)  # إضافة عمود للإجراءات
        self.table.setHorizontalHeaderLabels(["IP Address", "Traffic Volume", "Rank", "Actions"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setAlternatingRowColors(True)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setShowGrid(True)
        self.table.verticalHeader().setVisible(False)
        self.table.setGridStyle(Qt.DotLine)

        # تحسين التفاعل
        self.table.cellDoubleClicked.connect(self.on_cell_double_clicked)

        # Dark theme styling
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: #151d28;
                color: #c5c8c6;
                border: 1px solid #334155;
                font-family: "Consolas", monospace;
                font-size: 13px;
                gridline-color: #334155;
            }
            QHeaderView::section {
                background-color: #0f172a;
                color: #00e5ff;
                padding: 6px;
                border: none;
                font-weight: bold;
                font-size: 12px;
                border-bottom: 1px solid #334155;
            }
            QTableWidget::item:selected {
                background-color: rgba(0, 229, 255, 0.2);
                color: #ffffff;
            }
            QTableWidget::item {
                padding: 4px;
            }
        """)
        layout.addWidget(self.table)

        # حالة الخطأ
        self.error_label = QLabel("Failed to load top talkers data")
        self.error_label.setStyleSheet("color: #ef4444; font-style: italic;")
        self.error_label.setAlignment(Qt.AlignCenter)
        self.error_label.hide()
        layout.addWidget(self.error_label)

        # مؤشر التحميل
        self.loading_label = QLabel("Loading top talkers data...")
        self.loading_label.setStyleSheet("color: #94a3b8;")
        self.loading_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.loading_label)

        # =====================
        # ربط السيجنال بالتحديث
        # =====================
        self.data_fetcher.top_talkers_fetched.connect(self.update_table)
        self.data_fetcher.error_occurred.connect(self.handle_error)
        self.data_fetcher.loading_started.connect(self.show_loading)
        self.data_fetcher.loading_finished.connect(self.hide_loading)

        # =====================
        # تايمر يطلب البيانات من السيرفر
        # =====================
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.fetch_top_talkers)
        self.timer.start(3000)  # كل 3 ثواني

        # عرض التحميل الابتدائي
        self.show_loading("top_talkers")
        self.data_fetcher.fetch_top_talkers(limit=self.get_current_limit())

    def load_settings(self):
        """تحميل الإعدادات المحفوظة"""
        self.blocked_ips = set(self.settings.value("blocked_ips", []))

    def save_settings(self):
        """حفظ الإعدادات"""
        self.settings.setValue("blocked_ips", list(self.blocked_ips))

    def get_current_limit(self):
        """الحصول على الحد الحالي من قائمة الاختيار"""
        return int(self.limit_combo.currentText().split()[1])

    def update_limit(self):
        """تحديث الحد وطلب البيانات الجديدة"""
        self.fetch_top_talkers()

    def fetch_top_talkers(self):
        if not self.isVisible(): return
        if not self.is_frozen:
            self.data_fetcher.fetch_top_talkers(limit=self.get_current_limit())

    def manual_refresh(self):
        """تحديث يدوي للبيانات"""
        self.fetch_top_talkers()

    def toggle_freeze(self, is_frozen):
        """تجميد أو استئناف التحديثات"""
        self.is_frozen = is_frozen
        self.freeze_btn.setText("⏵ Unfreeze" if is_frozen else "⏸ Freeze")

        if not is_frozen:
            # استئناف التحديثات
            self.fetch_top_talkers()

    def update_table(self, talkers: list):
        self.hide_loading("top_talkers")
        self.error_label.hide()

        if not isinstance(talkers, list):
            talkers = []

        self.current_talkers = talkers

        self.table.setUpdatesEnabled(False)
        self.table.setSortingEnabled(False)

        self.table.setRowCount(len(talkers))

        for row, t in enumerate(talkers):
            ip = t.get("ip", "-")
            bytes_val = t.get("bytes", 0)
            rank = str(t.get("rank", "-"))
            is_blocked = ip in self.blocked_ips

            ip_item = self.table.item(row, 0)
            if not ip_item:
                ip_item = QTableWidgetItem(ip)
                self.table.setItem(row, 0, ip_item)
            else:
                ip_item.setText(ip)

            if is_blocked:
                ip_item.setForeground(QColor("#ef4444"))
                ip_item.setToolTip("This IP is blocked")
            else:
                ip_item.setForeground(QColor("#c5c8c6"))
                ip_item.setToolTip("")

            traffic_str = self.format_bytes(bytes_val)
            traffic_item = self.table.item(row, 1)
            if not traffic_item:
                traffic_item = QTableWidgetItem(traffic_str)
                self.table.setItem(row, 1, traffic_item)
            else:
                traffic_item.setText(traffic_str)

            if bytes_val > 100 * 1024 * 1024:
                traffic_item.setForeground(QColor("#ef4444"))
            elif bytes_val > 10 * 1024 * 1024:
                traffic_item.setForeground(QColor("#f59f00"))
            else:
                traffic_item.setForeground(QColor("#c5c8c6"))

            rank_item = self.table.item(row, 2)
            if not rank_item:
                rank_item = QTableWidgetItem(rank)
                self.table.setItem(row, 2, rank_item)
            else:
                rank_item.setText(rank)

            actions_widget = QWidget()
            actions_layout = QHBoxLayout(actions_widget)
            actions_layout.setContentsMargins(5, 2, 5, 2)
            actions_layout.setSpacing(5)

            block_text = "Unblock" if is_blocked else "Block"
            bg_color = '#ef4444' if is_blocked else '#334155'
            hover_color = '#b91c1c' if is_blocked else '#475569'

            block_btn = QPushButton(block_text)
            block_btn.setFixedSize(60, 24)
            block_btn.setStyleSheet(
                f"QPushButton {{ background-color: {bg_color}; color: white; border-radius: 4px; font-size: 11px; }} QPushButton:hover {{ background-color: {hover_color}; }}")
            block_btn.clicked.connect(partial(self.toggle_block_ip, ip))

            details_btn = QPushButton("Details")
            details_btn.setFixedSize(60, 24)
            details_btn.setStyleSheet(
                "QPushButton { background-color: #334155; color: white; border-radius: 4px; font-size: 11px; } QPushButton:hover { background-color: #475569; }")
            details_btn.clicked.connect(partial(self.show_ip_details, ip))

            actions_layout.addWidget(block_btn)
            actions_layout.addWidget(details_btn)

            self.table.setCellWidget(row, 3, actions_widget)

        self.update_blocked_info()
        self.table.setSortingEnabled(True)
        self.table.setUpdatesEnabled(True)
    def format_bytes(self, num_bytes):
        """تنسيق حجم البايت إلى وحدة مناسبة"""
        if num_bytes < 1024:
            return f"{num_bytes} B"
        elif num_bytes < 1024 * 1024:
            return f"{num_bytes / 1024:.1f} KB"
        elif num_bytes < 1024 * 1024 * 1024:
            return f"{num_bytes / (1024 * 1024):.1f} MB"
        else:
            return f"{num_bytes / (1024 * 1024 * 1024):.1f} GB"

    def on_cell_double_clicked(self, row, column):
        """التعامل مع النقر المزدوج على خلية"""
        ip = self.table.item(row, 0).text()
        if column == 0:  # النقر على عنوان IP
            self.show_ip_details(ip)
        elif column == 1:  # النقر على حجم الترافيك
            self.toggle_block_ip(ip)

    def toggle_block_ip(self, ip):
        """حظر أو إلغاء حظر IP"""
        if ip in self.blocked_ips:
            self.blocked_ips.remove(ip)
            QMessageBox.information(self, "IP Unblocked", f"IP {ip} has been unblocked.")
        else:
            self.blocked_ips.add(ip)
            QMessageBox.information(self, "IP Blocked", f"IP {ip} has been blocked.")

        self.save_settings()
        self.update_table(self.current_talkers)

    def block_selected_ips(self):
        """حظر عناوين IP المحددة"""
        selected_rows = set()
        for item in self.table.selectedItems():
            selected_rows.add(item.row())

        if not selected_rows:
            QMessageBox.warning(self, "No Selection", "Please select IPs to block.")
            return

        for row in selected_rows:
            ip = self.table.item(row, 0).text()
            self.blocked_ips.add(ip)

        self.save_settings()
        self.update_table(self.current_talkers)
        QMessageBox.information(self, "IPs Blocked", f"Blocked {len(selected_rows)} IP addresses.")

    def unblock_all_ips(self):
        """إلغاء حظر جميع عناوين IP"""
        if not self.blocked_ips:
            QMessageBox.information(self, "No Blocked IPs", "There are no blocked IPs to unblock.")
            return

        reply = QMessageBox.question(
            self,
            "Confirm Unblock",
            f"Are you sure you want to unblock {len(self.blocked_ips)} IP addresses?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            self.blocked_ips.clear()
            self.save_settings()
            self.update_table(self.current_talkers)
            QMessageBox.information(self, "All IPs Unblocked", "All IP addresses have been unblocked.")

    def update_blocked_info(self):
        """تحديث معلومات الحظر"""
        if self.blocked_ips:
            self.blocked_info.setText(f"⚠ {len(self.blocked_ips)} IPs blocked")
            self.blocked_info.show()
        else:
            self.blocked_info.hide()

    def export_to_csv(self):
        """تصدير البيانات إلى ملف CSV"""
        if not self.current_talkers:
            QMessageBox.warning(self, "No Data", "There is no data to export.")
            return

        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save CSV",
            "top_talkers.csv",
            "CSV Files (*.csv)"
        )

        if not file_path:
            return

        try:
            with open(file_path, 'w') as f:
                f.write("IP Address,Traffic Volume,Rank,Status\n")
                for t in self.current_talkers:
                    ip = t.get("ip", "-")
                    status = "Blocked" if ip in self.blocked_ips else "Active"
                    f.write(f"{ip},{t.get('bytes', 0)},{t.get('rank', '-')},{status}\n")

            QMessageBox.information(self, "Export Successful", f"Data exported to {file_path}")
        except Exception as e:
            QMessageBox.critical(self, "Export Failed", f"Failed to export data:\n{str(e)}")

    def show_ip_details(self, ip):
        """عرض تفاصيل IP (يمكن تطويرها لاحقًا)"""
        # هذه الدالة يمكن تطويرها لاحقًا لعرض تفاصيل أكثر عن IP
        details = [
            f"<b>IP Address:</b> {ip}",
            f"<b>Status:</b> {'Blocked' if ip in self.blocked_ips else 'Active'}",
            "<b>Additional details:</b> Click 'Details' button for more information"
        ]

        QMessageBox.information(
            self,
            f"IP Details - {ip}",
            "\n".join(details),
            QMessageBox.Ok
        )

    def show_filter_dialog(self):
        """عرض نافذة التصفية (يمكن تطويرها لاحقًا)"""
        # هذه الدالة يمكن تطويرها لاحقًا لعرض نافذة تصفية
        QMessageBox.information(
            self,
            "Filter by Protocol",
            "This feature is not implemented yet.\n"
            "In future versions, you will be able to filter top talkers by protocol.",
            QMessageBox.Ok
        )

    def handle_error(self, error_type, message):
        """التعامل مع الأخطاء"""
        self.error_label.setText(f"Error: {message}")
        self.error_label.show()
        self.hide_loading("top_talkers")

    def show_loading(self, tag):
        """عرض مؤشر التحميل"""
        if tag == "top_talkers":
            self.loading_label.show()
            self.table.hide()
            self.error_label.hide()

    def hide_loading(self, tag):
        """إخفاء مؤشر التحميل"""
        if tag == "top_talkers":
            self.loading_label.hide()
            self.table.show()



class PacketInspectorTab(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._setup_ui()

    def _setup_ui(self):
        """🎨 إعداد واجهة عرض الحزم بشكل احترافي ومحسّن"""
        # 🧭 التخطيط الرئيسي
        main_layout = QtWidgets.QVBoxLayout(self)
        main_layout.setContentsMargins(6, 6, 6, 6)
        main_layout.setSpacing(6)

        # 🟦 رأس بسيط مع العنوان وخط فاصل
        header_layout = QtWidgets.QVBoxLayout()
        header_layout.setSpacing(2)

        title_label = QtWidgets.QLabel("🧩 Packet Inspector")
        title_label.setAlignment(QtCore.Qt.AlignCenter)
        title_label.setStyleSheet("""
            QLabel {
                font-size: 16px;
                font-weight: bold;
                color: #00c3ff;
                padding: 4px 0;
            }
        """)

        line = QtWidgets.QFrame()
        line.setFrameShape(QtWidgets.QFrame.HLine)
        line.setFrameShadow(QtWidgets.QFrame.Sunken)
        line.setStyleSheet("color: #333;")

        header_layout.addWidget(title_label)
        header_layout.addWidget(line)
        main_layout.addLayout(header_layout)

        # 🌿 TreeWidget - لعرض تفاصيل البروتوكولات
        self.tree = QtWidgets.QTreeWidget()
        self.tree.setHeaderLabels(["Field", "Value"])
        self.tree.header().setVisible(False)
        self.tree.setColumnWidth(0, 280)
        self.tree.header().setStretchLastSection(True)
        self.tree.setAlternatingRowColors(True)
        self.tree.setIndentation(18)
        self.tree.setFocusPolicy(QtCore.Qt.NoFocus)
        self.tree.setVerticalScrollMode(QtWidgets.QAbstractItemView.ScrollPerPixel)

        # ✨ تنسيق احترافي مع أسهم SVG مضمّنة
        self.tree.setStyleSheet("""
            QTreeWidget {
                background-color: #141414;
                color: #e0e0e0;
                border: 1px solid #222;
                font-family: 'Segoe UI', sans-serif;
                font-size: 11px;
            }
            QTreeWidget::item {
                padding: 4px 6px;
            }
            QTreeWidget::item:selected {
                background-color: #005f73;
                color: #ffffff;
            }
            QTreeWidget::branch {
                background: transparent;
            }
            QTreeWidget::branch:has-children:!has-siblings:closed,
            QTreeWidget::branch:closed:has-children:has-siblings {
                border-image: none;
                image: url(":/icons/chevron-right.svg");
            }
            QTreeWidget::branch:open:has-children:!has-siblings,
            QTreeWidget::branch:open:has-children:has-siblings  {
                border-image: none;
                image: url(":/icons/chevron-down.svg");
            }
        """)
        main_layout.addWidget(self.tree, 3)

        # 🧾 عرض البيانات الخام (Hex + ASCII)
        self.raw_view = QtWidgets.QTextEdit()
        self.raw_view.setReadOnly(True)
        self.raw_view.setFont(QtGui.QFont("Consolas", 10))
        self.raw_view.setVerticalScrollBarPolicy(QtCore.Qt.ScrollBarAsNeeded)
        self.raw_view.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAsNeeded)
        self.raw_view.setLineWrapMode(QtWidgets.QTextEdit.NoWrap)  # 👌 مهم لتوزيع مرتب

        self.raw_view.setStyleSheet("""
            QTextEdit {
                background-color: #0d0d0d;
                color: #00ff66;
                border: 1px solid #222;
                padding: 6px;
                font-family: 'Consolas';
            }
        """)
        main_layout.addWidget(self.raw_view, 2)

        self.setLayout(main_layout)

    def display_packet(self, packet: dict):
        self.tree.clear()
        self.raw_view.clear()

        if not packet:
            return

        general_layer = QtWidgets.QTreeWidgetItem(self.tree, ["General Information", ""])
        self._add_tree_item(general_layer, "Timestamp", packet.get("time") or packet.get("timestamp", "-"))
        self._add_tree_item(general_layer, "Interface", packet.get("interface", "-"))
        self._add_tree_item(general_layer, "Packet Type", packet.get("type", "-"))
        self._add_tree_item(general_layer, "Length", str(packet.get("len") or packet.get("byte_count", 0)) + " bytes")

        if packet.get("eth_src") or packet.get("eth_dst") or packet.get("src_mac") or packet.get("dst_mac"):
            eth_layer = QtWidgets.QTreeWidgetItem(self.tree, ["Ethernet II", ""])
            self._add_tree_item(eth_layer, "Source MAC", packet.get("eth_src") or packet.get("src_mac", "-"))
            self._add_tree_item(eth_layer, "Destination MAC", packet.get("eth_dst") or packet.get("dst_mac", "-"))
            if packet.get("eth_type"):
                self._add_tree_item(eth_layer, "Type", packet.get("eth_type"))

        if packet.get("src") or packet.get("dst") or packet.get("src_ip"):
            ip_layer = QtWidgets.QTreeWidgetItem(self.tree, ["Internet Protocol", ""])
            self._add_tree_item(ip_layer, "Source IP", packet.get("src") or packet.get("src_ip", "-"))
            self._add_tree_item(ip_layer, "Destination IP", packet.get("dst") or packet.get("dst_ip", "-"))

            if packet.get("ttl") and packet.get("ttl") != "N/A":
                self._add_tree_item(ip_layer, "TTL", packet.get("ttl"))

            proto_val = packet.get("proto") or packet.get("protocol", "-")
            self._add_tree_item(ip_layer, "Protocol", proto_val)

            for key in ["ip_version", "ihl", "ip_len", "ip_checksum"]:
                if packet.get(key):
                    self._add_tree_item(ip_layer, key.replace("_", " ").title(), packet.get(key))

        proto = str(packet.get("proto") or packet.get("protocol", "")).upper()

        if proto == "TCP":
            tcp_layer = QtWidgets.QTreeWidgetItem(self.tree, ["Transmission Control Protocol (TCP)", ""])
            self._add_tree_item(tcp_layer, "Source Port", packet.get("sport") or packet.get("src_port", "-"))
            self._add_tree_item(tcp_layer, "Destination Port", packet.get("dport") or packet.get("dst_port", "-"))

            if packet.get("flags") and packet.get("flags") != "-":
                self._add_tree_item(tcp_layer, "Flags", packet.get("flags"))

            if packet.get("window") and packet.get("window") != "N/A":
                self._add_tree_item(tcp_layer, "Window Size", packet.get("window"))

            for key in ["seq", "ack", "tcp_hlen", "tcp_checksum", "tcp_len"]:
                if packet.get(key):
                    self._add_tree_item(tcp_layer, key.replace("_", " ").title(), packet.get(key))

        elif proto == "UDP":
            udp_layer = QtWidgets.QTreeWidgetItem(self.tree, ["User Datagram Protocol (UDP)", ""])
            self._add_tree_item(udp_layer, "Source Port", packet.get("sport") or packet.get("src_port", "-"))
            self._add_tree_item(udp_layer, "Destination Port", packet.get("dport") or packet.get("dst_port", "-"))

            for key in ["udp_len", "udp_checksum"]:
                if packet.get(key):
                    self._add_tree_item(udp_layer, key.replace("_", " ").title(), packet.get(key))

        elif proto not in ["", "-"]:
            other_layer = QtWidgets.QTreeWidgetItem(self.tree, [f"{proto} Protocol", ""])
            s_port = packet.get("sport") or packet.get("src_port")
            d_port = packet.get("dport") or packet.get("dst_port")
            if s_port and s_port != "-":
                self._add_tree_item(other_layer, "Source Port", s_port)
            if d_port and d_port != "-":
                self._add_tree_item(other_layer, "Destination Port", d_port)

        raw_data = packet.get("raw", b"")
        if isinstance(raw_data, str):
            if not raw_data:
                self.raw_view.setPlainText("Payload omitted (Remote capture or no data)")
                self.tree.expandAll()
                return
            import base64
            try:
                raw_data = base64.b64decode(raw_data.encode('utf-8'))
            except Exception:
                raw_data = b""
        elif not isinstance(raw_data, bytes):
            raw_data = b""

        if not raw_data:
            self.raw_view.setPlainText("No raw payload available for this packet.")
        else:
            hex_lines = []
            for i in range(0, len(raw_data), 16):
                chunk = raw_data[i:i + 16]
                hex_part = " ".join(f"{b:02X}" for b in chunk)
                ascii_part = "".join(chr(b) if 32 <= b <= 126 else "." for b in chunk)
                hex_lines.append(f"{i:04X}  {hex_part:<48}  {ascii_part}")

            formatted_hex = "\n".join(hex_lines)
            total_len = len(raw_data)
            self.raw_view.setPlainText(f"Length: {total_len} bytes\n\n{formatted_hex}")

        self.tree.expandAll()
    def _add_tree_item(self, parent: QtWidgets.QTreeWidgetItem, field: str, value: str):
        return QtWidgets.QTreeWidgetItem(parent, [field, str(value)])

class StatusIndicator(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.status = "disconnected"
        self.setMinimumSize(12, 12)
        self.setMaximumSize(12, 12)

    def set_status(self, status):
        self.status = status
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        if self.status == "connected":
            color = QColor("#10b981")
        elif self.status == "processing":
            color = QColor("#3b82f6")
        elif self.status == "warning":
            color = QColor("#f59f00")
        else:
            color = QColor("#ef4444")

        painter.setBrush(QBrush(color))
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(1, 1, 10, 10)

class OverviewSubTab(QWidget):
    def __init__(self):
        super().__init__()
        self.data_connected = False
        self.last_update_time = 0
        self.metric_labels = {}
        self._setup_ui()

    def _setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(25, 25, 25, 25)
        main_layout.setSpacing(25)

        header_frame = QFrame()
        header_frame.setStyleSheet("background-color: #111d30; border-radius: 14px; border: none;")
        header_frame.setFixedHeight(65)
        header_layout = QHBoxLayout(header_frame)
        header_layout.setContentsMargins(20, 0, 20, 0)

        status_container = QWidget()
        status_layout = QHBoxLayout(status_container)
        status_layout.setSpacing(12)

        self.connection_indicator = StatusIndicator()
        self.connection_label = QLabel("SYSTEM IDLE")
        self.connection_label.setStyleSheet("color: #64748b; font-weight: 700; font-size: 12px; letter-spacing: 1.5px;")

        status_layout.addWidget(self.connection_indicator)
        status_layout.addWidget(self.connection_label)
        header_layout.addWidget(status_container)
        header_layout.addStretch()

        refresh_btn = QPushButton("🔄 Refresh Engine")
        refresh_btn.setCursor(Qt.PointingHandCursor)
        refresh_btn.setFixedSize(150, 36)
        refresh_btn.setStyleSheet("""
            QPushButton { 
                background-color: rgba(0, 188, 212, 0.08); color: #4dd0e1; border-radius: 10px; 
                font-weight: 600; border: none; font-size: 12px; letter-spacing: 0.5px;
            }
            QPushButton:hover { background-color: rgba(0, 188, 212, 0.15); color: #80deea; }
            QPushButton:pressed { background-color: rgba(0, 188, 212, 0.25); }
        """)
        header_layout.addWidget(refresh_btn)
        main_layout.addWidget(header_frame)

        metrics_container = QWidget()
        metrics_grid = QGridLayout(metrics_container)
        metrics_grid.setContentsMargins(0, 0, 0, 0)
        metrics_grid.setSpacing(20)

        configs = [
            ("total_attacks", "🚨 TOTAL ATTACKS", "0", "#ef4444", 0, 0),
            ("blocked_ips", "🛑 BLOCKED IPs", "0", "#dc2626", 0, 1),
            ("accuracy", "🎯 ACCURACY", "95.7%", "#10b981", 0, 2),
            ("unique_ips", "🌐 UNIQUE SOURCES", "0", "#3b82f6", 1, 0),
            ("total_flows", "📈 TOTAL FLOWS", "0", "#8b5cf6", 1, 1),
            ("analysis_rate", "⚡ ANALYSIS RATE", "0/s", "#f59f00", 1, 2)
        ]

        ai_cards = []
        for key, title, val, color, row, col in configs:
            card, val_lbl = self._create_modern_card(title, val, color)
            self.metric_labels[key] = {"value": val_lbl, "color": color}
            metrics_grid.addWidget(card, row, col)
            ai_cards.append(card)



        main_layout.addWidget(metrics_container)

        details_layout = QHBoxLayout()
        details_layout.setSpacing(20)

        self.status_details = QLabel("System is ready. Awaiting network traffic...")
        self.status_details.setWordWrap(True)
        self.status_details.setStyleSheet("color: #cbd5e1; font-size: 14px; line-height: 150%;")

        info_panel = self._create_content_panel("📊 OPERATIONAL METRICS", self.status_details)

        self.model_info = QTextEdit()
        self.model_info.setReadOnly(True)
        self.model_info.setFrameStyle(QFrame.NoFrame)
        self.model_info.setStyleSheet(
            "background: transparent; color: #94a3b8; font-size: 13px; font-family: 'Consolas';")
        self.model_info.setPlainText("> Engine: Neural_Defender_v2.1\n> Status: Standby")

        engine_panel = self._create_content_panel("🧠 AI DETECTION ENGINE", self.model_info)

        details_layout.addWidget(info_panel, 4)
        details_layout.addWidget(engine_panel, 6)
        main_layout.addLayout(details_layout)
        main_layout.setStretch(2, 1)

    def _create_modern_card(self, title, value, color):
        card = QFrame()
        card.setMinimumHeight(110)
        card.setStyleSheet(f"""
            QFrame {{ 
                background-color: #111d30; border-radius: 14px; 
                border: none; 
            }}
            QFrame:hover {{ background-color: #152238; }}
        """)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(22, 18, 22, 18)
        layout.setSpacing(8)

        t_lbl = QLabel(title)
        t_lbl.setStyleSheet(f"color: {color}; font-weight: 700; font-size: 11px; letter-spacing: 1.2px; border: none;")

        v_lbl = QLabel(value)
        v_lbl.setStyleSheet("color: #f0f4f8; font-size: 34px; font-weight: 800; border: none;")

        layout.addWidget(t_lbl)
        layout.addWidget(v_lbl)
        layout.addStretch()
        return card, v_lbl

    def _create_content_panel(self, title, widget):
        panel = QFrame()
        panel.setStyleSheet("background-color: #0d1525; border-radius: 14px; border: none;")
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(22, 18, 22, 18)
        layout.setSpacing(12)

        t_lbl = QLabel(title)
        t_lbl.setStyleSheet("color: #00bcd4; font-weight: 700; font-size: 12px; letter-spacing: 1.2px; border: none; border-bottom: 1px solid rgba(0, 188, 212, 0.12); padding-bottom: 10px;")

        layout.addWidget(t_lbl)
        layout.addWidget(widget)
        return panel

    @pyqtSlot(dict)
    def update_analysis_progress(self, progress_data):
        total = progress_data.get("total_analyzed", 0)
        avg_rate = progress_data.get("avg_rate", 0)
        active_flows = progress_data.get("active_flows", 0)
        status = progress_data.get("status", "Idle")
        ts = progress_data.get("timestamp", time.time())

        if total > 0 and not self.data_connected:
            self.data_connected = True
            self.connection_indicator.set_status("connected")
            self.connection_label.setText("🟢 ANALYSIS ACTIVE")
            self.connection_label.setStyleSheet("color: #10b981; font-weight: 700; font-size: 12px; letter-spacing: 1px;")

        self.metric_labels["total_flows"]["value"].setText(f"{total:,}")
        self.metric_labels["analysis_rate"]["value"].setText(f"{avg_rate:,.1f}/s")

        self.status_details.setText(
            f"Traffic Load: {active_flows} active sessions\n"
            f"Throughput: {avg_rate:,.1f} flows per second\n"
            f"Last Update: {datetime.fromtimestamp(ts).strftime('%H:%M:%S')}"
        )

        self.model_info.setPlainText(
            f"> Engine: Neural_Defender_v2.1\n"
            f"> Status: {status.upper()}\n"
            f"> Threads: {active_flows // 10 + 1} Active\n"
            f"> Health: Nominal"
        )

    @pyqtSlot(dict)
    def update_attack_stats(self, stats_data):
        total = stats_data.get("total_attacks", 0)
        unique = stats_data.get("unique_ips", 0)
        acc = stats_data.get("accuracy", 95.7)
        blocked = stats_data.get("blocked_ips", 0)

        self.metric_labels["total_attacks"]["value"].setText(f"{total:,}")
        self.metric_labels["unique_ips"]["value"].setText(f"{unique:,}")
        self.metric_labels["accuracy"]["value"].setText(f"{acc:.1f}%")
        self.metric_labels["blocked_ips"]["value"].setText(f"{blocked:,}")

        if total > 20:
            self.metric_labels["total_attacks"]["value"].setStyleSheet(
                "color: #ff4d4d; font-size: 32px; font-weight: bold;")


class AlertsSubTab(QWidget):
    def __init__(self, detector):
        super().__init__()
        self.detector = detector
        self.pending_alerts = deque()
        self._last_ui_update = 0
        self._setup_ui()

        self.batch_timer = QTimer(self)
        self.batch_timer.timeout.connect(self._process_pending_alerts)
        self.batch_timer.start(500)

    def _setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(15, 15, 15, 15)
        main_layout.setSpacing(12)

        controls_layout = QHBoxLayout()
        controls_layout.setSpacing(10)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("🔍 Search by type or source...")
        self.search_input.setFixedHeight(35)
        self.search_input.setStyleSheet("""
            QLineEdit {
                background-color: #1e293b;
                color: #f8fafc;
                border: 1px solid #334155;
                border-radius: 6px;
                padding: 5px 12px;
            }
            QLineEdit:focus { border: 1px solid #3b82f6; }
        """)
        self.search_input.textChanged.connect(self.filter_alerts)

        self.severity_filter = QComboBox()
        self.severity_filter.setFixedHeight(35)
        self.severity_filter.addItems(["All Severities", "Critical (5)", "High (4)", "Medium (3)", "Low (2)"])
        self.severity_filter.setStyleSheet("""
            QComboBox {
                background-color: #1e293b;
                color: #f8fafc;
                border: 1px solid #334155;
                border-radius: 6px;
                padding: 5px;
            }
        """)
        self.severity_filter.currentIndexChanged.connect(self.filter_alerts)

        export_btn = QPushButton("📤 Export CSV")
        export_btn.setFixedSize(120, 35)
        export_btn.setCursor(Qt.PointingHandCursor)
        export_btn.setStyleSheet("""
            QPushButton {
                background-color: #3f51b5;
                color: white;
                font-weight: bold;
                border-radius: 6px;
            }
            QPushButton:hover { background-color: #4c51bf; }
        """)
        export_btn.clicked.connect(self.export_alerts)

        controls_layout.addWidget(self.search_input, 1)
        controls_layout.addWidget(self.severity_filter)
        controls_layout.addWidget(export_btn)
        main_layout.addLayout(controls_layout)

        self.alert_table = QTableWidget()
        self.alert_table.setColumnCount(6)
        self.alert_table.setHorizontalHeaderLabels([
            "TIME", "TYPE", "SEVERITY", "SOURCE IP", "TARGET", "ACTIONS"
        ])

        self.alert_table.setAlternatingRowColors(True)
        self.alert_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.alert_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.alert_table.setShowGrid(False)
        self.alert_table.setFocusPolicy(Qt.NoFocus)

        self.alert_table.verticalHeader().setVisible(False)
        self.alert_table.verticalHeader().setSectionResizeMode(QHeaderView.Fixed)
        self.alert_table.verticalHeader().setDefaultSectionSize(80)
        self.alert_table.verticalHeader().setMinimumSectionSize(80)

        self.alert_table.setStyleSheet("""
        QTableWidget {
            background-color: #0f172a;
            color: #e2e8f0;
            border: 1px solid #1e293b;
            selection-background-color: #1e293b;
            alternate-background-color: #161e2e;
            font-size: 13px;
        }
        QTableWidget::item {
            padding: 10px 14px;
        }
        QHeaderView::section {
            background-color: #1e293b;
            color: #00c3ff;
            padding: 10px;
            font-weight: 800;
            font-size: 11px;
            border: none;
            border-bottom: 2px solid #334155;
        }
        """)

        header = self.alert_table.horizontalHeader()
        header.setStretchLastSection(False)
        header.setSectionResizeMode(QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.Stretch)
        header.setSectionResizeMode(3, QHeaderView.Stretch)
        header.setSectionResizeMode(4, QHeaderView.Stretch)
        header.setSectionResizeMode(5, QHeaderView.Fixed)

        self.alert_table.setColumnWidth(5, 180)

        main_layout.addWidget(self.alert_table)

        self.summary_bar = QLabel("System monitoring active. No alerts recorded.")
        self.summary_bar.setStyleSheet("""
        background-color: #1e293b;
        color: #94a3b8;
        padding: 10px 15px;
        border-bottom-left-radius: 8px;
        border-bottom-right-radius: 8px;
        font-size: 12px;
        font-weight: 600;
        """)

        main_layout.addWidget(self.summary_bar)

    @pyqtSlot(dict)
    def update_alerts_list(self, alert_data):
        self.pending_alerts.append(alert_data)

    def _process_pending_alerts(self):
        if not self.pending_alerts or not self.isVisible():
            return

        self.alert_table.setSortingEnabled(False)

        BATCH_LIMIT = 50
        processed_count = 0

        while self.pending_alerts and processed_count < BATCH_LIMIT:
            alert = self.pending_alerts.popleft()
            self._add_single_alert_to_table(alert)
            processed_count += 1

        while self.alert_table.rowCount() > 200:
            self.alert_table.removeRow(self.alert_table.rowCount() - 1)

        self._update_summary()
        self.alert_table.setSortingEnabled(True)

    def _add_single_alert_to_table(self, alert_data):
        row = 0
        self.alert_table.insertRow(row)

        ts = time.strftime('%H:%M:%S', time.localtime(alert_data.get('timestamp', time.time())))
        sev = alert_data.get("severity", 1)

        severity_colors = {
            5: "#ef4444",
            4: "#f97316",
            3: "#f59e0b",
            2: "#eab308"
        }
        color = severity_colors.get(sev, "#94a3b8")

        items = [
            QTableWidgetItem(ts),
            QTableWidgetItem(str(alert_data.get("type", "UNKNOWN"))),
            QTableWidgetItem("⭐" * sev),
            QTableWidgetItem(str(alert_data.get("src", "N/A"))),
            QTableWidgetItem(str(alert_data.get("dst", "N/A")))
        ]

        for i, item in enumerate(items):
            item.setForeground(QColor(color if i == 2 else "#e2e8f0"))
            if i == 0: item.setFont(QFont("Consolas", 9))
            self.alert_table.setItem(row, i, item)

        self.alert_table.setCellWidget(row, 5, self._create_action_buttons(alert_data))

    def _create_action_buttons(self, alert_data):
        widget = QWidget()
        widget.setStyleSheet("background: transparent;")

        layout = QHBoxLayout(widget)
        layout.setContentsMargins(4, 0, 4, 0)
        layout.setSpacing(6)
        layout.setAlignment(Qt.AlignCenter)

        btn_style = """
            QPushButton {
                color: #f8fafc;
                border-radius: 4px;
                font-size: 9px;
                font-weight: 700;
                padding: 3px 6px;
                border: none;
            }
            QPushButton[type="block"] {
                background-color: #b91c1c;
            }
            QPushButton[type="block"]:hover {
                background-color: #dc2626;
            }
            QPushButton[type="details"] {
                background-color: #334155;
            }
            QPushButton[type="details"]:hover {
                background-color: #475569;
            }
        """

        block_btn = QPushButton("BLOCK")
        block_btn.setProperty("type", "block")
        block_btn.setFixedSize(56, 22)
        block_btn.setCursor(Qt.PointingHandCursor)
        block_btn.setStyleSheet(btn_style)
        block_btn.clicked.connect(
            lambda checked=False, d=alert_data: self.detector.block_ip_from_ui(d.get("src"))
        )

        details_btn = QPushButton("DETAILS")
        details_btn.setProperty("type", "details")
        details_btn.setFixedSize(56, 22)
        details_btn.setCursor(Qt.PointingHandCursor)
        details_btn.setStyleSheet(btn_style)
        details_btn.clicked.connect(
            lambda checked=False, d=alert_data: self.show_alert_details(d)
        )

        layout.addWidget(block_btn)
        layout.addWidget(details_btn)

        return widget
    def filter_alerts(self):
        txt = self.search_input.text().lower()
        idx = self.severity_filter.currentIndex()

        for r in range(self.alert_table.rowCount()):
            type_text = self.alert_table.item(r, 1).text().lower()
            src_text = self.alert_table.item(r, 3).text().lower()
            severity_stars = self.alert_table.item(r, 2).text().count("⭐")

            matches_text = txt in type_text or txt in src_text
            matches_severity = (idx == 0 or severity_stars == (6 - idx if idx != 0 else 0))

            if idx > 0:
                target_sev = [0, 5, 4, 3, 2][idx]
                matches_severity = (severity_stars == target_sev)

            self.alert_table.setRowHidden(r, not (matches_text and matches_severity))

    def _update_summary(self):
        total = self.alert_table.rowCount()
        critical = 0
        for r in range(total):
            if self.alert_table.item(r, 2).text().count("⭐") >= 4:
                critical += 1

        self.summary_bar.setText(f"TOTAL LOGS: {total} | CRITICAL THREATS: {critical}")
        if critical > 0:
            self.summary_bar.setStyleSheet(self.summary_bar.styleSheet() + "color: #f87171;")

    def show_alert_details(self, data):
        dialog = QDialog(self)
        dialog.setWindowTitle(f"Security Event Details - ID: {int(data.get('timestamp', 0))}")
        dialog.setMinimumSize(700, 600)
        dialog.setStyleSheet("""
            QDialog { background-color: #0f172a; color: #e2e8f0; }
            QLabel { font-size: 13px; }
            QGroupBox { 
                border: 1px solid #334155; 
                border-radius: 6px; 
                margin-top: 12px; 
                font-weight: bold; 
                color: #00c3ff; 
            }
            QGroupBox::title { subcontrol-origin: margin; left: 10px; padding: 0 5px; }
        """)

        layout = QVBoxLayout(dialog)
        layout.setSpacing(15)

        header_frame = QFrame()
        sev = data.get("severity", 1)
        sev_colors = {5: "#7f1d1d", 4: "#c2410c", 3: "#b45309", 2: "#1e3a8a"}
        bg_color = sev_colors.get(sev, "#334155")

        header_frame.setStyleSheet(f"""
            QFrame {{ 
                background-color: {bg_color}; 
                border-radius: 6px; 
                border: 1px solid #ffffff22;
            }}
        """)
        header_layout = QHBoxLayout(header_frame)

        icon_lbl = QLabel("🛡️")
        icon_lbl.setStyleSheet("font-size: 32px; background: transparent;")

        title_layout = QVBoxLayout()
        type_lbl = QLabel(f"{data.get('type', 'UNKNOWN_EVENT').upper()}")
        type_lbl.setStyleSheet("font-size: 18px; font-weight: 900; color: white; background: transparent;")

        sev_map = {5: "CRITICAL", 4: "HIGH", 3: "MEDIUM", 2: "LOW", 1: "INFO"}
        sev_lbl = QLabel(f"SEVERITY: {sev_map.get(sev, 'INFO')} ({sev}/5)")
        sev_lbl.setStyleSheet("font-size: 12px; font-weight: bold; color: #cbd5e1; background: transparent;")

        title_layout.addWidget(type_lbl)
        title_layout.addWidget(sev_lbl)

        header_layout.addWidget(icon_lbl)
        header_layout.addLayout(title_layout)
        header_layout.addStretch()

        event_time = data.get('timestamp', time.time())
        ts_lbl = QLabel(time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(event_time)))
        ts_lbl.setStyleSheet("font-family: 'Consolas'; font-size: 14px; color: #e2e8f0; background: transparent;")
        header_layout.addWidget(ts_lbl)

        layout.addWidget(header_frame)

        details_group = QGroupBox("🔍 Forensic Data Attributes")
        details_layout = QVBoxLayout(details_group)

        table = QTableWidget()
        table.setColumnCount(2)
        table.setHorizontalHeaderLabels(["Attribute", "Value"])
        table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        table.verticalHeader().setVisible(False)
        table.setShowGrid(True)
        table.setAlternatingRowColors(True)
        table.setStyleSheet("""
            QTableWidget { 
                background-color: #1e293b; 
                border: none; 
                font-family: 'Consolas';
                gridline-color: #334155;
            }
            QTableWidget::item { padding: 5px; }
            QHeaderView::section { background-color: #0f172a; color: #94a3b8; border: none; padding: 4px; }
        """)

        attributes = [
            ("Event Type", str(data.get("type", "N/A"))),
            ("Source IP", str(data.get("src", "N/A"))),
            ("Destination IP", str(data.get("dst", "N/A"))),
            ("Threat Score", f"{data.get('threat_score', 0.0)} / 100"),
            ("Detection Engine", "AI-Hybrid (Heuristic + Statistical)"),
        ]

        metrics = data.get("metrics", {})
        if "syn_count" in metrics:
            attributes.extend([("Protocol", "TCP (SYN Flags)"), ("Attack Class", "DoS / Flooding")])
        elif "unique_ports" in metrics:
            attributes.extend([("Protocol", "TCP/UDP"), ("Attack Class", "Reconnaissance (Scanning)")])
        elif "fake_gateway_mac" in metrics or "reason" in metrics:
            attributes.extend([("Protocol", "ARP (Layer 2)"), ("Attack Class", "Spoofing / MitM")])
        elif "snippet" in metrics:
            attributes.extend([("Protocol", "Application Layer"), ("Attack Class", "Payload Injection")])

        table.setRowCount(len(attributes))
        for i, (key, val) in enumerate(attributes):
            k_item = QTableWidgetItem(str(key))
            k_item.setForeground(QColor("#94a3b8"))
            k_item.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable)

            v_item = QTableWidgetItem(str(val))
            v_item.setForeground(QColor("#f8fafc"))
            v_item.setFont(QFont("Consolas", 10, QFont.Bold))
            v_item.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable)

            table.setItem(i, 0, k_item)
            table.setItem(i, 1, v_item)

        details_layout.addWidget(table)
        layout.addWidget(details_group)

        metrics_group = QGroupBox("Detection Metrics & Payload Analysis")
        metrics_layout = QVBoxLayout(metrics_group)

        metrics_text = QTextEdit()
        metrics_text.setReadOnly(True)
        metrics_text.setFixedHeight(100)
        metrics_text.setStyleSheet("""
            QTextEdit { 
                background-color: #0f172a; 
                color: #10b981; 
                font-family: 'Consolas'; 
                border: 1px solid #334155;
            }
        """)

        report = ["--- DETECTED ANOMALIES ---"]

        if "pps" in metrics:
            report.append(f"• Packet Rate:      {metrics.get('pps')} packets/sec (Threshold Exceeded)")
            report.append(f"• Bandwidth Usage:  {metrics.get('mbps', 0)} Mbps")
            avg_pkt = metrics.get('avg_pkt', 0)
            if avg_pkt:
                report.append(f"• Avg Packet Size:  {avg_pkt} bytes")
                if avg_pkt < 60:
                    report.append("  -> Insight: Small packet size suggests control packet flooding (SYN/ACK).")
                elif avg_pkt > 1000:
                    report.append("  -> Insight: Large packet size suggests volumetric amplification.")

        if "syn_count" in metrics:
            report.append(f"• SYN Packets:      {metrics.get('syn_count')} (No ACK received)")
            report.append("  -> Insight: High rate of half-open connections.")

        if "unique_ports" in metrics:
            report.append(f"• Unique Ports:     {metrics.get('unique_ports')} ports targeted")
            report.append("  -> Insight: Vertical scan detected. Host enumeration attempt.")

        if "fake_gateway_mac" in metrics:
            report.append(f"• Fake MAC:         {metrics.get('fake_gateway_mac')}")
            report.append("  -> Insight: ARP Cache Poisoning attempt detected. Possible MitM.")

        if "snippet" in metrics:
            report.append(f"• Payload Snippet:  {metrics.get('snippet')}")
            report.append("  -> Insight: Suspicious payload signature matched.")

        if len(report) == 1:
            report.append("• No specific metrics available for this event.")

        metrics_text.setText("\n".join(report))
        metrics_layout.addWidget(metrics_text)
        layout.addWidget(metrics_group)

        btn_box = QDialogButtonBox(QDialogButtonBox.Close)
        btn_box.button(QDialogButtonBox.Close).setStyleSheet("""
            QPushButton { 
                background-color: #334155; color: white; border-radius: 4px; padding: 6px 15px; font-weight: bold; 
            }
            QPushButton:hover { background-color: #475569; }
        """)
        btn_box.rejected.connect(dialog.reject)

        btns_layout = QHBoxLayout()
        btns_layout.addStretch()
        btns_layout.addWidget(btn_box)
        layout.addLayout(btns_layout)

        dialog.exec_()
    def export_alerts(self):
        QMessageBox.information(self, "Data Export", "Commencing export of alert logs to CSV format...")
class DetectionRulesSubTab(QWidget):
    def __init__(self, thread_manager=None):
        super().__init__()
        self.thread_manager = thread_manager
        self.rules_data = {}
        self._setup_ui()

    def _setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(15, 15, 15, 15)
        main_layout.setSpacing(14)
        splitter = QSplitter(Qt.Horizontal)
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(12)
        controls_layout = QHBoxLayout()
        controls_layout.setSpacing(10)
        self.new_rule_btn = QPushButton("➕ New Rule")
        self.new_rule_btn.setStyleSheet("QPushButton { background-color: rgba(16, 185, 129, 0.12); color: #34d399; border-radius: 10px; padding: 7px 18px; font-weight: 700; border: none; font-size: 12px; } QPushButton:hover { background-color: rgba(16, 185, 129, 0.22); color: #6ee7b7; }")
        self.new_rule_btn.clicked.connect(self.new_rule)
        self.delete_rule_btn = QPushButton("🗑 Delete Selected")
        self.delete_rule_btn.setStyleSheet("QPushButton { background-color: rgba(239, 68, 68, 0.12); color: #f87171; border-radius: 10px; padding: 7px 18px; font-weight: 700; border: none; font-size: 12px; } QPushButton:hover { background-color: rgba(239, 68, 68, 0.22); color: #fca5a5; }")
        self.delete_rule_btn.clicked.connect(self.delete_selected_rule)
        controls_layout.addWidget(self.new_rule_btn)
        controls_layout.addWidget(self.delete_rule_btn)
        controls_layout.addStretch()
        left_layout.addLayout(controls_layout)
        rules_container = QGroupBox("️️ Active Detection Rules")
        rules_container.setStyleSheet("QGroupBox { font-weight: 700; color: #00bcd4; border: none; border-radius: 14px; background-color: #111d30; padding: 14px; margin-top: 10px; } QGroupBox::title { subcontrol-origin: margin; padding: 4px 14px; color: #4dd0e1; background-color: #0d1525; border: none; border-radius: 8px; }")
        rules_layout = QVBoxLayout(rules_container)
        self.rules_table = QTableWidget(0, 4)
        self.rules_table.setHorizontalHeaderLabels(["Enabled", "Name", "Type", "Last Modified"])
        self.rules_table.verticalHeader().setVisible(False)
        self.rules_table.setAlternatingRowColors(True)
        self.rules_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.rules_table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.rules_table.itemSelectionChanged.connect(self.load_selected_rule)
        self.rules_table.setStyleSheet("QTableWidget { background-color: #0d1525; color: #d0d8e8; border: none; border-radius: 10px; } QHeaderView::section { background-color: #0a1020; color: #4dd0e1; font-weight: 700; border: none; padding: 8px; font-size: 11px; }")
        header = self.rules_table.horizontalHeader()
        header.setSectionResizeMode(1, QHeaderView.Stretch)
        self.rules_table.setColumnWidth(0, 70)
        rules_layout.addWidget(self.rules_table)
        left_layout.addWidget(rules_container, 1)
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(0, 0, 0, 0)
        editor_container = QGroupBox("📝 Rule Editor")
        editor_container.setStyleSheet("QGroupBox { font-weight: 700; color: #00bcd4; border: none; border-radius: 14px; background-color: #111d30; padding: 14px; margin-top: 10px; } QGroupBox::title { subcontrol-origin: margin; padding: 4px 14px; color: #4dd0e1; background-color: #0d1525; border: none; border-radius: 8px; }")
        editor_layout = QVBoxLayout(editor_container)
        form_layout = QFormLayout()
        form_layout.setSpacing(12)
        self.rule_name = QLineEdit()
        self.rule_name.setStyleSheet("QLineEdit { background-color: #0d1525; border: none; border-radius: 8px; padding: 8px 12px; color: #d0d8e8; }")
        self.rule_type = QComboBox()
        self.rule_type.addItems(["Anomaly", "Signature", "Threshold", "Behavior"])
        self.rule_type.setStyleSheet("QComboBox { background-color: #0d1525; border: none; border-radius: 8px; padding: 8px 12px; color: #d0d8e8; } QComboBox::drop-down { border: none; }")
        self.rule_description = QTextEdit()
        self.rule_description.setFixedHeight(80)
        self.rule_description.setStyleSheet("QTextEdit { background-color: #0d1525; border: none; border-radius: 8px; padding: 8px; color: #d0d8e8; }")
        self.rule_condition = QTextEdit()
        self.rule_condition.setFont(QFont("Consolas", 10))
        self.rule_condition.setStyleSheet("QTextEdit { background-color: #0d1525; border: none; border-radius: 8px; padding: 8px; color: #d0d8e8; }")
        form_layout.addRow("Rule Name:", self.rule_name)
        form_layout.addRow("Rule Type:", self.rule_type)
        form_layout.addRow("Description:", self.rule_description)
        form_layout.addRow("Condition:", self.rule_condition)
        editor_layout.addLayout(form_layout)
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(12)
        self.save_btn = QPushButton("💾 Save Rule")
        self.test_btn = QPushButton("🧪 Test Rule")
        self.apply_btn = QPushButton("✅ Apply Changes")
        for btn in [self.save_btn, self.test_btn, self.apply_btn]:
            btn.setStyleSheet("QPushButton { background-color: rgba(0, 188, 212, 0.08); color: #4dd0e1; border-radius: 10px; padding: 10px; font-weight: 700; border: none; font-size: 12px; } QPushButton:hover { background-color: rgba(0, 188, 212, 0.18); color: #80deea; }")
        self.save_btn.clicked.connect(self.save_rule)
        self.test_btn.clicked.connect(self.test_rule)
        self.apply_btn.clicked.connect(self.apply_changes)
        btn_layout.addWidget(self.save_btn)
        btn_layout.addWidget(self.test_btn)
        btn_layout.addWidget(self.apply_btn)
        editor_layout.addLayout(btn_layout)
        right_layout.addWidget(editor_container, 1)
        splitter.addWidget(left_panel)
        splitter.addWidget(right_panel)
        splitter.setSizes([400, 600])
        main_layout.addWidget(splitter)

    def new_rule(self):
        self.rule_name.clear()
        self.rule_description.clear()
        self.rule_condition.clear()
        self.rule_name.setFocus()

    def delete_selected_rule(self):
        row = self.rules_table.currentRow()
        if row < 0: return
        if QMessageBox.question(self, "Delete", "Confirm deletion?") == QMessageBox.Yes:
            self.rules_table.removeRow(row)

    def load_selected_rule(self):
        row = self.rules_table.currentRow()
        if row < 0: return
        self.rule_name.setText(self.rules_table.item(row, 1).text())
        self.rule_type.setCurrentText(self.rules_table.item(row, 2).text())

    def save_rule(self):
        name = self.rule_name.text().strip()
        if not name: return
        row = self.rules_table.rowCount()
        self.rules_table.insertRow(row)
        self.rules_table.setItem(row, 1, QTableWidgetItem(name))
        self.rules_table.setItem(row, 2, QTableWidgetItem(self.rule_type.currentText()))

    def test_rule(self):
        if not self.rule_name.text(): return
        self.test_btn.setEnabled(False)
        self.test_btn.setText("⏳ Testing...")
        if self.thread_manager:
            self.thread_manager.run_task_once("test_rule", self._run_heavy_test)
        else:
            QTimer.singleShot(1500, self._on_test_finished)

    def _run_heavy_test(self):
        import time
        time.sleep(2)
        QMetaObject.invokeMethod(self, "_on_test_finished", Qt.QueuedConnection)

    @pyqtSlot()
    def _on_test_finished(self):
        self.test_btn.setEnabled(True)
        self.test_btn.setText("🧪 Test Rule")
        QMessageBox.information(self, "Results", "Rule syntax and logic: VALID ✅")

    def apply_changes(self):
        QMessageBox.information(self, "Applied", "Engine reloaded with new ruleset.")


class TrainingModelsSubTab(QWidget):
    def __init__(self, thread_manager=None):
        super().__init__()
        self.thread_manager = thread_manager
        self.metric_labels = {}
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)

        header = QLabel("📈 Machine Learning Model Training")
        header.setStyleSheet("font-size: 16px; font-weight: 700; color: #00bcd4; letter-spacing: 0.5px; border: none;")
        layout.addWidget(header)

        status_container = QGroupBox("📊 Training Status")
        status_container.setStyleSheet(
            "QGroupBox { font-weight: 700; color: #00bcd4; border: none; border-radius: 14px; background-color: #111d30; padding: 18px; margin-top: 14px; }"
            "QGroupBox::title { subcontrol-origin: margin; padding: 4px 14px; color: #4dd0e1; background-color: #0d1525; border: none; border-radius: 8px; }")
        status_layout = QVBoxLayout(status_container)
        self.status_label = QLabel("Ready to start training...")
        self.status_label.setStyleSheet("color: #94a3b8; padding: 10px; font-size: 13px; border: none;")
        status_layout.addWidget(self.status_label)
        layout.addWidget(status_container)

        ctrl_layout = QHBoxLayout()
        ctrl_layout.setSpacing(14)
        self.train_btn = QPushButton("🚀 Start Training")
        self.train_btn.setStyleSheet(
            "QPushButton { background-color: rgba(16, 185, 129, 0.12); color: #34d399; padding: 10px 24px; font-weight: 700; border-radius: 10px; border: none; font-size: 13px; }"
            "QPushButton:hover { background-color: rgba(16, 185, 129, 0.22); color: #6ee7b7; }")
        self.train_btn.clicked.connect(self.start_training)

        self.stop_btn = QPushButton("⏹ Stop Training")
        self.stop_btn.setStyleSheet(
            "QPushButton { background-color: rgba(239, 68, 68, 0.12); color: #f87171; padding: 10px 24px; font-weight: 700; border-radius: 10px; border: none; font-size: 13px; }"
            "QPushButton:hover { background-color: rgba(239, 68, 68, 0.22); color: #fca5a5; }")
        self.stop_btn.setEnabled(False)

        ctrl_layout.addWidget(self.train_btn)
        ctrl_layout.addWidget(self.stop_btn)
        ctrl_layout.addStretch()
        layout.addLayout(ctrl_layout)

        metrics_grid = QGridLayout()
        metrics_grid.setSpacing(18)
        metrics_grid.setContentsMargins(4, 4, 4, 4)
        metrics = [("Accuracy", "#10b981"), ("Precision", "#3b82f6"), ("Recall", "#f59f00"), ("F1-Score", "#8b5cf6")]

        for i, (name, color) in enumerate(metrics):
            card = QFrame()
            card.setStyleSheet(f"QFrame {{ background: #111d30; border-radius: 14px; border: none; }} QFrame:hover {{ background: #152238; }}")
            card.setMinimumHeight(80)
            vbox = QVBoxLayout(card)
            vbox.setContentsMargins(18, 14, 18, 14)
            vbox.setSpacing(6)

            name_lbl = QLabel(name)
            name_lbl.setStyleSheet(f"color: {color}; font-weight: 700; font-size: 12px; letter-spacing: 0.5px; border: none;")

            val_lbl = QLabel("0.0%")
            val_lbl.setStyleSheet(f"color: {color}; font-size: 20px; font-weight: 800; border: none;")

            vbox.addWidget(name_lbl)
            vbox.addWidget(val_lbl)
            self.metric_labels[name] = val_lbl
            metrics_grid.addWidget(card, i // 2, i % 2)

        layout.addLayout(metrics_grid)
        layout.addStretch()

    def start_training(self):
        self.train_btn.setEnabled(False)
        self.stop_btn.setEnabled(True)
        if self.thread_manager:
            self.thread_manager.run_task_once("model_training", self._execute_training)

    def _execute_training(self):
        import time
        time.sleep(2)
        QMetaObject.invokeMethod(self, "training_finished", Qt.QueuedConnection)

    @pyqtSlot()
    def training_finished(self):
        self.train_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)
        self.status_label.setText("Training completed successfully!")

class SandboxAnalysisSubTab(QWidget):
    def __init__(self, thread_manager=None):
        super().__init__()
        self.thread_manager = thread_manager
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)

        header = QLabel("🔍 Malware Sandbox Analysis")
        header.setStyleSheet("font-size: 16px; font-weight: 700; color: #00bcd4; letter-spacing: 0.5px; border: none;")
        layout.addWidget(header)

        upload_container = QGroupBox("📤 Submit for Analysis")
        upload_container.setStyleSheet(
            "QGroupBox { font-weight: 700; color: #00bcd4; border: none; border-radius: 14px; background-color: #111d30; padding: 18px; margin-top: 14px; }"
            "QGroupBox::title { subcontrol-origin: margin; padding: 4px 14px; color: #4dd0e1; background-color: #0d1525; border: none; border-radius: 8px; }")
        upload_layout = QVBoxLayout(upload_container)

        self.drop_area = QFrame()
        self.drop_area.setStyleSheet(
            "QFrame { border: 2px dashed rgba(100, 116, 139, 0.3); border-radius: 14px; background-color: #0d1525; min-height: 120px; }")

        drop_layout = QVBoxLayout(self.drop_area)
        drop_layout.setAlignment(Qt.AlignCenter)

        icon_lbl = QLabel("📁")
        icon_lbl.setStyleSheet("font-size: 36px; border: none;")

        self.status_msg = QLabel("Drag & drop suspicious files here or browse")
        self.status_msg.setStyleSheet("color: #64748b; border: none; font-size: 13px;")

        browse_btn = QPushButton("🔍 Browse Files")
        browse_btn.setStyleSheet(
            "QPushButton { background-color: rgba(63, 81, 181, 0.12); color: #7986cb; border-radius: 10px; padding: 10px 20px; font-weight: 700; border: none; font-size: 12px; }"
            "QPushButton:hover { background-color: rgba(63, 81, 181, 0.22); color: #9fa8da; }")
        browse_btn.clicked.connect(self.browse_files)

        drop_layout.addWidget(icon_lbl)
        drop_layout.addWidget(self.status_msg)
        drop_layout.addWidget(browse_btn, alignment=Qt.AlignCenter)
        upload_layout.addWidget(self.drop_area)

        opt_layout = QHBoxLayout()
        opt_layout.setSpacing(12)
        self.analysis_type = QComboBox()
        self.analysis_type.addItems(["Quick Scan", "Deep Analysis", "Forensic"])
        self.analysis_type.setStyleSheet("QComboBox { background: #0d1525; color: #d0d8e8; padding: 8px 12px; border: none; border-radius: 8px; } QComboBox::drop-down { border: none; }")

        self.net_check = QCheckBox("Network Analysis")
        self.file_check = QCheckBox("FS Analysis")
        self.net_check.setChecked(True)
        self.file_check.setChecked(True)

        mode_lbl = QtWidgets.QLabel("Mode:")
        mode_lbl.setStyleSheet("color: #7890a8; font-weight: 600; border: none;")
        opt_layout.addWidget(mode_lbl)
        opt_layout.addWidget(self.analysis_type, 1)
        opt_layout.addWidget(self.net_check)
        opt_layout.addWidget(self.file_check)
        upload_layout.addLayout(opt_layout)
        layout.addWidget(upload_container)

        results_container = QGroupBox("🧪 Analysis Results")
        results_container.setStyleSheet(
            "QGroupBox { font-weight: 700; color: #00bcd4; border: none; border-radius: 14px; background-color: #111d30; padding: 18px; margin-top: 14px; }"
            "QGroupBox::title { subcontrol-origin: margin; padding: 4px 14px; color: #4dd0e1; background-color: #0d1525; border: none; border-radius: 8px; }")
        results_layout = QVBoxLayout(results_container)

        self.results_text = QTextEdit()
        self.results_text.setReadOnly(True)
        self.results_text.setPlaceholderText("Results will appear here...")
        self.results_text.setStyleSheet(
            "QTextEdit { background-color: #0d1525; color: #94a3b8; border: none; border-radius: 10px; padding: 12px; font-family: 'Consolas'; font-size: 12px; }")
        results_layout.addWidget(self.results_text)

        ctrl_layout = QHBoxLayout()
        ctrl_layout.setSpacing(10)
        self.report_btn = QPushButton("📄 Report")
        self.export_btn = QPushButton("💾 Export")
        for b in [self.report_btn, self.export_btn]:
            b.setEnabled(False)
            b.setStyleSheet("QPushButton { background: rgba(0, 188, 212, 0.08); color: #4dd0e1; padding: 8px 16px; border-radius: 10px; border: none; font-weight: 700; font-size: 12px; } QPushButton:hover { background: rgba(0, 188, 212, 0.18); }")

        ctrl_layout.addWidget(self.report_btn)
        ctrl_layout.addWidget(self.export_btn)
        ctrl_layout.addStretch()
        results_layout.addLayout(ctrl_layout)
        layout.addWidget(results_container, 1)

    def browse_files(self):
        path, _ = QFileDialog.getOpenFileName(self, "Select File", "", "Executables (*.exe *.dll);;All Files (*)")
        if path:
            self.start_analysis(path)

    def start_analysis(self, file_path):
        self.results_text.clear()
        self.results_text.setPlainText(f"[*] Submitting {file_path.split('/')[-1]} to sandbox...")
        self.status_msg.setText("⏳ Analysis in progress...")

        if self.thread_manager:
            self.thread_manager.run_task_once("sandbox_task", lambda: self._heavy_analysis_logic(file_path))
        else:
            QTimer.singleShot(2000, lambda: self._on_analysis_complete(file_path))

    def _heavy_analysis_logic(self, path):
        import time
        time.sleep(3)
        QMetaObject.invokeMethod(self, "_on_analysis_complete", Qt.QueuedConnection, Q_ARG(str, path))

    @pyqtSlot(str)
    def _on_analysis_complete(self, path):
        self.status_msg.setText("✅ Analysis Finished")
        res = f"FILE: {path}\nRESULT: THREAT DETECTED\nLEVEL: CRITICAL\nBEHAVIOR: Registry injection, C2 communication."
        self.results_text.setPlainText(res)
        self.results_text.setStyleSheet("color: #ef4444; background: #0f172a;")
        self.report_btn.setEnabled(True)
        self.export_btn.setEnabled(True)


class AITab(QWidget):
    def __init__(self, detector, thread_manager=None):
        super().__init__()
        self.detector = detector
        self.thread_manager = thread_manager
        self._setup_ui()
        self._connect_signals()

    def _setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(10, 10, 10, 10)
        main_layout.setSpacing(10)

        header_layout = QHBoxLayout()

        self.ai_status_lbl = QLabel("AI Status: IDLE")
        self.ai_status_lbl.setStyleSheet("color: #94a3b8; font-weight: bold;")

        self.toggle_ai_btn = QPushButton("▶ Start AI Analysis")
        self.toggle_ai_btn.setFixedSize(160, 35)
        self.toggle_ai_btn.setCursor(Qt.PointingHandCursor)
        self.toggle_ai_btn.setStyleSheet("""
            QPushButton {
                background-color: #10b981; 
                color: white; 
                font-weight: bold; 
                border-radius: 6px;
                font-size: 13px;
            }
            QPushButton:hover { background-color: #059669; }
        """)
        self.toggle_ai_btn.clicked.connect(self.toggle_ai_analysis)

        header_layout.addWidget(self.ai_status_lbl)
        header_layout.addStretch()
        header_layout.addWidget(self.toggle_ai_btn)

        main_layout.addLayout(header_layout)

        self.sub_tabs = QTabWidget()
        self.sub_tabs.setStyleSheet("""
            QTabWidget::pane { border: 1px solid #333; background: #1e293b; border-radius: 4px; }
            QTabBar::tab { background: #2d3748; color: #e2e8f0; padding: 10px 20px; margin-right: 2px; }
            QTabBar::tab:selected { background: #1e293b; color: #00c3ff; border-bottom: 2px solid #00c3ff; }
        """)

        self.overview_tab = OverviewSubTab()
        self.alerts_tab = AlertsSubTab(self.detector)
        self.rules_tab = DetectionRulesSubTab(self.thread_manager)
        self.models_tab = TrainingModelsSubTab(self.thread_manager)
        self.sandbox_tab = SandboxAnalysisSubTab(self.thread_manager)

        self.sub_tabs.addTab(self.overview_tab, "Overview")
        self.sub_tabs.addTab(self.alerts_tab, "Live Alerts")
        self.sub_tabs.addTab(self.rules_tab, "Detection Rules")
        self.sub_tabs.addTab(self.models_tab, "ML Training")
        self.sub_tabs.addTab(self.sandbox_tab, "Sandbox")

        main_layout.addWidget(self.sub_tabs)

    def toggle_ai_analysis(self):
        if not self.detector: return

        if not self.detector.running:
            self.detector.start()
            self.toggle_ai_btn.setText("⏹ Stop Analysis")
            self.toggle_ai_btn.setStyleSheet("""
                QPushButton { background-color: #ef4444; color: white; font-weight: bold; border-radius: 6px; }
                QPushButton:hover { background-color: #dc2626; }
            """)
            self.ai_status_lbl.setText("AI Status: RUNNING 🟢")
            self.ai_status_lbl.setStyleSheet("color: #10b981; font-weight: bold;")
        else:
            self.detector.stop()
            self.toggle_ai_btn.setText("▶ Start AI Analysis")
            self.toggle_ai_btn.setStyleSheet("""
                QPushButton { background-color: #10b981; color: white; font-weight: bold; border-radius: 6px; }
                QPushButton:hover { background-color: #059669; }
            """)
            self.ai_status_lbl.setText("AI Status: STOPPED 🔴")
            self.ai_status_lbl.setStyleSheet("color: #ef4444; font-weight: bold;")

    def _connect_signals(self):
        if not self.detector: return

        self.detector.progress_updated.connect(self.overview_tab.update_analysis_progress, Qt.QueuedConnection)
        self.detector.stats_updated.connect(self.overview_tab.update_attack_stats, Qt.QueuedConnection)
        self.detector.alert_generated.connect(self.alerts_tab.update_alerts_list, Qt.QueuedConnection)


logger = logging.getLogger(__name__)
class ConnectionsTab(QWidget):
    def __init__(self, data_fetcher=None):
        super().__init__()
        self.data_fetcher = data_fetcher
        self.controller = ConnectionsTabController()
        self._setup_ui()
        self._setup_auto_refresh()

    def _setup_ui(self):
        # 🔹 إزالة الفراغات العلوية واستغلال كل البُعد الرأسي
        layout = QVBoxLayout(self)
        layout.setContentsMargins(6, 0, 6, 6)
        layout.setSpacing(4)

        # 🔹 التبويبات فقط بدون أي أزرار
        self.sub_tabs = QTabWidget()
        self.sub_tabs.setFont(QFont("Segoe UI", 10))
        self.sub_tabs.setDocumentMode(True)
        self.sub_tabs.setStyleSheet("""
            QTabWidget::pane {
                border: none;
                margin-top: -1px;
            }
            QTabBar::tab {
                background: #1e1e1e;
                color: #cccccc;
                padding: 7px 20px;
                border-radius: 6px;
            }
            QTabBar::tab:selected {
                background: #00bcd4;
                color: white;
            }
            QTabBar::tab:hover {
                background: #0097a7;
            }
        """)

        # 🔹 إنشاء التبويبات وربطهم ببعض
        self.active_tab = ActiveConnectionsSubTab(self.controller)
        self.suspicious_tab = SuspiciousSubTab(self.controller)
        self.active_tab.suspicious_tab = self.suspicious_tab

        self.sub_tabs.addTab(self.active_tab, "Active Connections")
        self.sub_tabs.addTab(self.suspicious_tab, "Suspicious")

        layout.addWidget(self.sub_tabs, stretch=1)

    def _setup_auto_refresh(self):
        """🔄 تفعيل التحديث التلقائي كل 10 ثوانٍ"""
        self.refresh_timer = QTimer(self)
        self.refresh_timer.timeout.connect(self.refresh_data)
        self.refresh_timer.start(10000)

    def refresh_data(self):
        """🔹 يحدث التبويب الحالي فقط"""

        if not self.isVisible():
            return

        current_tab = self.sub_tabs.currentWidget()
        if hasattr(current_tab, "refresh_data"):
            current_tab.refresh_data()



from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QGroupBox, QLabel,
    QTableWidget, QTableWidgetItem, QHeaderView, QAbstractItemView,
    QSplitter, QGridLayout, QMenu
)
from PyQt5.QtGui import QColor, QBrush
from PyQt5.QtCore import Qt, QTimer
import hashlib
import json
from datetime import datetime
import logging


class ActiveConnectionsSubTab(QWidget):
    REFRESH_INTERVAL_MS = 3000

    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self._last_data_hash = None
        self.current_data = []
        self._setup_ui()
        self._setup_timer()
        QTimer.singleShot(600, self.refresh_data)

    def _setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(12, 12, 12, 12)
        main_layout.setSpacing(12)

        # Main splitter with connections and summary sections
        splitter = QSplitter(Qt.Vertical)
        splitter.setHandleWidth(6)
        splitter.setStyleSheet("""
            QSplitter::handle {
                background: #1a1f2b;
                margin: 0 4px;
                border-radius: 3px;
            }
            QSplitter::handle:hover {
                background: #21262d;
            }
        """)

        # ======== Connections Section ========
        connections_group = QGroupBox()
        connections_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                color: #00e0ff;
                border: 1px solid #1f2a40;
                border-radius: 8px;
                margin-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
        """)
        connections_group.setTitle("Active Network Connections")

        connections_layout = QVBoxLayout(connections_group)
        connections_layout.setContentsMargins(8, 22, 8, 8)
        connections_layout.setSpacing(10)
        connections_layout.setStretch(0, 1)  # Ensure table takes all available space

        # Enhanced connection table with more detailed information
        self.table = QTableWidget()
        self.table.setColumnCount(11)  # Added a Risk column
        self.table.setHorizontalHeaderLabels([
            "Time", "Process", "PID", "Source", "Destination",
            "Protocol", "Status", "Scope", "Origin", "Path", "Risk"
        ])

        # Professional column sizing with responsive layout
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Interactive)
        header.setHighlightSections(False)
        header.setDefaultAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        header.setFont(QFont("Segoe UI", 9, QFont.Normal))

        # Set specific column widths for better data presentation
        # Time, Process, PID, Source, Destination, Protocol, Status, Scope, Origin, Risk
        fixed_columns = {
            0: 75,  # Time
            1: 130,  # Process
            2: 55,  # PID
            3: 140,  # Source
            4: 140,  # Destination
            5: 65,  # Protocol
            6: 75,  # Status
            7: 85,  # Scope
            8: 75,  # Origin
            10: 60  # Risk
        }

        # Set fixed widths for all but Path column
        for col, width in fixed_columns.items():
            header.resizeSection(col, width)

        # Make Path column stretch to fill remaining space
        header.setSectionResizeMode(9, QHeaderView.Stretch)

        # Configure table properties for maximum space utilization
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.verticalHeader().setVisible(False)
        self.table.setContextMenuPolicy(Qt.CustomContextMenu)
        self.table.customContextMenuRequested.connect(self._show_context_menu)
        self.table.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        # Professional table styling with subtle effects
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: #0d1117;
                color: #c9d1d9;
                alternate-background-color: #141a26;
                gridline-color: #1f2a40;
                border-radius: 6px;
                font-family: 'Segoe UI';
                font-size: 12px;
            }
            QHeaderView::section {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #1a1f2b, stop:1 #161b22);
                color: #00e0ff;
                font-weight: bold;
                padding: 5px 4px;
                border: none;
                border-radius: 3px;
            }
            QTableWidget::item {
                padding: 5px 6px;
                border: none;
            }
            QTableWidget::item:selected {
                background-color: rgba(0, 224, 255, 0.15);
                color: #00e0ff;
                border-left: 2px solid #00e0ff;
            }
            QTableWidget::item:hover {
                background-color: rgba(0, 224, 255, 0.08);
            }
            QTableWidget QToolTip {
                background-color: #1a1f2b;
                color: #00e0ff;
                border: 1px solid #00e0ff;
                padding: 5px;
                font-size: 12px;
            }
        """)

        # Add table to layout with stretch factor to fill vertical space
        connections_layout.addWidget(self.table, 1)


        # ======== Summary Section ========
        summary_group = QGroupBox()
        summary_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                color: #00e0ff;
                border: 1px solid #1f2a40;
                border-radius: 8px;
                margin-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
        """)
        summary_group.setTitle("Connection Analysis & Metrics")

        summary_layout = QGridLayout(summary_group)
        summary_layout.setContentsMargins(10, 22, 10, 10)
        summary_layout.setSpacing(10)

        # Compact metric display with colored indicators
        metrics = [
            ("Total", "total_conn_label", "#00e0ff"),
            ("External", "external_conn_label", "#ff4d4d"),
            ("TCP", "tcp_conn_label", "#00e0ff"),
            ("UDP", "udp_conn_label", "#00e0ff"),
            ("Agents", "agent_conn_label", "#00e0ff"),
            ("Local", "local_conn_label", "#00e0ff"),
            ("High Risk", "high_risk_label", "#ff4d4d"),
            ("Medium Risk", "medium_risk_label", "#9575cd"),
            ("Safe", "safe_connections_label", "#00e0ff")
        ]

        for i, (title, attr, color) in enumerate(metrics):
            # Create a compact metric display
            metric_container = QWidget()
            container_layout = QHBoxLayout(metric_container)
            container_layout.setContentsMargins(0, 0, 0, 0)
            container_layout.setSpacing(8)

            # Indicator dot
            indicator = QWidget()
            indicator.setFixedSize(10, 10)
            indicator.setStyleSheet(f"background-color: {color}; border-radius: 5px;")

            # Metric label
            label = QLabel(f"{title}:")
            label.setStyleSheet(f"color: {color}; font-weight: bold;")

            # Value label
            value = QLabel("0")
            value.setStyleSheet(f"color: #c9d1d9; font-weight: bold;")
            value.setAlignment(Qt.AlignRight)

            container_layout.addWidget(indicator)
            container_layout.addWidget(label)
            container_layout.addWidget(value)

            # Position in grid (3 columns)
            row = i // 3
            col = i % 3
            summary_layout.addWidget(metric_container, row, col)

            # Save reference to value label
            setattr(self, attr, value)

        # Risk distribution visualization
        risk_layout = QHBoxLayout()
        risk_layout.setContentsMargins(0, 8, 0, 0)

        risk_label = QLabel("Risk Distribution:")
        risk_label.setStyleSheet("color: #a5b0bc; font-size: 12px;")

        self.risk_bar = QWidget()
        self.risk_bar.setFixedHeight(16)
        self.risk_bar.setStyleSheet("""
            QWidget {
                background: #141a26;
                border-radius: 8px;
                border: 1px solid #1f2a40;
            }
        """)

        risk_layout.addWidget(risk_label)
        risk_layout.addWidget(self.risk_bar, 1)

        summary_layout.addLayout(risk_layout, 3, 0, 1, 3)

        # Connection type breakdown
        type_layout = QHBoxLayout()
        type_layout.setContentsMargins(0, 5, 0, 0)

        type_label = QLabel("Connection Types:")
        type_label.setStyleSheet("color: #a5b0bc; font-size: 12px;")

        self.type_bar = QWidget()
        self.type_bar.setFixedHeight(16)
        self.type_bar.setStyleSheet("""
            QWidget {
                background: #141a26;
                border-radius: 8px;
                border: 1px solid #1f2a40;
            }
        """)

        type_layout.addWidget(type_label)
        type_layout.addWidget(self.type_bar, 1)

        summary_layout.addLayout(type_layout, 4, 0, 1, 3)

        # ======== Add to splitter ========
        splitter.addWidget(connections_group)
        splitter.addWidget(summary_group)
        splitter.setSizes([70, 30])

        main_layout.addWidget(splitter)

        # ======== Status Footer ========
        footer = QWidget()
        footer_layout = QHBoxLayout(footer)
        footer_layout.setContentsMargins(0, 0, 0, 0)

        self.status_label = QLabel("Last updated: --:--:--")
        self.status_label.setStyleSheet("color: #6e7681; font-size: 11px;")

        footer_layout.addWidget(self.status_label)
        footer_layout.addStretch()

        main_layout.addWidget(footer, 0)

    def _setup_timer(self):
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.refresh_data)
        self.timer.start(self.REFRESH_INTERVAL_MS)

    def _show_context_menu(self, pos):
        menu = QMenu(self)
        menu.setStyleSheet("""
            QMenu {
                background-color: #161b22;
                border: 1px solid #1f2a40;
                border-radius: 5px;
                color: #c9d1d9;
                padding: 4px;
            }
            QMenu::item {
                padding: 6px 20px;
                border-radius: 3px;
            }
            QMenu::item:selected {
                background-color: #00e0ff;
                color: #0d1117;
            }
        """)

        copy_action = menu.addAction("Copy Selected Rows")
        copy_action.triggered.connect(self._copy_selected_to_clipboard)

        analyze_action = menu.addAction("Analyze Connection")
        analyze_action.triggered.connect(self._analyze_selected_connection)

        menu.exec_(self.table.mapToGlobal(pos))

    def _analyze_selected_connection(self):
        selected = self.table.selectedItems()
        if selected and selected[0].row() < len(self.current_data):
            # In a real implementation, this would open a detailed analysis dialog
            logger.info(f"Analyzing connection: {self.current_data[selected[0].row()]}")

    def _copy_selected_to_clipboard(self):
        selected = self.table.selectedItems()
        if not selected:
            return

        rows = {}
        for item in selected:
            rows.setdefault(item.row(), []).append(item.text())

        headers = [self.table.horizontalHeaderItem(i).text() for i in range(self.table.columnCount())]
        text = "\t".join(headers) + "\n"
        text += "\n".join(["\t".join(v) for v in rows.values()])

        QApplication.clipboard().setText(text)

    def _clean_and_process_data(self, data: list) -> list:
        processed = []
        for d in data:
            timestamp = d.get("timestamp", "")
            if not timestamp:
                timestamp = datetime.now().strftime("%H:%M:%S")

            process_name = d.get("process_name", "Unknown")
            pid = d.get("pid", 0)
            src_ip = d.get("src_ip", "?")
            src_port = d.get("src_port", "?")
            dst_ip = d.get("dst_ip", "?")
            dst_port = d.get("dst_port", "?")
            proto = d.get("protocol", "N/A").upper()
            status = d.get("status", "Unknown")
            scope = d.get("scope", "Unknown")
            origin = d.get("origin", "Local")
            path = d.get("process_path", "-")

            # Determine severity based on connection characteristics
            severity = "Safe"
            if "external" in scope.lower():
                severity = "High"
            elif "agent" in origin.lower():
                severity = "Medium"
            elif "loopback" in scope.lower():
                severity = "Safe"
            elif proto == "UDP" and dst_port in ["53", "123"]:
                severity = "Low"
            elif proto == "TCP" and int(dst_port) > 1024:
                severity = "Low"

            processed.append({
                "timestamp": timestamp,
                "process_name": process_name,
                "pid": pid,
                "src": f"{src_ip}:{src_port}",
                "dst": f"{dst_ip}:{dst_port}",
                "protocol": proto,
                "status": status,
                "scope": scope,
                "origin": origin,
                "path": path,
                "severity": severity
            })
        return processed

    def _color_for_severity(self, severity: str) -> QColor:
        if severity == "High":
            return QColor("#ff4d4d")
        elif severity == "Medium":
            return QColor("#9575cd")
        elif severity == "Safe":
            return QColor("#00e0ff")
        else:
            return QColor("#4caf50")

    def _update_stats(self, conns: list):
        totals = {
            "Agents": 0,
            "External": 0,
            "Local": 0,
            "Loopback": 0,
            "TCP": 0,
            "UDP": 0,
            "HighRisk": 0,
            "MediumRisk": 0,
            "Safe": 0,
            "Total": len(conns)
        }

        for c in conns:
            if "agent" in c["origin"].lower():
                totals["Agents"] += 1
            if "external" in c["scope"].lower():
                totals["External"] += 1
            if "local" in c["scope"].lower():
                totals["Local"] += 1
            if "loopback" in c["scope"].lower():
                totals["Loopback"] += 1
            if c["protocol"] == "TCP":
                totals["TCP"] += 1
            if c["protocol"] == "UDP":
                totals["UDP"] += 1
            if c["severity"] == "High":
                totals["HighRisk"] += 1
            elif c["severity"] == "Medium":
                totals["MediumRisk"] += 1
            else:
                totals["Safe"] += 1

        # Update metric labels with colored text
        self.total_conn_label.setText(f"{totals['Total']}")
        self.external_conn_label.setText(f"{totals['External']}")
        self.tcp_conn_label.setText(f"{totals['TCP']}")
        self.udp_conn_label.setText(f"{totals['UDP']}")
        self.agent_conn_label.setText(f"{totals['Agents']}")
        self.local_conn_label.setText(f"{totals['Local']}")
        self.high_risk_label.setText(f"{totals['HighRisk']}")
        self.medium_risk_label.setText(f"{totals['MediumRisk']}")
        self.safe_connections_label.setText(f"{totals['Safe']}")

        # Update risk distribution bar
        total_risk = totals["HighRisk"] + totals["MediumRisk"] + totals["Safe"]
        if total_risk > 0:
            high_width = int(100 * totals["HighRisk"] / total_risk)
            medium_width = int(100 * totals["MediumRisk"] / total_risk)
            safe_width = 100 - high_width - medium_width

            self.risk_bar.setStyleSheet(f"""
                QWidget {{
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, 
                        stop:0 #ff4d4d, stop:{high_width / 100} #ff4d4d,
                        stop:{high_width / 100} #9575cd, stop:{(high_width + medium_width) / 100} #9575cd,
                        stop:{(high_width + medium_width) / 100} #00e0ff, stop:1 #00e0ff);
                    border-radius: 8px;
                    border: 1px solid #1f2a40;
                }}
            """)

        # Update connection type distribution
        total_types = totals["TCP"] + totals["UDP"]
        if total_types > 0:
            tcp_width = int(100 * totals["TCP"] / total_types)
            udp_width = 100 - tcp_width

            self.type_bar.setStyleSheet(f"""
                QWidget {{
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #00e0ff, stop:{tcp_width / 100} #00e0ff,
                        stop:{tcp_width / 100} #4caf50, stop:1 #4caf50);
                    border-radius: 8px;
                    border: 1px solid #1f2a40;
                }}
            """)

        # Update status label with current time
        current_time = datetime.now().strftime("%H:%M:%S")
        self.status_label.setText(f"Last updated: {current_time}")

    def refresh_data(self):
        if not self.isVisible():
            return

        try:
            data = self.controller.get_active_connections()
        except Exception as e:
            logger.error(f"Error fetching active connections: {e}")
            return

        if not isinstance(data, list) or not data:
            logger.warning("No active connections found or invalid data type.")
            self.table.setRowCount(0)
            return

        try:
            current_hash = hashlib.md5(json.dumps(data, sort_keys=True).encode()).hexdigest()
        except Exception as e:
            logger.error(f"Error hashing connection data: {e}")
            return

        if current_hash == getattr(self, "_last_data_hash", None):
            return

        self._last_data_hash = current_hash
        self.current_data = self._clean_and_process_data(data)
        self.table.setRowCount(0)

        high_risk_connections = []

        for conn in self.current_data:
            row = self.table.rowCount()
            self.table.insertRow(row)
            color = self._color_for_severity(conn["severity"])

            for col, val in enumerate([
                conn["timestamp"], conn["process_name"], str(conn["pid"]),
                conn["src"], conn["dst"], conn["protocol"],
                conn["status"], conn["scope"], conn["origin"], conn["path"],
                conn["severity"][0]
            ]):
                item = QTableWidgetItem(val)
                item.setTextAlignment(Qt.AlignCenter)
                item.setForeground(QBrush(color))

                if col == 10:
                    risk_color = (
                        "red" if conn["severity"] == "High"
                        else "orange" if conn["severity"] == "Medium"
                        else "cyan"
                    )
                    item.setToolTip(f"Risk Level: {conn['severity']}")
                    item.setData(Qt.ForegroundRole, QColor(risk_color))

                item.setToolTip(f"{conn['process_name']} ({conn['protocol']}) — {conn['severity']} Risk")
                self.table.setItem(row, col, item)

            if conn["severity"] == "High":
                high_risk_connections.append(conn)

        self._update_stats(self.current_data)

        if hasattr(self, "suspicious_tab") and hasattr(self.suspicious_tab, "update_suspicious_data"):
            self.suspicious_tab.update_suspicious_data(high_risk_connections)
class SuspiciousFetcher(QThread):
    data_ready = pyqtSignal(list)
    error = pyqtSignal(str)

    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.running = True

    def run(self):
        try:
            data = self.controller.get_suspicious_connections() if self.controller else []
            self.data_ready.emit(data)
        except Exception as e:
            self.error.emit(str(e))


class SuspiciousSubTab(QWidget):
    REFRESH_INTERVAL_MS = 8000

    def __init__(self, controller=None):
        super().__init__()
        self.controller = controller
        self.fetcher = None
        self.current_data = []
        self._setup_ui()
        self._setup_auto_refresh()


    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(8)

        # Header Section (Title, Status, Button)
        header_layout = QHBoxLayout()
        title = QLabel("🕷️ Suspicious Network Activity")
        title.setFont(QFont("Segoe UI", 12, QFont.Bold))  # تم تكبير الخط قليلاً
        title.setStyleSheet("color: #00bcd4;")

        self.status_label = QLabel("Last update: Initializing...")
        self.status_label.setFont(QFont("Segoe UI", 9))
        self.status_label.setStyleSheet("color: #a5b0bc;")

        refresh_btn = QPushButton("⟳ Refresh")
        refresh_btn.setCursor(Qt.PointingHandCursor)
        refresh_btn.setFixedWidth(90)
        refresh_btn.setStyleSheet("""
            QPushButton {
                background-color: #00bcd4;
                color: white;
                border-radius: 6px;
                padding: 4px 8px;
            }
            QPushButton:hover { background-color: #0097a7; }
        """)
        refresh_btn.clicked.connect(self.refresh_data)

        header_layout.addWidget(title)
        header_layout.addStretch()
        header_layout.addWidget(self.status_label)
        header_layout.addWidget(refresh_btn)
        layout.addLayout(header_layout)

        # Table Setup
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels([
            "Icon", "Source IP", "Destination IP", "Protocol", "Packets", "Risk Level"
        ])

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)  # Icon column
        header.setSectionResizeMode(1, QHeaderView.Stretch)  # Source IP
        header.setSectionResizeMode(2, QHeaderView.Stretch)  # Destination IP
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)  # Protocol
        header.setSectionResizeMode(4, QHeaderView.ResizeToContents)  # Packets
        header.setSectionResizeMode(5, QHeaderView.ResizeToContents)  # Risk Level

        # Table Properties and Styling
        self.table.setAlternatingRowColors(True)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.ExtendedSelection)  # تفعيل تحديد صفوف متعددة
        self.table.setShowGrid(False)
        self.table.verticalHeader().setVisible(False)
        self.table.setFont(QFont("Segoe UI", 9))
        self.table.setSortingEnabled(True)  # تم تفعيله

        # ربط قائمة السياق بالجدول
        self.table.setContextMenuPolicy(Qt.CustomContextMenu)
        self.table.customContextMenuRequested.connect(self._show_context_menu)

        self.table.setStyleSheet("""
            QTableWidget {
                background-color: #101010;
                color: #dcdcdc;
                gridline-color: #2b2b2b;
                selection-background-color: rgba(0, 188, 212, 0.2);
                selection-color: #00bcd4;
                alternate-background-color: #1a1a1a;
                border-radius: 8px;
                border: 1px solid #2b2b2b;
            }
            QHeaderView::section {
                background-color: #181818;
                color: #00bcd4;
                font-weight: bold;
                padding: 6px;
                border: none;
            }
            QTableWidget::item:selected {
                background-color: rgba(0, 188, 212, 0.25);
                color: #ffffff;
            }
        """)
        layout.addWidget(self.table)
        self.refresh_data()

    # ---------------------------------------------------------
    # DATA REFRESH & HANDLERS
    # ---------------------------------------------------------

    def _setup_auto_refresh(self):
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.refresh_data)
        self.timer.start(self.REFRESH_INTERVAL_MS)

    def refresh_data(self):
        if not self.isVisible():
            return

        if self.fetcher and self.fetcher.isRunning():
            return

        self.status_label.setText("⏳ Updating...")
        self.fetcher = SuspiciousFetcher(self.controller)
        self.fetcher.data_ready.connect(self.update_suspicious_data)
        self.fetcher.error.connect(self._handle_error)
        self.fetcher.start()

    def _handle_error(self, message):
        self.status_label.setText("⚠️ Error fetching data")
        QMessageBox.warning(self, "Error", f"Failed to fetch suspicious data:\n{message}")

    def update_suspicious_data(self, data):
        self.table.setRowCount(0)
        self.current_data = data

        if not data:
            self.status_label.setText("No suspicious activity detected ✅")
            return

        severity_colors = {
            "High": QColor("#ff3b3b"),
            "Medium": QColor("#ffa500"),
            "Low": QColor("#00e676"),  # Green
            "Unknown": QColor("#a5b0bc")  # Gray
        }

        for conn in data:
            row = self.table.rowCount()
            self.table.insertRow(row)

            severity = conn.get("severity", "Unknown")
            color = severity_colors.get(severity, QColor("gray"))
            icon = "🟥" if severity == "High" else ("🟧" if severity == "Medium" else "🟩")

            row_data = [
                icon,
                conn.get("src", "N/A"),
                conn.get("dst", "N/A"),
                conn.get("protocol", "N/A"),
                str(conn.get("packets", "0")),
                severity
            ]

            for col, val in enumerate(row_data):
                item = QTableWidgetItem(str(val))

                # المحاذاة حسب نوع البيانات
                if col in [1, 2]:  # Source IP, Destination IP
                    item.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
                else:
                    item.setTextAlignment(Qt.AlignCenter)

                # تنسيق عمود مستوى الخطر
                if col == 5:
                    item.setForeground(QBrush(color))
                    item.setFont(QFont("Segoe UI", 9, QFont.Bold))

                # إضافة لون خلفية خفيف لأيقونة مستوى الخطر
                if col == 0 and severity == "High":
                    item.setBackground(QBrush(QColor(255, 59, 59, 50)))  # أحمر شفاف

                self.table.setItem(row, col, item)

        self.status_label.setText(f"✅ Last update successful ({len(data)} activities detected)")
        self.table.sortItems(5, Qt.DescendingOrder)  # ترتيب البيانات تلقائيًا حسب مستوى الخطر (الأعلى أولاً)

    # ---------------------------------------------------------
    # CONTEXT MENU & COPY FEATURE
    # ---------------------------------------------------------

    def _show_context_menu(self, pos):
        menu = QMenu(self)
        menu.setStyleSheet("""
            QMenu {
                background-color: #161b22;
                border: 1px solid #1f2a40;
                border-radius: 5px;
                color: #c9d1d9;
                padding: 4px;
            }
            QMenu::item {
                padding: 6px 20px;
                border-radius: 3px;
            }
            QMenu::item:selected {
                background-color: #00bcd4;
                color: #0d1117;
            }
        """)

        copy_action = menu.addAction("Copy Selected Rows")
        copy_action.triggered.connect(self._copy_selected_to_clipboard)

        menu.exec_(self.table.mapToGlobal(pos))

    def _copy_selected_to_clipboard(self):
        selected_ranges = self.table.selectedRanges()
        if not selected_ranges:
            return

        rows_to_copy = set()
        for range_ in selected_ranges:
            for row in range(range_.topRow(), range_.bottomRow() + 1):
                rows_to_copy.add(row)

        # Headers for the clipboard output
        headers = [self.table.horizontalHeaderItem(i).text() for i in range(self.table.columnCount())]
        output = ["\t".join(headers)]

        # Extract data from the table (not self.current_data, to respect current sorting/filters if any)
        for row in sorted(list(rows_to_copy)):
            row_values = []
            for col in range(self.table.columnCount()):
                item = self.table.item(row, col)
                row_values.append(item.text() if item else "")
            output.append("\t".join(row_values))

        QApplication.clipboard().setText("\n".join(output))

class AlertsAndLogsTab(QWidget):
    def __init__(self, data_fetcher, logs_controller):
        super().__init__()
        self.data_fetcher = data_fetcher
        self.logs_controller = logs_controller

        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(8)

        # ---- العنوان ----
        title = QLabel("⚠ Alerts & 📜 Logs")
        title.setFont(QFont("Segoe UI", 14, QFont.Bold))
        title.setStyleSheet("color: #00e5ff;")
        layout.addWidget(title)

        # ---- Sub Tabs ----
        self.sub_tabs = QTabWidget()
        self.sub_tabs.setFont(QFont("Segoe UI", 10))
        self.sub_tabs.setDocumentMode(True)

        # ✅ Alerts Tab (موجود أصلاً)
        self.alerts_tab = AlertsTab(self.data_fetcher)
        self.sub_tabs.addTab(self.alerts_tab, "Alerts")

        # ✅ System Logs Tab (موجود أصلاً)
        self.logs_tab = LogsTab(self.logs_controller)
        self.sub_tabs.addTab(self.logs_tab, "System Logs")

        # ✅ Flows Log SubTab
        self.sub_tabs.addTab(FlowsLogSubTab(), "Flows Log")

        # ✅ Alerts Log SubTab
        self.sub_tabs.addTab(AlertsLogSubTab(), "Alerts Log")

        # ✅ Export / Import SubTab
        self.sub_tabs.addTab(ExportImportSubTab(), "Export / Import")

        layout.addWidget(self.sub_tabs)

class MonitoredDevicesTab(QWidget):
    def __init__(self, data_fetcher):
        super().__init__()
        self.data_fetcher = data_fetcher

        # ================== Layout الأساسي ==================
        layout = QVBoxLayout(self)
        layout.setContentsMargins(5, 5, 5, 5)
        layout.setSpacing(4)

        # ---- التابات ----
        self.sub_tabs = QTabWidget()
        self.sub_tabs.setFont(QFont("Segoe UI", 10))
        self.sub_tabs.setDocumentMode(True)

        self.sub_tabs.addTab(DevicesTab(data_fetcher), "Devices Overview")
        self.sub_tabs.addTab(DevicesListSubTab(data_fetcher), "Devices List")
        self.sub_tabs.addTab(AgentStatusSubTab(data_fetcher), "Agent Status")
        self.sub_tabs.addTab(PoliciesSubTab(data_fetcher), "Policies")
        self.sub_tabs.addTab(RemoteControlSubTab(data_fetcher), "Remote Control")

        layout.addWidget(self.sub_tabs, stretch=1)

        # ---- Status bar ----
        self.status_bar = QLabel("Ready")
        self.status_bar.setStyleSheet("color: #4fc3f7; font-weight: bold; padding: 2px;")
        layout.addWidget(self.status_bar)

        self.refresh_data()



    def refresh_data(self):
        self.data_fetcher.fetch_devices()
        self.status_bar.setText("Data refreshed successfully")

    def show_help(self):
        help_text = """
        <h3>Monitored Devices Help</h3>
        <p>This tab allows you to manage and monitor all devices in your network.</p>

        <h4>Devices List</h4>
        <p>View and manage all devices in your network. You can search, filter, and export device data.</p>

        <h4>Agent Status</h4>
        <p>Monitor the status of your monitoring agents. View heartbeat activity and restart agents if needed.</p>

        <h4>Policies</h4>
        <p>Define and manage monitoring policies. Test policies before applying them to your network.</p>

        <h4>Remote Control</h4>
        <p>Send commands to remote devices and view command history.</p>
        """

        dialog = QDialog(self)
        dialog.setWindowTitle("Monitored Devices Help")
        dialog.setMinimumSize(600, 400)

        layout = QVBoxLayout(dialog)
        help_label = QLabel(help_text)
        help_label.setWordWrap(True)
        help_label.setTextFormat(Qt.RichText)
        layout.addWidget(help_label)

        close_btn = QPushButton("Close")
        close_btn.clicked.connect(dialog.accept)
        layout.addWidget(close_btn)

        dialog.exec_()


class DeviceWidget(QWidget):
    """عنصر مخصص لكل جهاز"""
    def __init__(self, device, parent=None):
        super().__init__(parent)
        self.device = device
        self.setAttribute(Qt.WA_Hover)

        # ====== Layout ======
        self.layout = QVBoxLayout(self)
        self.layout.setAlignment(Qt.AlignCenter)
        self.layout.setContentsMargins(5, 5, 5, 5)

        # أيقونة الجهاز
        self.icon = QLabel()
        pixmap = QPixmap("icons/computer.png").scaled(
            64, 64, Qt.KeepAspectRatio, Qt.SmoothTransformation
        )
        self.icon.setPixmap(pixmap)
        self.icon.setAlignment(Qt.AlignCenter)
        self.layout.addWidget(self.icon)


        self.name_lbl = QLabel(f"🖥️ {device.get('name', 'Unknown')}")
        self.ip_lbl = QLabel(f"🌐 {device.get('ip', '0.0.0.0')}")
        self.status_lbl = QLabel(f"📡 {device.get('status', 'Unknown')}")

        for lbl in (self.name_lbl, self.ip_lbl, self.status_lbl):
            lbl.setAlignment(Qt.AlignCenter)
            lbl.setStyleSheet("color: white; font-size: 12px;")
            self.layout.addWidget(lbl)


        self.restart_btn = QPushButton("🔄 Restart")
        self.remove_btn = QPushButton("🗑 Remove")
        for btn in (self.restart_btn, self.remove_btn):
            btn.setVisible(False)
            btn.setStyleSheet("""
                QPushButton {
                    background: #2d2d3a;
                    color: white;
                    border-radius: 8px;
                    padding: 5px 10px;
                }
                QPushButton:hover {
                    background: #3b3b4d;
                }
            """)
            self.layout.addWidget(btn)

        # أنيميشن للوميض
        self.flash_anim = QPropertyAnimation(self, b"windowOpacity")
        self.flash_anim.setDuration(500)
        self.flash_anim.setStartValue(1.0)
        self.flash_anim.setEndValue(0.5)
        self.flash_anim.setLoopCount(2)

    def enterEvent(self, event):
        """عند المرور بالماوس يبدأ الوميض"""
        self.flash_anim.start()
        super().enterEvent(event)

    def mousePressEvent(self, event):
        """إظهار/إخفاء الأزرار عند الضغط"""
        visible = not self.restart_btn.isVisible()
        self.restart_btn.setVisible(visible)
        self.remove_btn.setVisible(visible)
        super().mousePressEvent(event)


class DevicesTab(QWidget):
    def __init__(self, backend):
        super().__init__()
        self.backend = backend

        # تكبير حجم النافذة
        self.setMinimumSize(1200, 800)

        # ================== Layout الأساسي ==================
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(15, 15, 15, 15)
        main_layout.setSpacing(12)

        # ---- العنوان + فلترة في صف واحد ----
        header_layout = QHBoxLayout()
        self.connected_label = QLabel("Connected Devices: 0")
        self.connected_label.setStyleSheet("""
            QLabel {
                font-weight: bold;
                font-size: 15px;
                color: #00e5ff;
            }
        """)
        header_layout.addWidget(self.connected_label)

        header_layout.addStretch()

        filter_label = QLabel("Filter:")
        filter_label.setStyleSheet("color: #c9d1d9; font-size: 13px;")
        header_layout.addWidget(filter_label)

        self.filter_combo = QComboBox()
        self.filter_combo.addItems(["All", "Online", "Offline", "Inactive"])
        self.filter_combo.currentTextChanged.connect(self.apply_filter)
        self.filter_combo.setStyleSheet("""
            QComboBox {
                background-color: #21262d;
                color: #c9d1d9;
                border: 1px solid #30363d;
                border-radius: 5px;
                padding: 4px 8px;
            }
            QComboBox::drop-down {
                border: none;
            }
            QComboBox QAbstractItemView {
                background-color: #161b22;
                selection-background-color: #00e5ff;
                selection-color: black;
            }
        """)
        header_layout.addWidget(self.filter_combo)

        main_layout.addLayout(header_layout)

        # ---- شبكة الأجهزة (Scroll + Grid) ----
        self.devices_scroll = QScrollArea()
        self.devices_scroll.setWidgetResizable(True)
        try:
            self.devices_scroll.setStyleSheet("""
                QScrollArea {
                    background-color: #0d1117;
                    border: 1px solid #30363d;
                    border-radius: 8px;
                }
                QScrollBar:vertical {
                    background: #161b22;
                    width: 10px;
                    margin: 0px;
                }
                QScrollBar::handle:vertical {
                    background: #30363d;
                    min-height: 20px;
                    border-radius: 5px;
                }
                QScrollBar::handle:vertical:hover {
                    background: #00e5ff;
                }
                QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                    height: 0px;
                }
            """)
        except Exception as e:
            print("⚠️ StyleSheet Error:", e)

        # حاوية الأجهزة
        self.devices_container = QWidget()
        self.devices_container.setStyleSheet("""
            QWidget {
                background-color: qlineargradient(
                    spread:pad, 
                    x1:0, y1:0, 
                    x2:1, y2:1, 
                    stop:0 #001738, 
                    stop:1 #002b5c
                );
                border: 1px solid #0a3d62;
                border-radius: 10px;
            }
        """)

        self.devices_grid = QGridLayout(self.devices_container)
        self.devices_grid.setSpacing(30)  # مسافات بين الأجهزة
        self.devices_grid.setContentsMargins(20, 20, 20, 20)
        self.devices_grid.setAlignment(Qt.AlignTop | Qt.AlignLeft)

        self.devices_scroll.setWidget(self.devices_container)
        main_layout.addWidget(self.devices_scroll, stretch=6)  # الشبكة تاخد الجزء الأكبر

        # ---- شريط تحكم صغير (تحميل + Progress + زر التحديث) ----
        controls_layout = QHBoxLayout()

        # أيقونة التحميل (GIF)
        self.loading_icon = QLabel()
        self.loading_icon.setFixedSize(48, 48)  # أكبر شوية عشان يبان
        self.loading_icon.setScaledContents(True)

        self.loading_gif = QMovie("icons/loading.gif")

        if not self.loading_gif.isValid():
            print("❌ لم يتم العثور على ملف loading.gif داخل مجلد icons")
        else:
            self.loading_icon.setMovie(self.loading_gif)
            self.loading_gif.start()
            self.loading_icon.setVisible(True)

        controls_layout.addWidget(self.loading_icon)

        # شريط التقدم
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(True)
        self.progress_bar.setFixedHeight(16)
        self.progress_bar.setRange(0, 0)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 1px solid #30363d;
                border-radius: 4px;
                background: #161b22;
                color: #c9d1d9;
                text-align: center;
            }
            QProgressBar::chunk {
                background-color: #00e5ff;
                width: 20px;
                margin: 0.5px;
            }
        """)
        controls_layout.addWidget(self.progress_bar, stretch=1)

        controls_layout.addStretch()

        # زر التحديث
        self.refresh_btn = QPushButton("Refresh Devices")
        self.refresh_btn.setStyleSheet("""
            QPushButton {
                background: #21262d;
                color: #c9d1d9;
                border: 1px solid #30363d;
                border-radius: 4px;
                padding: 5px 12px;
            }
            QPushButton:hover {
                background: #2d333b;
            }
        """)
        self.refresh_btn.clicked.connect(self.load_devices)
        controls_layout.addWidget(self.refresh_btn)

        main_layout.addLayout(controls_layout)

        # ---- Status bar ----
        self.status_bar = QLabel("Ready")
        self.status_bar.setStyleSheet("color: #4fc3f7; font-size: 12px; font-weight: bold;")
        main_layout.addWidget(self.status_bar)

        # ================== Signals ==================
        self.backend.active_agents_updated.connect(self.update_devices_table)

        # ================== Internal ==================
        self.devices = []
        self.filtered_status = "All"

        # ================== Auto-refresh ==================
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.load_devices)
        self.timer.start(5000)

        # ================== Initial load ==================
        self.load_devices()

    # ------------------ UI Helper ------------------
    def create_device_widget(self, device):
        """إنشاء عنصر جهاز بسيط (أيقونة + معلومات)"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setAlignment(Qt.AlignCenter)
        layout.setContentsMargins(0, 0, 0, 0)

        # أيقونة الجهاز
        icon = QLabel()
        pixmap = QPixmap("icons/computer.png").scaled(
            72, 72, Qt.KeepAspectRatio, Qt.SmoothTransformation
        )
        icon.setPixmap(pixmap)
        icon.setAlignment(Qt.AlignCenter)
        layout.addWidget(icon)

        # معلومات الجهاز
        name_lbl = QLabel(f"🖥️ {device.get('name', 'Unknown')}")
        ip_lbl = QLabel(f"🌐 {device.get('ip', '0.0.0.0')}")
        status_lbl = QLabel(f"📡 {device.get('status', 'Unknown')}")

        for lbl in (name_lbl, ip_lbl, status_lbl):
            lbl.setAlignment(Qt.AlignCenter)
            lbl.setStyleSheet("color: white; font-size: 12px;")
            layout.addWidget(lbl)

        return widget

    # ------------------ Main Logic ------------------
    def load_devices(self):
        try:
            self.progress_bar.setVisible(True)
            self.progress_bar.setRange(0, 0)
            self.loading_icon.setVisible(True)
            self.loading_gif.start()
            self.status_bar.setText("🔄 Loading devices...")

            self.backend.fetch_active_agents()
        except Exception as e:

            self.loading_icon.setVisible(False)
            self.loading_gif.stop()
            self.status_bar.setText("❌ Failed to load devices")
            QMessageBox.warning(self, "Error", str(e))

    def update_devices_table(self, devices):
        """تحديث شبكة الأجهزة في الواجهة"""
        self.devices = devices
        filtered = self.filter_devices(devices)

        # 🧹 تنظيف الشبكة القديمة
        while self.devices_grid.count():
            item = self.devices_grid.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

        if not filtered:
            # 🚫 مفيش أجهزة → اعرض رسالة + أيقونة تحميل
            empty_widget = QWidget()
            layout = QHBoxLayout(empty_widget)
            layout.setAlignment(Qt.AlignCenter)
            layout.setContentsMargins(0, 0, 0, 0)

            icon_lbl = QLabel()
            icon_lbl.setFixedSize(120, 120)
            icon_lbl.setScaledContents(True)

            gif_path = "icons/loading.gif"
            if os.path.exists(gif_path):
                loading_gif = QMovie(gif_path)
                loading_gif.setScaledSize(QSize(120, 120))
                icon_lbl.setMovie(loading_gif)
                loading_gif.start()
            else:
                icon_lbl.setText("🔄")

            msg_lbl = QLabel("Searching for devices...")
            msg_lbl.setStyleSheet("color: gray; font-size: 14px;")

            layout.addWidget(icon_lbl)
            layout.addWidget(msg_lbl)

            self.devices_grid.addWidget(empty_widget, 0, 0, 1, 5, Qt.AlignCenter)

        else:
            # ✅ عرض الأجهزة في شكل شبكة (5 أعمدة)
            row, col = 0, 0
            for device in filtered:
                widget = self.create_device_widget(device)
                self.devices_grid.addWidget(widget, row, col)

                col += 1
                if col >= 5:
                    col = 0
                    row += 1

        # ✅ تحديث العناوين
        self.connected_label.setText(f"Connected Devices: {len(filtered)}")
        self.status_bar.setText(f"✅ Devices updated ({len(filtered)})")

        # ✅ إخفاء أيقونة التحميل العامة إن وجدت
        if hasattr(self, "loading_icon"):
            self.loading_icon.setVisible(False)
        if hasattr(self, "loading_gif"):
            self.loading_gif.stop()

    # ------------------ Filtering ------------------
    def apply_filter(self, status):
        self.filtered_status = status
        self.update_devices_table(self.devices)

    def filter_devices(self, devices):
        if self.filtered_status == "All":
            return devices
        return [d for d in devices if d.get("status") == self.filtered_status]

    def refresh_table(self):
        """تحديث عرض الأجهزة في الشبكة بشكل احترافي"""

        # 🌀 دمج الأجهزة من المصدرين
        combined_list = self.devices + self.agents

        # 🔎 دالة لتوحيد الحالات
        def normalize_status(status):
            mapping = {"متصل": "online", "غير متصل": "offline", "نشط": "inactive"}
            return mapping.get(status, status).lower()

        # ✨ فلترة حسب الحالة المختارة
        filtered_list = [
            item for item in combined_list
            if self.filtered_status == "All"
               or normalize_status(item.get("status", "unknown")) == self.filtered_status.lower()
        ]

        # 🔢 تحديث عداد الأجهزة المتصلة
        connected_count = sum(
            1 for item in combined_list if normalize_status(item.get("status", "")) == "online"
        )
        self.connected_label.setText(f"Connected Devices: {connected_count}")

        # 📜 إنشاء Scroll + Grid في أول مرة فقط
        if not hasattr(self, "devices_scroll"):
            self.devices_scroll = QScrollArea()
            self.devices_scroll.setWidgetResizable(True)

            self.devices_container = QWidget()
            self.devices_grid = QGridLayout(self.devices_container)
            self.devices_grid.setSpacing(20)

            self.devices_scroll.setWidget(self.devices_container)
            self.layout().insertWidget(2, self.devices_scroll)

            # 🗂️ خريطة تربط كل جهاز بالـ widget الخاص به
            self.device_widgets = {}

        # 🧹 تعيين الأجهزة الحالية
        existing_ids = set(self.device_widgets.keys())
        new_ids = set(str(item.get("id")) for item in filtered_list)

        # 🔄 تحديث أو إضافة الأجهزة
        for idx, item in enumerate(filtered_list):
            device_id = str(item.get("id"))

            if device_id in self.device_widgets:
                # ✅ تحديث البيانات بدون إعادة بناء الكارت
                frame, name_label, ip_label, status_label, icon_label = self.device_widgets[device_id]

                name_label.setText(item.get("name", f"Device {device_id}"))
                ip_label.setText(item.get("ip", "Unknown IP"))

                # 🎨 تحديث الحالة + الأيقونة
                state = normalize_status(item.get("status", "unknown"))
                if state == "online":
                    status_label.setText("● Online")
                    status_label.setStyleSheet("color: lightgreen; font-size: 11px;")
                    icon_label.setPixmap(
                        QPixmap("icons/pc_online.png").scaled(64, 64, Qt.KeepAspectRatio, Qt.SmoothTransformation))
                elif state == "offline":
                    status_label.setText("● Offline")
                    status_label.setStyleSheet("color: red; font-size: 11px;")
                    icon_label.setPixmap(
                        QPixmap("icons/pc_offline.png").scaled(64, 64, Qt.KeepAspectRatio, Qt.SmoothTransformation))
                elif state == "inactive":
                    status_label.setText("● Inactive")
                    status_label.setStyleSheet("color: orange; font-size: 11px;")
                    icon_label.setPixmap(
                        QPixmap("icons/pc_inactive.png").scaled(64, 64, Qt.KeepAspectRatio, Qt.SmoothTransformation))
                else:
                    status_label.setText("● Unknown")
                    status_label.setStyleSheet("color: gray; font-size: 11px;")
                    icon_label.setPixmap(
                        QPixmap("icons/device.png").scaled(64, 64, Qt.KeepAspectRatio, Qt.SmoothTransformation))

            else:
                # 🆕 جهاز جديد → بناء كارت
                device_frame = QFrame()
                device_frame.setFixedSize(150, 190)
                device_frame.setStyleSheet("""
                    QFrame {
                        background-color: #1e272e;
                        border-radius: 12px;
                        padding: 10px;
                        border: 1px solid #34495e;
                    }
                    QFrame:hover {
                        background-color: #2f3640;
                        border: 1px solid #2980b9;
                    }
                    QLabel {
                        color: white;
                    }
                """)

                vbox = QVBoxLayout(device_frame)
                vbox.setAlignment(Qt.AlignCenter)

                # أيقونة الجهاز
                icon_label = QLabel()
                icon_label.setAlignment(Qt.AlignCenter)
                vbox.addWidget(icon_label)

                # اسم الجهاز
                name_label = QLabel(item.get("name", f"Device {device_id}"))
                name_label.setAlignment(Qt.AlignCenter)
                name_label.setStyleSheet("font-weight: bold; font-size: 13px;")
                vbox.addWidget(name_label)

                # عنوان IP
                ip_label = QLabel(item.get("ip", "Unknown IP"))
                ip_label.setAlignment(Qt.AlignCenter)
                ip_label.setStyleSheet("color: #bdc3c7; font-size: 11px;")
                vbox.addWidget(ip_label)

                # حالة الجهاز
                status_label = QLabel()
                status_label.setAlignment(Qt.AlignCenter)
                vbox.addWidget(status_label)

                # 🎨 تعيين الحالة + الأيقونة
                state = normalize_status(item.get("status", "unknown"))
                if state == "online":
                    status_label.setText("● Online")
                    status_label.setStyleSheet("color: lightgreen; font-size: 11px;")
                    icon_label.setPixmap(
                        QPixmap("icons/pc_online.png").scaled(64, 64, Qt.KeepAspectRatio, Qt.SmoothTransformation))
                elif state == "offline":
                    status_label.setText("● Offline")
                    status_label.setStyleSheet("color: red; font-size: 11px;")
                    icon_label.setPixmap(
                        QPixmap("icons/pc_offline.png").scaled(64, 64, Qt.KeepAspectRatio, Qt.SmoothTransformation))
                elif state == "inactive":
                    status_label.setText("● Inactive")
                    status_label.setStyleSheet("color: orange; font-size: 11px;")
                    icon_label.setPixmap(
                        QPixmap("icons/pc_inactive.png").scaled(64, 64, Qt.KeepAspectRatio, Qt.SmoothTransformation))
                else:
                    status_label.setText("● Unknown")
                    status_label.setStyleSheet("color: gray; font-size: 11px;")
                    icon_label.setPixmap(
                        QPixmap("icons/device.png").scaled(64, 64, Qt.KeepAspectRatio, Qt.SmoothTransformation))

                # ➕ إضافة للشبكة
                row, col = divmod(idx, 3)
                self.devices_grid.addWidget(device_frame, row, col)

                # 🗂️ حفظ المرجع
                self.device_widgets[device_id] = (device_frame, name_label, ip_label, status_label, icon_label)

        # 🗑️ إزالة الأجهزة اللي مش موجودة
        for removed_id in existing_ids - new_ids:
            frame, *_ = self.device_widgets[removed_id]
            frame.deleteLater()
            del self.device_widgets[removed_id]

        # 📌 تحديث حالة الـ status bar
        self.status_bar.setText(f"📋 Showing {len(filtered_list)} devices (filtered)")

    def restart_agent(self, agent_id):
        try:
            # ✅ تأكيد قبل التنفيذ
            reply = QMessageBox.question(
                self,
                "Confirm Restart",
                f"Are you sure you want to restart agent {agent_id}?",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )
            if reply != QMessageBox.Yes:
                return

            # UI feedback
            self.status_bar.setText(f"🔄 Restarting agent {agent_id}...")
            self.status_bar.setStyleSheet("color: #2980b9; font-weight: bold;")
            self.progress_bar.setVisible(True)
            self.progress_bar.setRange(0, 0)  # Indeterminate

            # تنفيذ في الخلفية
            self.backend.restart_agent(agent_id)

            # تحديث الواجهة بعد التنفيذ

            self.status_bar.setText(f"✅ Agent {agent_id} restarted successfully")
            self.status_bar.setStyleSheet("color: #27ae60; font-weight: bold;")

            QMessageBox.information(self, "Restarted", f"Agent {agent_id} restarted successfully ✅")

        except Exception as e:

            self.status_bar.setText(f"❌ Failed to restart agent {agent_id}")
            self.status_bar.setStyleSheet("color: #e74c3c; font-weight: bold;")
            QMessageBox.critical(self, "Error", f"Restart failed:\n{str(e)}")

    def remove_agent(self, agent_id):
        try:
            # ✅ تأكيد قبل الحذف
            reply = QMessageBox.warning(
                self,
                "Confirm Removal",
                f"⚠️ This will permanently remove agent {agent_id}.\nAre you sure?",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )
            if reply != QMessageBox.Yes:
                return

            # UI feedback
            self.status_bar.setText(f"🗑️ Removing agent {agent_id}...")
            self.status_bar.setStyleSheet("color: #d35400; font-weight: bold;")
            self.progress_bar.setVisible(True)
            self.progress_bar.setRange(0, 0)

            # تنفيذ في الخلفية
            self.backend.remove_agent(agent_id)

            # تحديث الواجهة

            self.status_bar.setText(f"✅ Agent {agent_id} removed successfully")
            self.status_bar.setStyleSheet("color: #27ae60; font-weight: bold;")

            QMessageBox.information(self, "Removed", f"Agent {agent_id} removed successfully 🗑️")

        except Exception as e:

            self.status_bar.setText(f"❌ Failed to remove agent {agent_id}")
            self.status_bar.setStyleSheet("color: #e74c3c; font-weight: bold;")
            QMessageBox.critical(self, "Error", f"Remove failed:\n{str(e)}")


class DevicesListSubTab(QWidget):
    def __init__(self, data_fetcher=None, db_path="network.db"):
        super().__init__()
        self.data_fetcher = data_fetcher
        self.db_path = db_path
        self.loading_movie = None

        self.setup_ui()
        self.setup_connections()
        self.load_devices_from_db()

    def setup_ui(self):

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        main_layout.setSpacing(15)


        control_layout = QHBoxLayout()
        control_layout.setContentsMargins(20, 15, 20, 15)
        control_layout.setSpacing(15)
        control_layout.setAlignment(Qt.AlignTop)

        # عدد الأجهزة (مُحسّن)
        self.devices_count_label = QLabel("Total Devices: 0")
        self.devices_count_label.setStyleSheet("""
            QLabel {
                font-size: 14px;
                font-weight: bold;
                color: #B0C4DE;
                padding: 8px 15px;
                background-color: #252e3f;
                border-radius: 8px;
                border: 1px solid #3a4457;
            }
        """)
        control_layout.addWidget(self.devices_count_label)
        control_layout.addStretch(1)

        # حقل البحث (مُحسّن)
        search_group_layout = QHBoxLayout()
        search_group_layout.setContentsMargins(0, 0, 0, 0)
        search_group_layout.setSpacing(10)

        search_label = QLabel("🔍 Search:")
        search_label.setStyleSheet("""
            QLabel {
                color: #B0C4DE;
                font-size: 13px;
                font-weight: bold;
                padding: 3px 0;
            }
        """)
        search_group_layout.addWidget(search_label)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search by name, IP, or MAC...")
        self.search_input.setMinimumWidth(350)
        self.search_input.textChanged.connect(self.filter_devices)
        self.search_input.setStyleSheet("""
            QLineEdit {
                padding: 10px 15px;
                border: 1px solid #3a4457;
                border-radius: 10px;
                font-size: 13px;
                background-color: #252e3f;
                color: #E6E6FA;
                min-height: 40px;
            }
            QLineEdit:focus {
                border: 1px solid #00e5ff;
                background-color: #303a4c;
                box-shadow: 0 0 0 2px rgba(0, 229, 255, 0.2);
            }
        """)
        search_group_layout.addWidget(self.search_input)
        control_layout.addLayout(search_group_layout)
        control_layout.addStretch(1)

        # أزرار التحكم (مُحسّن)
        button_group_layout = QHBoxLayout()
        button_group_layout.setContentsMargins(0, 0, 0, 0)
        button_group_layout.setSpacing(10)

        self.export_btn = QPushButton("📤 Export CSV")
        self.export_btn.setToolTip("Export all devices to CSV file")
        self.export_btn.clicked.connect(self.export_devices)
        self.export_btn.setFixedHeight(40)

        self.refresh_btn = QPushButton("🔄 Refresh")
        self.refresh_btn.setToolTip("Refresh devices list")
        self.refresh_btn.clicked.connect(self.load_devices_from_db)
        self.refresh_btn.setFixedHeight(40)

        button_style = """
            QPushButton {
                padding: 0 20px;
                border: 1px solid #3a4457;
                border-radius: 10px;
                font-weight: bold;
                font-size: 13px;
                background-color: #252e3f;
                color: #E6E6FA;
                min-width: 120px;
                height: 40px;
                transition: all 0.3s;
            }
            QPushButton:hover {
                background-color: #303a4c;
                border-color: #00e5ff;
            }
            QPushButton:pressed {
                background-color: #1a222f;
            }
        """
        self.export_btn.setStyleSheet(button_style)
        self.refresh_btn.setStyleSheet(button_style)

        button_group_layout.addWidget(self.export_btn)
        button_group_layout.addWidget(self.refresh_btn)
        control_layout.addLayout(button_group_layout)
        main_layout.addLayout(control_layout)

        # فاصل أنيق
        separator = QFrame()
        separator.setFrameShape(QFrame.HLine)
        separator.setFrameShadow(QFrame.Sunken)
        separator.setStyleSheet("QFrame { border: 1px solid #3a4457; margin: 0 20px; }")
        main_layout.addWidget(separator)

        # استخدام QSplitter لتقسيم الواجهة (مُحسّن)
        splitter = QSplitter(Qt.Horizontal)
        splitter.setStyleSheet("""
            QSplitter {
                background-color: #1a1f2b;
                border: none;
            }
            QSplitter::handle {
                background-color: #3a4457;
                width: 2px;
                margin: 0 5px;
            }
            QSplitter::handle:hover {
                background-color: #00e5ff;
            }
        """)
        splitter.setHandleWidth(4)
        splitter.setChildrenCollapsible(False)

        # الجزء الأيسر: الجدول (مُحسّن)
        self.setup_table()
        splitter.addWidget(self.table)

        # الجزء الأيمن: لوحة التفاصيل (مُحسّن)
        self.setup_details_panel()
        splitter.addWidget(self.details_panel)

        # تعيين النسب بشكل أفضل وجعل الجدول يأخذ كامل المساحة
        splitter.setSizes([int(self.width() * 0.7), int(self.width() * 0.3)])

        # إضافة الم splitter مع نسبة تمدد لملء المساحة المتاحة
        main_layout.addWidget(splitter, 1)  # هذا هو التغيير الرئيسي

        # شريط الحالة (مُحسّن)
        self.setup_status_bar(main_layout)

        # التصميم العام
        self.setStyleSheet("""
            QWidget {
                background-color: #1a1f2b;
                color: #E6E6FA;
                font-family: 'Segoe UI', 'Roboto', sans-serif;
            }
        """)

    def setup_table(self):
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Device Name", "IP Address", "MAC Address", "Last Seen"])
        self.table.setAlternatingRowColors(True)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.table.setSortingEnabled(True)
        self.table.setShowGrid(False)
        self.table.verticalHeader().setVisible(False)
        self.table.setContextMenuPolicy(Qt.CustomContextMenu)
        self.table.customContextMenuRequested.connect(self.show_context_menu)
        self.table.itemSelectionChanged.connect(self.on_item_selected)

        # تأكيد أن الجدول يأخذ كامل المساحة المتاحة
        self.table.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        # تحسين تصميم الجدول
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: #1a1f2b;
                alternate-background-color: #252e3f;
                border: 1px solid #3a4457;
                border-radius: 12px;
                gridline-color: #3a4457;
                font-size: 13px;
                color: #E6E6FA;
                padding: 10px;
            }
            QHeaderView::section {
                background-color: #252e3f;
                color: #00e5ff;
                padding: 12px 15px;
                border: none;
                font-weight: bold;
                font-size: 14px;
                border-radius: 8px;
            }
            QTableWidget::item {
                padding: 12px 15px;
                border-bottom: 1px solid #3a4457;
                transition: all 0.3s;
            }
            QTableWidget::item:selected {
                background-color: #303a4c;
                color: #00e5ff;
                border: 1px solid #00e5ff;
            }
            QTableWidget::item:hover {
                background-color: #2a3445;
                border-left: 3px solid #00e5ff;
            }
        """)

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.Stretch)  # هذا العمود سيأخذ المساحة الفاضية
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeToContents)
        header.setHighlightSections(False)
        header.setStretchLastSection(False)  # تم تعطيلها لأننا نستخدم Stretch للعمود المحدد

    def setup_details_panel(self):
        self.details_panel = QFrame()
        self.details_panel.setStyleSheet("""
            QFrame {
                background-color: #1a1f2b;
                border: 1px solid #3a4457;
                border-radius: 12px;
                padding: 20px;
            }
        """)
        details_layout = QVBoxLayout(self.details_panel)
        details_layout.setContentsMargins(0, 0, 0, 0)
        details_layout.setSpacing(15)

        # عنوان لوحة التفاصيل
        title_container = QWidget()
        title_container.setStyleSheet("background-color: transparent;")
        title_layout = QHBoxLayout(title_container)
        title_layout.setContentsMargins(0, 0, 0, 0)
        title_layout.setSpacing(10)

        title_label = QLabel("Device Details")
        title_label.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: bold;
                color: #00e5ff;
                padding: 5px 0;
            }
        """)
        title_layout.addWidget(title_label)

        # أيقونة صغيرة بجانب العنوان
        icon_label = QLabel("ℹ️")
        icon_label.setStyleSheet("""
            QLabel {
                color: #00e5ff;
                font-size: 20px;
                padding: 0 5px;
            }
        """)
        title_layout.addWidget(icon_label)

        details_layout.addWidget(title_container)

        # فاصل أنيق
        title_separator = QFrame()
        title_separator.setFrameShape(QFrame.HLine)
        title_separator.setFrameShadow(QFrame.Sunken)
        title_separator.setStyleSheet("QFrame { border: 1px solid #3a4457; margin: 5px 0; }")
        details_layout.addWidget(title_separator)

        # محتوى التفاصيل (مُحسّن)
        self.details_info_label = QLabel()
        self.details_info_label.setWordWrap(True)
        self.details_info_label.setStyleSheet("""
            QLabel {
                color: #E6E6FA;
                font-size: 14px;
                line-height: 1.6;
                padding: 10px;
                background-color: #252e3f;
                border-radius: 10px;
                border: 1px solid #3a4457;
            }
        """)
        self.details_info_label.setText("Select a device from the table to view its details.")
        details_layout.addWidget(self.details_info_label)
        details_layout.addStretch()

    def on_item_selected(self):
        selected_items = self.table.selectedItems()
        if not selected_items:
            self.details_info_label.setText("Select a device from the table to view its details.")
            return

        row = selected_items[0].row()
        device_id = self.table.item(row, 0).text()
        device_data = {
            "id": device_id,
            "name": self.table.item(row, 1).text(),
            "ip": self.table.item(row, 2).text(),
            "mac": self.table.item(row, 3).text(),
            "last_seen": self.table.item(row, 4).text()
        }
        self.update_details_panel(device_data)

    def update_details_panel(self, device):
        full_device_info = self.get_additional_device_info(device['id'])

        # تصميم مُحسّن للمعلومات
        html_info = f"""
        <div style='background-color: #252e3f; padding: 15px; border-radius: 10px; color: #E6E6FA; border: 1px solid #3a4457;'>
            <h3 style='color: #00e5ff; margin-top: 0; padding-bottom: 8px; border-bottom: 1px solid #3a4457;'>Basic Information</h3>
            <table style='width: 100%; border-collapse: collapse;'>
                <tr><td style='padding: 8px 5px; font-weight: bold; color: #B0C4DE;'>Device Name:</td><td style='padding: 8px 5px;'>{device.get("name", "N/A")}</td></tr>
                <tr><td style='padding: 8px 5px; font-weight: bold; color: #B0C4DE;'>IP Address:</td><td style='padding: 8px 5px;'>{device.get("ip", "N/A")}</td></tr>
                <tr><td style='padding: 8px 5px; font-weight: bold; color: #B0C4DE;'>MAC Address:</td><td style='padding: 8px 5px;'>{device.get("mac", "N/A")}</td></tr>
                <tr><td style='padding: 8px 5px; font-weight: bold; color: #B0C4DE;'>Last Seen:</td><td style='padding: 8px 5px;'>{self.format_last_seen(device.get("last_seen", ""))}</td></tr>
            </table>
        </div>
        <br>
        <div style='background-color: #252e3f; padding: 15px; border-radius: 10px; color: #E6E6FA; border: 1px solid #3a4457;'>
            <h3 style='color: #00e5ff; margin-top: 0; padding-bottom: 8px; border-bottom: 1px solid #3a4457;'>Additional Information</h3>
            <p style='line-height: 1.6; margin: 0;'>{full_device_info.replace(chr(10), "<br>")}</p>
        </div>
        """
        self.details_info_label.setText(html_info)

    def setup_status_bar(self, layout):
        status_layout = QHBoxLayout()
        status_layout.setContentsMargins(20, 10, 20, 10)
        status_layout.setSpacing(15)

        # أيقونة التحميل (مُحسّنة)
        self.loading_icon = QLabel()
        self.loading_icon.setFixedSize(18, 18)
        self.loading_icon.setVisible(False)
        self.loading_icon.setStyleSheet("background: transparent;")
        status_layout.addWidget(self.loading_icon)

        # شريط الحالة (مُحسّن)
        self.status_bar = QLabel("Ready to load network devices...")
        self.status_bar.setStyleSheet("""
            QLabel {
                font-size: 12px;
                color: #B0C4DE;
                padding: 3px 0;
                background: transparent;
            }
        """)
        status_layout.addWidget(self.status_bar)
        status_layout.addStretch()

        # شريط التقدم (مُحسّن)
        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 0)
        self.progress_bar.setVisible(False)
        self.progress_bar.setFixedWidth(150)
        self.progress_bar.setFixedHeight(6)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 1px solid #3a4457;
                border-radius: 3px;
                background-color: #252e3f;
                height: 6px;
                text-align: center;
            }
            QProgressBar::chunk {
                background-color: #00e5ff;
                border-radius: 2px;
            }
        """)
        status_layout.addWidget(self.progress_bar)
        layout.addLayout(status_layout)

    # بقية الدوال بدون تغيير في المنطق مع تحسينات بسيطة في التصميم
    def setup_connections(self):
        if self.data_fetcher and hasattr(self.data_fetcher, 'devices_updated'):
            self.data_fetcher.devices_updated.connect(self.update_devices_table)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.load_devices_from_db)
        self.timer.start(15000)

    def get_db_connection(self):
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            return conn
        except sqlite3.Error as e:
            print(f"Database connection error: {e}")
            return None

    def load_devices_from_db(self):
        """
        Fetches comprehensive agent data from the 'agents' table.
        It includes all critical fields like OS, username, status, and the newly added MAC,
        while mapping 'hostname' to the expected 'name' key for the UI.
        """
        try:
            self._set_loading_state(True, "Loading registered agents (full data) from database...")
            conn = self.get_db_connection()
            if not conn:
                self._set_loading_state(False, "❌ Database connection failed")
                return

            cursor = conn.cursor()

            # 💡 التعديل: جلب جميع الأعمدة المهمة بما في ذلك البيانات المضافة حديثًا
            cursor.execute("""
                SELECT 
                    id, 
                    hostname AS name,  /* تعيين hostname إلى المفتاح name */
                    ip, 
                    os,                /* نظام التشغيل */
                    username,          /* اسم المستخدم */
                    status,            /* حالة الوكيل (Online/Offline) */
                    mac,               /* عنوان MAC (الآن موجود في Agents) */
                    version,           /* إصدار الوكيل */
                    cpu_usage,         /* استخدام وحدة المعالجة المركزية */
                    memory_usage,      /* استخدام الذاكرة */
                    last_seen
                FROM agents           /* القراءة من جدول agents */
                ORDER BY last_seen DESC
            """)


            devices = [dict(row) for row in cursor.fetchall()]
            conn.close()

            self.update_devices_table(devices)
            self._set_loading_state(False, f"✅ Loaded {len(devices)} agents with full details")

        except sqlite3.OperationalError as e:

            error_msg = f"Database structure error (Check table/column names in AGENTS table): {str(e)}"
            self._set_loading_state(False, f"❌ Error: {error_msg}")
            QMessageBox.critical(self, "Database Error",
                                 f"Failed to load devices due to structure mismatch (Did you run the updated _init_db?):\n{str(e)}")

        except Exception as e:
            error_msg = f"Unexpected error during device loading: {str(e)}"
            self._set_loading_state(False, f"❌ Error: {error_msg}")
            QMessageBox.warning(self, "Database Error", f"Failed to load devices:\n{str(e)}")

    def _set_loading_state(self, loading, message=None):
        self.progress_bar.setVisible(loading)
        self.loading_icon.setVisible(loading)
        if loading:
            try:
                if not self.loading_movie:
                    self.loading_movie = QMovie("icons/loading.gif")
                    self.loading_movie.setScaledSize(QSize(18, 18))
                    self.loading_icon.setMovie(self.loading_movie)
                self.loading_movie.start()
            except:
                self.loading_icon.setText("⏳")
        if message:
            self.status_bar.setText(message)

    def update_devices_table(self, devices):
        try:
            self.table.setRowCount(0)
            if not devices:
                self.devices_count_label.setText("Total Devices: 0")
                self.status_bar.setText("📭 No devices found in database")
                return

            for row_index, device in enumerate(devices):
                self.table.insertRow(row_index)

                self.table.setItem(row_index, 0, QTableWidgetItem(str(device.get("id", ""))))
                self.table.setItem(row_index, 1, QTableWidgetItem(device.get("name", "Unknown Device")))
                self.table.setItem(row_index, 2, QTableWidgetItem(device.get("ip", "Unknown")))
                self.table.setItem(row_index, 3, QTableWidgetItem(device.get("mac", "Unknown")))

                last_seen = device.get("last_seen", "")
                display_last_seen = self.format_last_seen(last_seen)
                last_seen_item = QTableWidgetItem(display_last_seen)
                if "Never" in display_last_seen or "days" in display_last_seen:
                    last_seen_item.setForeground(QBrush(QColor("#DC3545")))
                elif "hours" in display_last_seen:
                    last_seen_item.setForeground(QBrush(QColor("#FFC107")))
                else:
                    last_seen_item.setForeground(QBrush(QColor("#28A745")))
                self.table.setItem(row_index, 4, last_seen_item)

            self.devices_count_label.setText(f"Total Devices: {len(devices)}")
        except Exception as e:
            self.status_bar.setText(f"❌ Error updating table: {str(e)}")

    def find_device_row(self, device_id):
        for row in range(self.table.rowCount()):
            if self.table.item(row, 0).text() == device_id:
                return row
        return None

    def format_last_seen(self, last_seen):
        if not last_seen:
            return "Never"
        try:
            if isinstance(last_seen, str):
                last_seen = last_seen.replace('T', ' ').split('.')[0]
                dt_format = "%Y-%m-%d %H:%M:%S"
                last_seen_dt = datetime.strptime(last_seen, dt_format)
            else:
                last_seen_dt = last_seen
            now = datetime.now()
            diff = now - last_seen_dt
            if diff.days > 0:
                return f"{diff.days} days ago"
            elif diff.seconds > 3600:
                hours = diff.seconds // 3600
                return f"{hours} hours ago"
            elif diff.seconds > 60:
                minutes = diff.seconds // 60
                return f"{minutes} minutes ago"
            else:
                return "Just now"
        except:
            return str(last_seen)

    def filter_devices(self, text):
        text = text.lower().strip()
        if not text:
            for row in range(self.table.rowCount()):
                self.table.setRowHidden(row, False)
            return

        for row in range(self.table.rowCount()):
            match = False
            for col in range(self.table.columnCount()):
                item = self.table.item(row, col)
                if item and text in item.text().lower():
                    match = True
                    break
            self.table.setRowHidden(row, not match)

    def show_context_menu(self, position):
        menu = QMenu(self)
        menu.setStyleSheet("""
            QMenu {
                background-color: #252e3f;
                border: 1px solid #3a4457;
                border-radius: 8px;
                padding: 6px;
                font-size: 13px;
            }
            QMenu::item {
                padding: 10px 20px;
                border-radius: 6px;
                color: #E6E6FA;
            }
            QMenu::item:selected {
                background-color: #00e5ff;
                color: #1a1f2b;
            }
            QMenu::separator {
                height: 1px;
                background-color: #3a4457;
                margin: 5px 0;
            }
        """)
        selected = self.table.selectedItems()
        remove_device = menu.addAction("🗑️ Remove Device")
        menu.addSeparator()
        export_selected = menu.addAction("📤 Export Selected")
        action = menu.exec_(self.table.viewport().mapToGlobal(position))

        if action == remove_device:
            self.remove_selected_device()
        elif action == export_selected:
            self.export_selected_devices()

    def get_additional_device_info(self, device_id):
        try:
            conn = self.get_db_connection()
            if not conn:
                return "Unable to connect to database"
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM devices WHERE id = ?", (device_id,))
            device = cursor.fetchone()
            conn.close()
            if device:
                info = f"Database Record Details:\n"
                info += f"• Record ID: {device['id']}\n"
                info += f"• Device Name: {device['name']}\n"
                info += f"• IP Address: {device['ip']}\n"
                info += f"• MAC Address: {device['mac']}\n"
                info += f"• Last Connection: {device['last_seen']}\n"
                info += f"• Record Type: Network Device\n"
                info += f"• Data Source: Local Database\n"
                return info
            return "No additional information available"
        except Exception as e:
            return f"Error fetching additional info: {str(e)}"

    def remove_selected_device(self):
        selected = self.table.selectedItems()
        if not selected:
            QMessageBox.warning(self, "Warning", "Please select a device to remove.")
            return
        row = selected[0].row()
        device_id = self.table.item(row, 0).text()
        name = self.table.item(row, 1).text()
        confirm = QMessageBox.question(
            self, "Confirm Removal",
            f"Are you sure you want to remove device '{name}'?\n\nThis action cannot be undone.",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        if confirm == QMessageBox.Yes:
            try:
                conn = self.get_db_connection()
                if not conn:
                    QMessageBox.critical(self, "Error", "Cannot connect to database")
                    return
                cursor = conn.cursor()
                cursor.execute("DELETE FROM devices WHERE id = ?", (device_id,))
                conn.commit()
                conn.close()
                self.table.removeRow(row)
                self.status_bar.setText(f"✅ Device '{name}' removed successfully")
                self.load_devices_from_db()
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to remove device:\n{str(e)}")

    def export_devices(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Export Devices", "network_devices_export.csv", "CSV Files (*.csv)"
        )
        if file_path:
            try:
                with open(file_path, 'w', newline='', encoding='utf-8') as csvfile:
                    writer = csv.writer(csvfile)
                    headers = [self.table.horizontalHeaderItem(i).text() for i in range(self.table.columnCount())]
                    writer.writerow(headers)
                    for row in range(self.table.rowCount()):
                        row_data = []
                        for col in range(self.table.columnCount()):
                            item = self.table.item(row, col)
                            row_data.append(item.text() if item else "")
                        writer.writerow(row_data)
                QMessageBox.information(self, "Success", f"Devices exported successfully to:\n{file_path}")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Export failed:\n{str(e)}")

    def export_selected_devices(self):
        selected_rows = set(item.row() for item in self.table.selectedItems())
        if not selected_rows:
            QMessageBox.warning(self, "Warning", "Please select devices to export.")
            return

        file_path, _ = QFileDialog.getSaveFileName(
            self, "Export Selected Devices", "selected_devices_export.csv", "CSV Files (*.csv)"
        )
        if file_path:
            try:
                with open(file_path, 'w', newline='', encoding='utf-8') as csvfile:
                    writer = csv.writer(csvfile)
                    headers = [self.table.horizontalHeaderItem(i).text() for i in range(self.table.columnCount())]
                    writer.writerow(headers)
                    for row in sorted(selected_rows):
                        row_data = []
                        for col in range(self.table.columnCount()):
                            item = self.table.item(row, col)
                            row_data.append(item.text() if item else "")
                        writer.writerow(row_data)
                QMessageBox.information(self, "Success", f"Selected devices exported to:\n{file_path}")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Export failed:\n{str(e)}")



class AgentStatusSubTab(QWidget):
    def __init__(self, data_fetcher):
        super().__init__()
        self.data_fetcher = data_fetcher
        self.agents = []
        self.heartbeat_data = {}
        self.last_update = None
        self.chart_timer = QTimer(self)
        self.chart_timer.timeout.connect(self.update_heartbeat_chart)
        self.chart_timer.start(60000)

        self.setup_ui()
        self._connect_signals()
        self.load_agents()
        self.update_heartbeat_chart()

    def _connect_signals(self):
        self.data_fetcher.agents_fetched.connect(self.update_agents_table)
        self.data_fetcher.command_result_fetched.connect(self.handle_command_result)
        self.data_fetcher.request_succeeded.connect(self.handle_generic_success)
        self.data_fetcher.error_occurred.connect(self.handle_generic_error)

        self.data_fetcher.loading_started.connect(
            lambda tag: self.progress_bar.setVisible(True) if tag in ['agents', 'remote_command_execute',
                                                                      'remove_agent'] else None)
        self.data_fetcher.loading_finished.connect(
            lambda tag: self.progress_bar.setVisible(False) if tag in ['agents', 'remote_command_execute',
                                                                       'remove_agent'] else None)

    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(15, 15, 15, 15)
        main_layout.setSpacing(15)

        toolbar = QHBoxLayout()
        toolbar.setContentsMargins(0, 0, 0, 0)
        toolbar.setSpacing(15)

        self.agent_filter = QComboBox()
        self.agent_filter.addItems(["All Agents", "Online", "Offline", "In Maintenance"])
        self.agent_filter.currentIndexChanged.connect(self.filter_agents)
        self.agent_filter.setStyleSheet("""
            QComboBox {
                padding: 6px 12px;
                border: 1px solid rgba(0, 229, 255, 0.2);
                border-radius: 6px;
                background-color: #111d30;
                color: #aeb9cc;
                font-size: 13px;
                font-weight: bold;
            }
            QComboBox::drop-down {
                border: none;
            }
            QComboBox QAbstractItemView {
                background-color: #1a263d;
                color: #00e5ff;
            }
        """)

        toolbar.addWidget(QLabel("Filter:"))
        toolbar.addWidget(self.agent_filter, 1)

        self.refresh_btn = QPushButton("Refresh")
        self.refresh_btn.setIcon(QIcon("icons/refresh.png"))
        self.refresh_btn.setIconSize(QSize(16, 16))
        self.refresh_btn.setStyleSheet("""
            QPushButton {
                padding: 6px 16px;
                border: 1px solid rgba(0, 229, 255, 0.2);
                border-radius: 6px;
                background-color: #111d30;
                color: #aeb9cc;
                font-weight: bold;
                font-size: 13px;
            }
            QPushButton:hover {
                background-color: #1a263d;
                border-color: #00e5ff;
            }
        """)
        self.refresh_btn.clicked.connect(self.load_agents)
        toolbar.addWidget(self.refresh_btn)

        self.export_btn = QPushButton("Export CSV")
        self.export_btn.setStyleSheet("""
            QPushButton {
                padding: 6px 16px;
                border: 1px solid rgba(0, 229, 255, 0.2);
                border-radius: 6px;
                background-color: #111d30;
                color: #aeb9cc;
                font-weight: bold;
                font-size: 13px;
            }
            QPushButton:hover {
                background-color: #1a263d;
                border-color: #00e5ff;
            }
        """)
        self.export_btn.clicked.connect(self.export_agents)
        toolbar.addWidget(self.export_btn)

        main_layout.addLayout(toolbar)

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Version", "Status", "Last Heartbeat", "Details"])
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Fixed)
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Fixed)
        self.table.horizontalHeader().setSectionResizeMode(2, QHeaderView.Fixed)
        self.table.horizontalHeader().setSectionResizeMode(3, QHeaderView.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(4, QHeaderView.Fixed)
        self.table.setColumnWidth(0, 60)
        self.table.setColumnWidth(1, 80)
        self.table.setColumnWidth(2, 100)
        self.table.setColumnWidth(4, 80)

        self.table.setAlternatingRowColors(True)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setShowGrid(False)
        self.table.verticalHeader().setVisible(False)
        self.table.setSortingEnabled(True)
        self.table.setContextMenuPolicy(Qt.CustomContextMenu)
        self.table.customContextMenuRequested.connect(self.show_context_menu)

        self.table.setStyleSheet("""
            QTableWidget {
                background: #0b111e;
                color: #aeb9cc;
                gridline-color: #1c273a;
                border-radius: 8px;
                border: 1px solid #1c273a;
                padding: 5px;
            }
            QHeaderView::section {
                background-color: #111d30;
                color: #00e5ff;
                padding: 10px;
                border: none;
                font-weight: bold;
                font-size: 13px;
                border-radius: 6px;
            }
            QTableWidget::item {
                padding: 10px;
                border-bottom: 1px solid #1c273a;
            }
            QTableWidget::item:selected {
                background-color: rgba(0, 229, 255, 0.1);
                color: #00e5ff;
            }
            QTableWidget::item:hover {
                background-color: #1a263d;
            }
        """)

        main_layout.addWidget(self.table)

        chart_container = QFrame()
        chart_container.setStyleSheet("""
            QFrame {
                background-color: #0b111e;
                border-radius: 12px;
                border: 1px solid rgba(0, 229, 255, 0.2);
                padding: 15px;
            }
        """)

        chart_layout = QVBoxLayout(chart_container)
        chart_layout.setContentsMargins(0, 0, 0, 0)
        chart_layout.setSpacing(5)

        chart_title = QLabel("Heartbeat Activity (Last 24 Hours)")
        chart_title.setStyleSheet("""
            QLabel {
                color: #00e5ff;
                font-weight: bold;
                font-size: 15px;
                padding: 5px;
            }
        """)
        chart_layout.addWidget(chart_title)

        self.heartbeat_chart = QChartView()
        self.heartbeat_chart.setMinimumHeight(180)
        self.heartbeat_chart.setRenderHint(QPainter.Antialiasing)
        self.heartbeat_chart.setStyleSheet("""
            QChartView {
                background: transparent;
                border: none;
            }
        """)
        chart_layout.addWidget(self.heartbeat_chart)

        main_layout.addWidget(chart_container)

        status_layout = QHBoxLayout()
        status_layout.setContentsMargins(0, 0, 0, 0)
        status_layout.setSpacing(15)

        self.online_label = QLabel("Online: 0")
        self.online_label.setStyleSheet("""
            QLabel {
                color: #2ecc71;
                font-weight: bold;
                padding: 4px 8px;
                background-color: rgba(46, 204, 113, 0.1);
                border-radius: 6px;
                font-size: 13px;
            }
        """)
        status_layout.addWidget(self.online_label)

        self.offline_label = QLabel("Offline: 0")
        self.offline_label.setStyleSheet("""
            QLabel {
                color: #e74c3c;
                font-weight: bold;
                padding: 4px 8px;
                background-color: rgba(231, 76, 60, 0.1);
                border-radius: 6px;
                font-size: 13px;
            }
        """)
        status_layout.addWidget(self.offline_label)

        self.maintenance_label = QLabel("In Maintenance: 0")
        self.maintenance_label.setStyleSheet("""
            QLabel {
                color: #f39c12;
                font-weight: bold;
                padding: 4px 8px;
                background-color: rgba(243, 156, 18, 0.1);
                border-radius: 6px;
                font-size: 13px;
            }
        """)
        status_layout.addWidget(self.maintenance_label)

        self.last_update_label = QLabel("Last Update: -")
        self.last_update_label.setStyleSheet("""
            QLabel {
                color: #8b949e;
                font-size: 12px;
                padding: 4px 8px;
            }
        """)
        status_layout.addWidget(self.last_update_label)

        main_layout.addLayout(status_layout)

        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 0)
        self.progress_bar.setVisible(False)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 1px solid #30363d;
                border-radius: 4px;
                background-color: #161b22;
                height: 8px;
                text-align: center;
            }
            QProgressBar::chunk {
                background-color: #00e5ff;
                border-radius: 2px;
            }
        """)
        main_layout.addWidget(self.progress_bar)

        self.setStyleSheet("""
            QWidget {
                background-color: transparent;
                color: #aeb9cc;
                font-family: 'Segoe UI', 'Roboto', sans-serif;
            }
        """)

    def load_agents(self):
        self.progress_bar.setVisible(True)
        self.table.setRowCount(0)
        self.data_fetcher.fetch_agents()

    def update_agents_table(self, agents):
        self.agents = agents
        self.table.setRowCount(0)

        online_count = 0
        offline_count = 0
        maintenance_count = 0

        for i, agent in enumerate(agents):
            self.table.insertRow(i)

            # 1. حقل ID: استخدام .get() وضمان أنه نص
            id_item = QTableWidgetItem(str(agent.get("id", "N/A")))
            id_item.setTextAlignment(Qt.AlignCenter)
            self.table.setItem(i, 0, id_item)

            # 2. حقل Version: استخدام .get() لتجنب KeyError
            version_item = QTableWidgetItem(agent.get("version", "N/A"))
            version_item.setTextAlignment(Qt.AlignCenter)
            self.table.setItem(i, 1, version_item)

            # 3. حقل Status: استخدام .get() مع قيمة افتراضية
            status_value = agent.get("status", "Unknown")
            status_item = QTableWidgetItem(status_value)
            status_item.setTextAlignment(Qt.AlignCenter)

            if status_value == "Online":
                status_item.setForeground(QBrush(QColor("#2ecc71")))
                status_item.setIcon(QIcon("icons/online.png"))
                online_count += 1
            elif status_value == "Offline":
                status_item.setForeground(QBrush(QColor("#e74c3c")))
                status_item.setIcon(QIcon("icons/offline.png"))
                offline_count += 1
            elif status_value == "In Maintenance":
                status_item.setForeground(QBrush(QColor("#f39c12")))
                status_item.setIcon(QIcon("icons/maintenance.png"))
                maintenance_count += 1
            else:
                status_item.setForeground(QBrush(QColor("#8b949e")))
                status_item.setIcon(QIcon("icons/unknown.png"))

            self.table.setItem(i, 2, status_item)

            # 4. حقل Last Seen / Heartbeat
            last_heartbeat = agent.get("last_heartbeat") or agent.get("last_seen")
            if last_heartbeat:
                time_str = self.format_time_ago(last_heartbeat)
                time_item = QTableWidgetItem(time_str)
                time_item.setTextAlignment(Qt.AlignCenter)
                self.table.setItem(i, 3, time_item)
            else:
                time_item = QTableWidgetItem("Not recorded")
                time_item.setForeground(QBrush(QColor("#8b949e")))
                time_item.setTextAlignment(Qt.AlignCenter)
                self.table.setItem(i, 3, time_item)

            # 5. زر التفاصيل
            details_btn = QPushButton("Details")
            details_btn.setStyleSheet("""
                QPushButton {
                    padding: 5px 10px;
                    border: 1px solid #30363d;
                    border-radius: 6px;
                    background-color: #161b22;
                    color: #58a6ff;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #21262d;
                    border-color: #58a6ff;
                }
            """)
            details_btn.clicked.connect(lambda _, a=agent: self.show_agent_details(a))
            self.table.setCellWidget(i, 4, details_btn)


        self.online_label.setText(f"Online: {online_count}")
        self.offline_label.setText(f"Offline: {offline_count}")
        self.maintenance_label.setText(f"In Maintenance: {maintenance_count}")

        self.last_update = datetime.now()
        self.last_update_label.setText(f"Last Update: {self.last_update.strftime('%H:%M:%S')}")

        self.progress_bar.setVisible(False)

    def filter_agents(self, index):
        filter_text = self.agent_filter.currentText()
        for row in range(self.table.rowCount()):
            status_item = self.table.item(row, 2)
            if not status_item:
                continue

            status = status_item.text()
            match = True

            if filter_text == "Online" and status != "Online":
                match = False
            elif filter_text == "Offline" and status != "Offline":
                match = False
            elif filter_text == "In Maintenance" and status != "In Maintenance":
                match = False

            self.table.setRowHidden(row, not match)

    def show_context_menu(self, position):
        menu = QMenu()
        menu.setStyleSheet("""
            QMenu {
                background-color: #161b22;
                border: 1px solid #30363d;
                border-radius: 8px;
                padding: 5px;
            }
            QMenu::item {
                padding: 8px 20px;
                border-radius: 6px;
                color: #c9d1d9;
            }
            QMenu::item:selected {
                background-color: #00e5ff;
                color: #0d1117;
            }
            QMenu::separator {
                height: 1px;
                background-color: #30363d;
                margin: 5px 0;
            }
        """)

        restart_icon = QIcon("icons/restart.png")
        details_icon = QIcon("icons/details.png")
        remove_icon = QIcon("icons/remove.png")
        export_icon = QIcon("icons/export.png")

        restart_agent = menu.addAction(restart_icon, "Restart Agent")
        view_details = menu.addAction(details_icon, "View Details")
        remove_agent = menu.addAction(remove_icon, "Remove Agent")
        menu.addSeparator()
        export_selected = menu.addAction(export_icon, "Export Selected")

        action = menu.exec_(self.table.viewport().mapToGlobal(position))

        if action == restart_agent:
            self.restart_selected_agent()
        elif action == view_details:
            self.show_agent_details()
        elif action == remove_agent:
            self.remove_selected_agent()
        elif action == export_selected:
            self.export_selected_agents()

    def handle_command_result(self, result: dict):
        target = result.get('target', 'Unknown Agent')
        output = result.get('output', 'No output received.')
        status = result.get('status', 'FAILED')
        command = result.get('command', 'N/A')

        self.progress_bar.setVisible(False)

        if status == 'SUCCESS':
            msg = f"Command '{command}' executed successfully on {target}."
            QMessageBox.information(self, "Command Success", msg)
            self.load_agents()
        else:
            msg = f"Command '{command}' failed on {target}!\nError Details: {output}"
            QMessageBox.critical(self, "Command Failed", msg)

    def handle_generic_success(self, tag: str):
        if tag == "remove_agent":
            QMessageBox.information(self, "Success", "Agent record removed successfully from server.")
            self.load_agents()

    def handle_generic_error(self, tag: str, message: str):
        if tag in ["remove_agent", "remote_command_execute"]:
            QMessageBox.critical(self, "Server Error", f"An error occurred during {tag}: {message}")
            self.progress_bar.setVisible(False)

    def restart_selected_agent(self):
        selected = self.table.selectedItems()
        if not selected:
            QMessageBox.warning(self, "No Selection", "Please select an agent to restart.")
            return

        row = selected[0].row()
        agent_id = self.table.item(row, 0).text()
        agent_status = self.table.item(row, 2).text()

        if agent_status != "Online":
            QMessageBox.warning(self, "Agent Offline",
                                f"Agent '{agent_id}' is {agent_status} and cannot be restarted remotely.")
            return

        confirm = QMessageBox.question(
            self, "Confirm Restart",
            f"Are you sure you want to send a restart command to agent '{agent_id}'?",
            QMessageBox.Yes | QMessageBox.No
        )

        if confirm == QMessageBox.Yes:
            self.progress_bar.setVisible(True)
            self.data_fetcher.restart_agent(agent_id)

    def show_agent_details(self, agent=None):
        if not agent:
            selected = self.table.selectedItems()
            if not selected:
                return

            row = selected[0].row()
            agent_id = self.table.item(row, 0).text()

            sys_info = self.data_fetcher.get_agent_system_info(agent_id)

            agent = {
                "id": agent_id,
                "version": self.table.item(row, 1).text(),
                "status": self.table.item(row, 2).text(),
                "last_heartbeat": self.table.item(row, 3).text(),
                "system_info": sys_info
            }

        details_dialog = QDialog(self)
        details_dialog.setWindowTitle(f"Agent Details - {agent['id']}")
        details_dialog.setMinimumSize(600, 500)
        details_dialog.setStyleSheet("""
            QDialog {
                background-color: #161b22;
                color: #c9d1d9;
            }
        """)

        layout = QVBoxLayout(details_dialog)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        title = QLabel(f"🖥️ {agent['id']} - {agent['status']}")
        title.setStyleSheet("""
            QLabel {
                color: #58a6ff;
                font-size: 18px;
                font-weight: bold;
                margin-bottom: 10px;
            }
        """)
        layout.addWidget(title)

        separator = QFrame()
        separator.setFrameShape(QFrame.HLine)
        separator.setFrameShadow(QFrame.Sunken)
        separator.setStyleSheet("QFrame { border: 1px solid #30363d; margin: 5px 0; }")
        layout.addWidget(separator)

        basic_info = QGroupBox("Basic Information")
        basic_info.setStyleSheet("""
            QGroupBox {
                border: 1px solid #30363d;
                border-radius: 8px;
                margin-top: 1ex;
                font-weight: bold;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
                color: #58a6ff;
            }
        """)

        basic_layout = QFormLayout(basic_info)
        basic_layout.setContentsMargins(15, 15, 15, 15)
        basic_layout.setSpacing(10)

        basic_layout.addRow("ID:", QLabel(agent['id']))
        basic_layout.addRow("Version:", QLabel(agent['version']))
        basic_layout.addRow("Status:", QLabel(agent['status']))

        if "last_heartbeat" in agent and agent["last_heartbeat"]:
            last_heartbeat = self.format_time_ago(agent["last_heartbeat"])
        else:
            last_heartbeat = "Not recorded"
        basic_layout.addRow("Last Heartbeat:", QLabel(last_heartbeat))

        layout.addWidget(basic_info)

        system_info_group = QGroupBox("System Information")
        system_info_group.setStyleSheet("""
            QGroupBox {
                border: 1px solid #30363d;
                border-radius: 8px;
                margin-top: 1ex;
                font-weight: bold;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
                color: #58a6ff;
            }
        """)

        system_layout = QFormLayout(system_info_group)
        system_layout.setContentsMargins(15, 15, 15, 15)
        system_layout.setSpacing(10)

        sys_info = agent.get("system_info", {})
        system_layout.addRow("OS:", QLabel(sys_info.get("os", "Not available")))
        system_layout.addRow("CPU:", QLabel(sys_info.get("cpu", "Not available")))
        system_layout.addRow("Memory:", QLabel(sys_info.get("memory", "Not available")))
        system_layout.addRow("Storage:", QLabel(sys_info.get("disk", "Not available")))
        system_layout.addRow("Uptime:", QLabel(sys_info.get("uptime", "Not available")))
        system_layout.addRow("Last Update:", QLabel(sys_info.get("last_update", "Not available")))

        layout.addWidget(system_info_group)

        chart_container = QFrame()
        chart_container.setStyleSheet("""
            QFrame {
                border: 1px solid #30363d;
                border-radius: 8px;
                padding: 10px;
            }
        """)

        chart_layout = QVBoxLayout(chart_container)
        chart_layout.setContentsMargins(0, 0, 0, 0)
        chart_layout.setSpacing(5)

        chart_title = QLabel("Heartbeat Activity (Last 24 Hours)")
        chart_title.setStyleSheet("""
            QLabel {
                color: #58a6ff;
                font-weight: bold;
                font-size: 14px;
                padding: 5px;
            }
        """)
        chart_layout.addWidget(chart_title)

        chart_view = QChartView()
        chart_view.setMinimumHeight(150)
        chart_view.setRenderHint(QPainter.Antialiasing)
        chart_view.setStyleSheet("""
            QChartView {
                background: transparent;
                border: none;
            }
        """)

        chart = QChart()
        chart.setTitle("")
        chart.setTitleBrush(QColor("#00e5ff"))
        chart.setAnimationOptions(QChart.SeriesAnimations)
        chart.setBackgroundBrush(QColor("#161b22"))
        chart.legend().setVisible(False)

        series = QLineSeries()
        series.setName("Heartbeats")
        series.setColor(QColor("#40c4ff"))
        series.setPen(QPen(QColor("#40c4ff"), 2.5, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))

        now = QDateTime.currentDateTime()
        for i in range(24):
            timestamp = now.addSecs(-i * 3600)
            value = random.randint(0, 10)
            series.append(timestamp.toMSecsSinceEpoch(), value)

        chart.addSeries(series)

        axis_x = QDateTimeAxis()
        axis_x.setFormat("HH:mm")
        axis_x.setTitleText("Time")
        chart.addAxis(axis_x, Qt.AlignBottom)
        series.attachAxis(axis_x)

        axis_y = QValueAxis()
        axis_y.setRange(0, 10)
        axis_y.setTitleText("Heartbeats")
        chart.addAxis(axis_y, Qt.AlignLeft)
        series.attachAxis(axis_y)

        chart_view.setChart(chart)
        chart_layout.addWidget(chart_view)

        layout.addWidget(chart_container)

        close_btn = QPushButton("Close")
        close_btn.setStyleSheet("""
            QPushButton {
                padding: 8px 16px;
                border: 1px solid #30363d;
                border-radius: 6px;
                background-color: #161b22;
                color: #58a6ff;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #21262d;
                border-color: #58a6ff;
            }
        """)
        close_btn.clicked.connect(details_dialog.accept)
        layout.addWidget(close_btn, 0, Qt.AlignRight)

        details_dialog.exec_()

    def remove_selected_agent(self):
        selected = self.table.selectedItems()
        if not selected:
            QMessageBox.warning(self, "No Selection", "Please select an agent to remove.")
            return

        row = selected[0].row()
        agent_id = self.table.item(row, 0).text()
        agent_name = self.table.item(row, 1).text()

        confirm = QMessageBox.question(
            self, "Confirm Removal",
            f"⚠️ This will permanently remove agent {agent_id} ({agent_name}).\nAre you sure?",
            QMessageBox.Yes | QMessageBox.No
        )

        if confirm == QMessageBox.Yes:
            self.progress_bar.setVisible(True)
            self.data_fetcher.remove_agent(agent_id)

    def export_agents(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save Agents", "", "CSV Files (*.csv)"
        )
        if file_path:
            try:
                with open(file_path, 'w', newline='', encoding='utf-8') as csvfile:
                    writer = csv.writer(csvfile)
                    headers = [self.table.horizontalHeaderItem(i).text() for i in range(self.table.columnCount() - 1)]
                    writer.writerow(headers)

                    for row in range(self.table.rowCount()):
                        row_data = []
                        for col in range(self.table.columnCount() - 1):
                            item = self.table.item(row, col)
                            if item:
                                row_data.append(item.text())
                            else:
                                row_data.append("")
                        writer.writerow(row_data)
                QMessageBox.information(self, "Export Successful", f"Agents exported to:\n{file_path}")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Export failed:\n{str(e)}")

    def export_selected_agents(self):
        selected_rows = set(item.row() for item in self.table.selectedItems())
        if not selected_rows:
            QMessageBox.warning(self, "No Selection", "Please select agents to export.")
            return

        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save Selected Agents", "", "CSV Files (*.csv)"
        )
        if file_path:
            try:
                with open(file_path, 'w', newline='', encoding='utf-8') as csvfile:
                    writer = csv.writer(csvfile)
                    headers = [self.table.horizontalHeaderItem(i).text() for i in range(self.table.columnCount() - 1)]
                    writer.writerow(headers)

                    for row in sorted(selected_rows):
                        row_data = []
                        for col in range(self.table.columnCount() - 1):
                            item = self.table.item(row, col)
                            if item:
                                row_data.append(item.text())
                            else:
                                row_data.append("")
                        writer.writerow(row_data)
                QMessageBox.information(self, "Export Successful", f"Selected agents exported to:\n{file_path}")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Export failed:\n{str(e)}")

    def format_time_ago(self, timestamp):
        try:
            if isinstance(timestamp, str):
                if "T" in timestamp:
                    timestamp = timestamp.replace('T', ' ').split('.')[0]
                dt_format = "%Y-%m-%d %H:%M:%S"
                timestamp_dt = datetime.strptime(timestamp, dt_format)
            else:
                timestamp_dt = timestamp

            now = datetime.now()
            diff = now - timestamp_dt

            if diff.days > 0:
                return f"{diff.days} days ago"
            elif diff.seconds > 3600:
                hours = diff.seconds // 3600
                return f"{hours} hours ago"
            elif diff.seconds > 60:
                minutes = diff.seconds // 60
                return f"{minutes} minutes ago"
            else:
                return "just now"
        except:
            return timestamp

    def update_heartbeat_chart(self):
        chart = QChart()
        chart.setTitle("Heartbeat Activity (Last 24 Hours)")
        chart.setTitleBrush(QColor("#00e5ff"))
        chart.setAnimationOptions(QChart.SeriesAnimations)
        chart.setBackgroundBrush(QColor("#161b22"))
        chart.legend().setVisible(False)

        series = QLineSeries()
        series.setName("Heartbeats")
        series.setColor(QColor("#40c4ff"))
        series.setPen(QPen(QColor("#40c4ff"), 2.5, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))

        now = QDateTime.currentDateTime()
        for i in range(24):
            timestamp = now.addSecs(-i * 3600)
            value = random.randint(0, 10)
            series.append(timestamp.toMSecsSinceEpoch(), value)

        chart.addSeries(series)

        axis_x = QDateTimeAxis()
        axis_x.setFormat("HH:mm")
        axis_x.setTitleText("Time")
        chart.addAxis(axis_x, Qt.AlignBottom)
        series.attachAxis(axis_x)

        axis_y = QValueAxis()
        axis_y.setRange(0, 10)
        axis_y.setTitleText("Heartbeats")
        chart.addAxis(axis_y, Qt.AlignLeft)
        series.attachAxis(axis_y)

        self.heartbeat_chart.setChart(chart)
        self.heartbeat_chart.setRenderHint(QPainter.Antialiasing)

class PolicySyntaxHighlighter(QSyntaxHighlighter):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.rules = []
        self.setup_rules()

    def setup_rules(self):
        # تنسيقات للألوان
        keyword_format = QTextCharFormat()
        keyword_format.setForeground(QColor("#569cd6"))
        keyword_format.setFontWeight(QFont.Bold)

        string_format = QTextCharFormat()
        string_format.setForeground(QColor("#ce9178"))

        comment_format = QTextCharFormat()
        comment_format.setForeground(QColor("#6a9955"))
        comment_format.setFontItalic(True)

        number_format = QTextCharFormat()
        number_format.setForeground(QColor("#b5cea8"))

        # قواعد التمييز
        keywords = ["name", "condition", "action", "severity", "description", "src_ip",
                    "dst_ip", "packet_count", "payload", "target_devices", "groups"]
        for keyword in keywords:
            self.add_rule(QRegExp(r"\b" + keyword + r"\b"), keyword_format)

        self.add_rule(QRegExp(r"'.*'"), string_format)
        self.add_rule(QRegExp(r"\".*\""), string_format)
        self.add_rule(QRegExp(r"\b\d+\b"), number_format)
        self.add_rule(QRegExp(r"#.*"), comment_format)

    def add_rule(self, pattern, format):
        self.rules.append((pattern, format))

    def highlightBlock(self, text):
        for pattern, format in self.rules:
            expression = QRegExp(pattern)
            index = expression.indexIn(text)
            while index >= 0:
                length = expression.matchedLength()
                self.setFormat(index, length, format)
                index = expression.indexIn(text, index + length)


class PoliciesSubTab(QWidget):
    def __init__(self, data_fetcher):
        super().__init__()
        self.data_fetcher = data_fetcher
        self.selected_devices = []
        self.current_policy = ""

        # إعداد الواجهة
        self.setup_ui()
        self.load_sample_policy()

    def setup_ui(self):
        """إعداد واجهة المستخدم"""
        # التخطيط الرئيسي
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(15, 15, 15, 15)
        main_layout.setSpacing(15)

        # شريط الأدوات العلوي
        toolbar = QHBoxLayout()
        toolbar.setSpacing(15)

        # نوع السياسة
        self.policy_type = QComboBox()
        self.policy_type.addItems(["Security Policy", "Monitoring Policy", "Alert Policy", "Custom"])
        self.policy_type.setStyleSheet(self._get_combobox_style())
        toolbar.addWidget(QLabel("Policy Type:"))
        toolbar.addWidget(self.policy_type, 1)

        # إصدار السياسة
        self.version_combo = QComboBox()
        self.version_combo.addItems(["v1.0", "v1.1", "v2.0", "Latest"])
        self.version_combo.setStyleSheet(self._get_combobox_style())
        toolbar.addWidget(QLabel("Version:"))
        toolbar.addWidget(self.version_combo, 1)

        # أزرار التحكم
        self.save_btn = self._create_button("Save Policy", "icons/save.png", self.save_policy)
        self.load_btn = self._create_button("Load Policy", "icons/load.png", self.load_policy)
        self.test_btn = self._create_button("Test Policy", "icons/test.png", self.test_policy)
        self.export_btn = self._create_button("Export Policy", "icons/export.png", self.export_policy)
        self.import_btn = self._create_button("Import Policy", "icons/import.png", self.import_policy)

        toolbar.addWidget(self.save_btn)
        toolbar.addWidget(self.load_btn)
        toolbar.addWidget(self.test_btn)
        toolbar.addWidget(self.export_btn)
        toolbar.addWidget(self.import_btn)

        main_layout.addLayout(toolbar)

        # محرر السياسة
        self.policy_editor = QTextEdit()
        self.policy_editor.setPlaceholderText(
            "Define monitoring policies here...\n\nExample:\n- name: 'High Traffic Alert'\n  condition: 'packet_count > 1000'\n  action: 'send_alert'\n  severity: 5\n  target_devices: [device1, device2]"
        )
        self.policy_editor.setFont(QFont("Consolas", 11))
        self.policy_editor.setStyleSheet(self._get_text_edit_style())

        # تمييز قواعد اللغة
        self.highlighter = PolicySyntaxHighlighter(self.policy_editor.document())
        main_layout.addWidget(self.policy_editor, 1)

        # حالة التحقق من صحة السياسة
        self.validation_status = QLabel("Policy is valid")
        self.validation_status.setStyleSheet("color: #2ecc71; padding: 4px;")
        main_layout.addWidget(self.validation_status)

        # تقسيم الشاشة إلى أقسام
        splitter = QSplitter(Qt.Horizontal)
        splitter.setHandleWidth(2)
        splitter.setStyleSheet("QSplitter::handle { background-color: #30363d; }")

        # الجزء الأيسر: إدارة الأجهزة
        devices_panel = self._create_devices_panel()
        splitter.addWidget(devices_panel)

        # الجزء الأيمن: نتائج الاختبار والسياسات المطبقة
        results_panel = self._create_results_panel()
        splitter.addWidget(results_panel)

        splitter.setSizes([int(self.width() * 0.3), int(self.width() * 0.7)])
        main_layout.addWidget(splitter)

        # التصميم العام
        self.setStyleSheet(self._get_main_style())

    def _create_button(self, text, icon_path, callback):
        """إنشاء زر مخصص"""
        btn = QPushButton(text)
        if os.path.exists(icon_path):
            btn.setIcon(QIcon(icon_path))
            btn.setIconSize(QSize(16, 16))
        btn.setStyleSheet(self._get_button_style())
        btn.clicked.connect(callback)
        return btn

    def _create_devices_panel(self):
        """إنشاء جزء إدارة الأجهزة"""
        devices_panel = QWidget()
        devices_layout = QVBoxLayout(devices_panel)
        devices_layout.setContentsMargins(10, 10, 10, 10)
        devices_layout.setSpacing(10)

        # عنوان الأجهزة
        devices_title = QLabel("Device Management")
        devices_title.setStyleSheet("font-size: 16px; font-weight: bold; color: #58a6ff; padding: 5px;")
        devices_layout.addWidget(devices_title)

        # شريط بحث الأجهزة
        self.device_search = QLineEdit()
        self.device_search.setPlaceholderText("Search devices by name, IP, or group...")
        self.device_search.setStyleSheet("""
            QLineEdit {
                padding: 8px 12px;
                border: 1px solid rgba(0, 229, 255, 0.2);
                border-radius: 6px;
                background-color: #111d30;
                color: #aeb9cc;
                font-size: 13px;
            }
            QLineEdit:focus {
                border: 1px solid #00e5ff;
                background-color: #1a263d;
            }
        """)
        self.device_search.textChanged.connect(self.filter_devices)
        devices_layout.addWidget(self.device_search)

        # شجرة الأجهزة
        self.device_tree = QTreeWidget()
        self.device_tree.setHeaderLabels(["Device", "IP Address", "Status", "Group"])
        self.device_tree.header().setSectionResizeMode(0, QHeaderView.Stretch)
        self.device_tree.header().setSectionResizeMode(1, QHeaderView.Stretch)
        self.device_tree.header().setSectionResizeMode(2, QHeaderView.ResizeToContents)
        self.device_tree.header().setSectionResizeMode(3, QHeaderView.ResizeToContents)
        self.device_tree.setStyleSheet(self._get_tree_style())
        self.device_tree.setSelectionMode(QTreeWidget.ExtendedSelection)
        self.device_tree.itemSelectionChanged.connect(self.update_selected_devices)
        devices_layout.addWidget(self.device_tree, 1)

        # أزرار إدارة المجموعات
        group_buttons = QHBoxLayout()
        group_buttons.setSpacing(10)

        self.create_group_btn = self._create_button("Create Group", "icons/group.png", self.create_device_group)
        self.add_to_group_btn = self._create_button("Add to Group", "icons/add.png", self.add_to_group)
        self.remove_from_group_btn = self._create_button("Remove from Group", "icons/remove.png",
                                                         self.remove_from_group)

        group_buttons.addWidget(self.create_group_btn)
        group_buttons.addWidget(self.add_to_group_btn)
        group_buttons.addWidget(self.remove_from_group_btn)
        devices_layout.addLayout(group_buttons)

        return devices_panel

    def _create_results_panel(self):
        """إنشاء جزء النتائج"""
        results_panel = QWidget()
        results_layout = QVBoxLayout(results_panel)
        results_layout.setContentsMargins(10, 10, 10, 10)
        results_layout.setSpacing(10)

        # منطقة نتائج الاختبار
        test_results_group = QGroupBox("Test Results")
        test_results_group.setStyleSheet(self._get_group_style())
        test_results_layout = QVBoxLayout(test_results_group)
        test_results_layout.setContentsMargins(10, 10, 10, 10)

        self.test_results = QTextEdit()
        self.test_results.setReadOnly(True)
        self.test_results.setStyleSheet(self._get_text_edit_style())
        test_results_layout.addWidget(self.test_results)
        results_layout.addWidget(test_results_group)

        # منطقة السياسات المطبقة
        applied_policies_group = QGroupBox("Applied Policies")
        applied_policies_group.setStyleSheet(self._get_group_style())
        applied_policies_layout = QVBoxLayout(applied_policies_group)
        applied_policies_layout.setContentsMargins(10, 10, 10, 10)

        self.applied_policies_list = QListWidget()
        self.applied_policies_list.setStyleSheet(self._get_list_style())
        applied_policies_layout.addWidget(self.applied_policies_list)
        results_layout.addWidget(applied_policies_group)

        return results_panel

    def _get_combobox_style(self):
        """نمط القوائم المنسدلة"""
        return """
            QComboBox {
                padding: 6px 12px;
                border: 1px solid rgba(0, 229, 255, 0.2);
                border-radius: 6px;
                background-color: #111d30;
                color: #aeb9cc;
                font-size: 13px;
                font-weight: bold;
            }
            QComboBox::drop-down {
                border: none;
            }
            QComboBox QAbstractItemView {
                background-color: #1a263d;
                color: #00e5ff;
            }
        """

    def _get_button_style(self):
        """نمط الأزرار"""
        return """
            QPushButton {
                padding: 6px 16px;
                border: 1px solid rgba(0, 229, 255, 0.2);
                border-radius: 6px;
                background-color: #111d30;
                color: #aeb9cc;
                font-weight: bold;
                font-size: 13px;
            }
            QPushButton:hover {
                background-color: #1a263d;
                border-color: #00e5ff;
            }
        """

    def _get_text_edit_style(self):
        """نمط محرر النص"""
        return """
            QTextEdit {
                background: #0b111e;
                color: #aeb9cc;
                border: 1px solid rgba(0, 229, 255, 0.2);
                border-radius: 8px;
                padding: 8px;
            }
        """

    def _get_tree_style(self):
        """نمط شجرة الأجهزة"""
        return """
            QTreeWidget {
                background: #0b111e;
                color: #aeb9cc;
                border: 1px solid rgba(0, 229, 255, 0.2);
                border-radius: 8px;
                padding: 5px;
            }
            QTreeWidget::item {
                padding: 8px;
                border-bottom: 1px solid #1c273a;
            }
            QTreeWidget::item:selected {
                background-color: rgba(0, 229, 255, 0.1);
                color: #00e5ff;
            }
            QTreeWidget::item:hover {
                background-color: #1a263d;
            }
            QHeaderView::section {
                background-color: #111d30;
                color: #00e5ff;
                padding: 10px;
                border: none;
                font-weight: bold;
                font-size: 13px;
                border-radius: 6px;
            }
        """

    def _get_group_style(self):
        """نمط مجموعات البيانات"""
        return """
            QGroupBox {
                border: 1px solid rgba(0, 229, 255, 0.2);
                border-radius: 8px;
                margin-top: 2ex;
                font-weight: bold;
                color: #00e5ff;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
                color: #00e5ff;
            }
        """

    def _get_list_style(self):
        """نمط قائمة العناصر"""
        return """
            QListWidget {
                background: #0b111e;
                color: #aeb9cc;
                border: 1px solid rgba(0, 229, 255, 0.2);
                border-radius: 6px;
                padding: 5px;
            }
            QListWidget::item {
                padding: 5px;
                border-bottom: 1px solid #1c273a;
            }
            QListWidget::item:hover {
                background: #1a263d;
            }
        """

    def _get_main_style(self):
        """النمط الرئيسي للواجهة"""
        return """
            QWidget {
                background-color: transparent;
                color: #aeb9cc;
                font-family: 'Segoe UI', 'Roboto', sans-serif;
            }
        """

    # ---------------------- دوال إدارة الأجهزة ----------------------
    def load_devices(self):
        """تحميل الأجهزة من قاعدة البيانات"""
        try:
            devices = self.data_fetcher.get_all_devices()
            self.device_tree.clear()

            # إضافة أعمدة الشجرة
            self.device_tree.setHeaderLabels(["Device", "IP Address", "Status", "Group"])

            for device in devices:
                item = QTreeWidgetItem([
                    device.get('name', 'Unknown Device'),
                    device.get('ip', 'N/A'),
                    device.get('status', 'Unknown'),
                    device.get('group', 'No Group')
                ])

                # تعيين الألوان بناءً على الحالة
                if device.get('status') == "Online":
                    item.setForeground(2, QBrush(QColor("#2ecc71")))
                elif device.get('status') == "Offline":
                    item.setForeground(2, QBrush(QColor("#e74c3c")))
                elif device.get('status') == "In Maintenance":
                    item.setForeground(2, QBrush(QColor("#f39c12")))

                self.device_tree.addTopLevelItem(item)

            # تحديث العداد
            online_count = sum(1 for d in devices if d.get('status') == "Online")
            offline_count = sum(1 for d in devices if d.get('status') == "Offline")
            self.validation_status.setText(
                f"Devices: {len(devices)} | Online: {online_count} | Offline: {offline_count}")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load devices: {str(e)}")

    def filter_devices(self, text):
        """تصفية الأجهزة بناءً على نص البحث"""
        text = text.lower().strip()
        if not text:
            for i in range(self.device_tree.topLevelItemCount()):
                self.device_tree.topLevelItem(i).setHidden(False)
            return

        for i in range(self.device_tree.topLevelItemCount()):
            item = self.device_tree.topLevelItem(i)
            hidden = True

            for col in range(self.device_tree.columnCount()):
                text_item = item.text(col).lower()
                if text in text_item:
                    hidden = False
                    break

            item.setHidden(hidden)

    def update_selected_devices(self):
        """تحديث قائمة الأجهزة المحددة"""
        self.selected_devices = []
        for item in self.device_tree.selectedItems():
            if item.parent() is None:  # تجنب العناصر الفرعية
                device_name = item.text(0)
                device_ip = item.text(1)
                self.selected_devices.append({
                    'name': device_name,
                    'ip': device_ip,
                    'status': item.text(2)
                })

        # تحديث قائمة الأجهزة المستهدفة في محرر السياسة
        if self.selected_devices:
            device_names = [d['name'] for d in self.selected_devices]
            policy_text = self.policy_editor.toPlainText()
            if "target_devices:" not in policy_text:
                self.policy_editor.setPlainText(
                    policy_text + f"\ntarget_devices: {device_names}"
                )
            else:
                # تحديث قائمة الأجهزة المستهدفة
                lines = policy_text.split('\n')
                new_lines = []
                in_target = False
                for line in lines:
                    if "target_devices:" in line:
                        in_target = True
                        new_lines.append(f"  target_devices: {device_names}")
                    elif in_target and line.strip().startswith('-'):
                        continue
                    elif in_target and line.strip() == "":
                        in_target = False
                    else:
                        new_lines.append(line)
                self.policy_editor.setPlainText('\n'.join(new_lines))

    def create_device_group(self):
        """إنشاء مجموعة أجهزة جديدة"""
        group_name, ok = QInputDialog.getText(
            self, "Create Group", "Enter group name:",
            QLineEdit.Normal, "New Group"
        )
        if ok and group_name:
            # إضافة المجموعة إلى قاعدة البيانات
            self.data_fetcher.create_device_group(group_name)
            # تحديث الشجرة
            self.load_devices()
            QMessageBox.information(self, "Success", f"Group '{group_name}' created successfully.")

    def add_to_group(self):
        """إضافة الأجهزة المحددة إلى مجموعة"""
        if not self.selected_devices:
            QMessageBox.warning(self, "No Selection", "Please select devices to add to a group.")
            return

        groups = self.data_fetcher.get_all_groups()
        if not groups:
            QMessageBox.warning(self, "No Groups", "No groups available. Please create a group first.")
            return

        group_name, ok = QInputDialog.getItem(
            self, "Add to Group", "Select group:", groups, 0, False
        )
        if ok and group_name:
            device_names = [d['name'] for d in self.selected_devices]
            self.data_fetcher.add_devices_to_group(group_name, device_names)
            self.load_devices()
            QMessageBox.information(self, "Success", f"Added {len(device_names)} devices to group '{group_name}'.")

    def remove_from_group(self):
        """إزالة الأجهزة المحددة من المجموعة"""
        if not self.selected_devices:
            QMessageBox.warning(self, "No Selection", "Please select devices to remove from group.")
            return

        # افترض أن كل جهاز في مجموعة واحدة
        # هنا يمكننا إضافة منطق أكثر تعقيدًا
        group_name = self.selected_devices[0]['group']
        if group_name == "No Group":
            QMessageBox.warning(self, "No Group", "Selected devices are not in any group.")
            return

        device_names = [d['name'] for d in self.selected_devices]
        self.data_fetcher.remove_devices_from_group(group_name, device_names)
        self.load_devices()
        QMessageBox.information(self, "Success", f"Removed {len(device_names)} devices from group '{group_name}'.")

    # ---------------------- دوال إدارة السياسات ----------------------
    def load_sample_policy(self):
        """تحميل سياسة عينة"""
        sample_policy = """- name: 'High Traffic Alert'
  condition: 'packet_count > 1000'
  action: 'send_alert'
  severity: 5
  description: 'Alert when traffic exceeds 1000 packets per second'
  target_devices: ['device1', 'device2']

- name: 'Suspicious IP Alert'
  condition: 'src_ip in [192.168.1.100, 10.0.0.5]'
  action: 'block_ip'
  severity: 3
  description: 'Block traffic from suspicious IPs'
  target_devices: ['group1']"""

        self.policy_editor.setPlainText(sample_policy)
        self.validate_and_update_status(sample_policy)

    def save_policy(self):
        """حفظ السياسة"""
        policy_text = self.policy_editor.toPlainText()
        if not policy_text.strip():
            QMessageBox.warning(self, "Empty Policy", "Cannot save empty policy.")
            return

        if not self.validate_policy(policy_text):
            self.validation_status.setText("Policy is invalid")
            self.validation_status.setStyleSheet("color: #e74c3c; padding: 4px;")
            return

        # حفظ السياسة مع backend
        self.data_fetcher.save_policy(policy_text)
        QMessageBox.information(self, "Policy Saved", "Policy has been saved successfully.")
        self.validation_status.setText("Policy is valid")
        self.validation_status.setStyleSheet("color: #2ecc71; padding: 4px;")

    def load_policy(self):
        """تحميل السياسة من ملف"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Load Policy", "", "YAML Files (*.yaml *.yml);;JSON Files (*.json);;All Files (*)"
        )
        if file_path:
            try:
                with open(file_path, 'r') as f:
                    policy_text = f.read()
                self.policy_editor.setPlainText(policy_text)
                self.validate_and_update_status(policy_text)
            except Exception as e:
                QMessageBox.critical(self, "Error Loading Policy", f"Failed to load policy: {str(e)}")

    def test_policy(self):
        """اختبار السياسة"""
        policy_text = self.policy_editor.toPlainText()
        if not policy_text.strip():
            QMessageBox.warning(self, "Empty Policy", "Cannot test empty policy.")
            return

        if not self.validate_policy(policy_text):
            self.validation_status.setText("Policy is invalid")
            self.validation_status.setStyleSheet("color: #e74c3c; padding: 4px;")
            self.test_results.setPlainText("Policy validation failed. Please fix errors before testing.")
            return

        # اختبار السياسة مع backend
        test_results = self.data_fetcher.test_policy(policy_text)
        self.test_results.setPlainText(test_results)
        self.validation_status.setText("Policy validated and tested successfully")
        self.validation_status.setStyleSheet("color: #2ecc71; padding: 4px;")

    def export_policy(self):
        """تصدير السياسة إلى ملف"""
        policy_text = self.policy_editor.toPlainText()
        if not policy_text.strip():
            QMessageBox.warning(self, "Empty Policy", "Cannot export empty policy.")
            return

        file_path, _ = QFileDialog.getSaveFileName(
            self, "Export Policy", "", "YAML Files (*.yaml);;JSON Files (*.json);;All Files (*)"
        )
        if file_path:
            try:
                with open(file_path, 'w') as f:
                    f.write(policy_text)
                QMessageBox.information(self, "Export Successful", f"Policy exported to {file_path}")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Export failed: {str(e)}")

    def import_policy(self):
        """استيراد السياسة من ملف"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Import Policy", "", "YAML Files (*.yaml *.yml);;JSON Files (*.json);;All Files (*)"
        )
        if file_path:
            try:
                with open(file_path, 'r') as f:
                    policy_text = f.read()
                self.policy_editor.setPlainText(policy_text)
                self.validate_and_update_status(policy_text)
            except Exception as e:
                QMessageBox.critical(self, "Error Importing Policy", f"Failed to import policy: {str(e)}")

    def validate_policy(self, policy_text):
        """التحقق من صحة السياسة"""
        # في التطبيق الحقيقي، سنستخدم مُحلل YAML/JSON أكثر دقة
        if "name:" not in policy_text or "condition:" not in policy_text or "action:" not in policy_text:
            return False

        # التحقق من البنية الأساسية
        lines = policy_text.split('\n')
        for line in lines:
            if line.strip() and not line.strip().startswith('#') and not line.strip().startswith('-'):
                if ':' not in line:
                    return False
        return True

    def validate_and_update_status(self, policy_text):
        """التحقق من صحة السياسة وتحديث الحالة"""
        if self.validate_policy(policy_text):
            self.validation_status.setText("Policy is valid")
            self.validation_status.setStyleSheet("color: #2ecc71; padding: 4px;")
        else:
            self.validation_status.setText("Policy is invalid")
            self.validation_status.setStyleSheet("color: #e74c3c; padding: 4px;")

    def apply_policy_to_devices(self):
        """تطبيق السياسة على الأجهزة المحددة"""
        policy_text = self.policy_editor.toPlainText()
        if not policy_text.strip():
            QMessageBox.warning(self, "Empty Policy", "Cannot apply empty policy.")
            return

        if not self.validate_policy(policy_text):
            self.validation_status.setText("Policy is invalid")
            self.validation_status.setStyleSheet("color: #e74c3c; padding: 4px;")
            return

        if not self.selected_devices:
            QMessageBox.warning(self, "No Devices Selected", "Please select devices to apply the policy to.")
            return

        # تطبيق السياسة على الأجهزة المحددة
        device_names = [d['name'] for d in self.selected_devices]
        result = self.data_fetcher.apply_policy_to_devices(policy_text, device_names)

        if result["success"]:
            self.validation_status.setText("Policy applied successfully")
            self.validation_status.setStyleSheet("color: #2ecc71; padding: 4px;")
            QMessageBox.information(self, "Success", f"Policy applied to {len(device_names)} devices.")

            # تحديث قائمة السياسات المطبقة
            self.load_applied_policies()
        else:
            self.validation_status.setText(f"Failed to apply policy: {result['error']}")
            self.validation_status.setStyleSheet("color: #e74c3c; padding: 4px;")
            QMessageBox.critical(self, "Error", f"Failed to apply policy: {result['error']}")

    def load_applied_policies(self):
        """تحميل السياسات المطبقة على الأجهزة"""
        try:
            applied_policies = self.data_fetcher.get_applied_policies()
            self.applied_policies_list.clear()

            for policy in applied_policies:
                item_text = f"{policy['name']} - {policy['device_count']} devices"
                self.applied_policies_list.addItem(item_text)

            if not applied_policies:
                self.applied_policies_list.addItem("No policies applied yet")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load applied policies: {str(e)}")

class RemoteControlSubTab(QWidget):
    def __init__(self, data_fetcher):
        super().__init__()
        self.data_fetcher = data_fetcher
        self.command_history = []
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        # Toolbar
        toolbar = QHBoxLayout()
        self.target_combo = QComboBox()
        self.target_combo.addItems(["All Devices", "Server-01", "Workstation-01", "Printer-01"])
        self.target_combo.setStyleSheet(self._get_combo_style())
        toolbar.addWidget(QLabel("Target:"))
        toolbar.addWidget(self.target_combo, 1)

        self.command_type = QComboBox()
        self.command_type.addItems(["System Command", "Custom Command", "Script Execution", "Remote Shell"])
        self.command_type.setStyleSheet(self._get_combo_style())
        toolbar.addWidget(QLabel("Command Type:"))
        toolbar.addWidget(self.command_type, 1)

        self.send_btn = QPushButton("Send Command")
        self.send_btn.setStyleSheet(self._get_btn_style())
        self.send_btn.clicked.connect(self.send_command)
        toolbar.addWidget(self.send_btn)

        self.history_btn = QPushButton("Command History")
        self.history_btn.setStyleSheet(self._get_btn_style())
        self.history_btn.clicked.connect(self.show_history)
        toolbar.addWidget(self.history_btn)

        layout.addLayout(toolbar)

        # Command input with history
        command_group = QGroupBox("Command Input")
        command_group.setStyleSheet(self._get_groupbox_style())
        command_layout = QVBoxLayout(command_group)

        self.command_input = QComboBox()
        self.command_input.setEditable(True)
        self.command_input.addItems([
            "systeminfo",
            "netstat -ano",
            "tasklist",
            "ipconfig /all",
            "ping 8.8.8.8",
            "whoami"
        ])
        self.command_input.setStyleSheet(self._get_combo_style())
        self.command_input.setCurrentIndex(0)
        command_layout.addWidget(self.command_input)

        layout.addWidget(command_group)

        # Output area with color coding
        output_group = QGroupBox("Command Output")
        output_group.setStyleSheet(self._get_groupbox_style())
        output_layout = QVBoxLayout(output_group)

        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)
        self.output_text.setStyleSheet("""
            QTextEdit {
                background: #0b111e;
                color: #aeb9cc;
                border: 1px solid rgba(0, 229, 255, 0.2);
                border-radius: 6px;
                padding: 10px;
                font-family: Consolas, monospace;
                font-size: 13px;
            }
        """)
        output_layout.addWidget(self.output_text)

        layout.addWidget(output_group)

        # Status bar
        self.status_bar = QLabel("Ready to send command")
        self.status_bar.setStyleSheet("color: #4fc3f7; font-weight: bold; padding: 4px;")
        layout.addWidget(self.status_bar)

        # Add sample output
        self.output_text.setPlainText(
            ">> systeminfo\nOS Name:                   Microsoft Windows 10 Pro\nOS Version:                10.0.19045 N/A Build 19045\nOS Manufacturer:           Microsoft Corporation\nOS Configuration:          Standalone Workstation\nOS Build Type:             Multiprocessor Free\nRegistered Owner:          John Doe\nRegistered Organization:   Example Corp\nProduct ID:                00330-80000-00000-AA466\nOriginal Install Date:     9/15/2023, 10:32:14 AM\nSystem Boot Time:          10/5/2023, 8:15:23 AM\nSystem Manufacturer:       Dell Inc.\nSystem Model:              Latitude 7490\nSystem Type:               x64-based PC\nProcessor(s):              1 Processor(s) Installed.\n                           [01]: Intel64 Family 6 Model 142 Stepping 10 GenuineIntel ~2900 Mhz\nBIOS Version:              Dell Inc. 1.12.0, 5/15/2023\nWindows Directory:         C:\\Windows\nSystem Directory:          C:\\Windows\\system32\nBoot Device:               \\Device\\HarddiskVolume1\nSystem Locale:             en-us;English (United States)\nInput Locale:              en-us;English (United States)\nTime Zone:                 (UTC-05:00) Eastern Time (US & Canada)\nTotal Physical Memory:     16,384 MB\nAvailable Physical Memory: 8,192 MB\nVirtual Memory: Max Size:  24,576 MB\nVirtual Memory: Available: 12,288 MB\nVirtual Memory: In Use:    12,288 MB\nPage File Location(s):     C:\\pagefile.sys\nDomain:                    WORKGROUP\nLogon Server:              \\\\DESKTOP-ABC123\nHotfix(s):                 1 Hotfix(s) Installed.\n                           [01]: KB5029351\nNetwork Card(s):           2 NIC(s) Installed.\n                           [01]: Intel(R) Ethernet Connection (7) I219-V\n                                 Connection Name: Ethernet\n                                 DHCP Enabled:    Yes\n                                 DHCP Server:     192.168.1.1\n                                 IP address(es)\n                                 [01]: 192.168.1.100\n                                 [02]: fe80::1a2b:3c4d:5e6f:7a8b%11\n                           [02]: Intel(R) Wi-Fi 6 AX200 160MHz\n                                 Connection Name: Wi-Fi\n                                 DHCP Enabled:    Yes\n                                 DHCP Server:     192.168.1.1\n                                 IP address(es)\n                                 [01]: 192.168.1.101\n                                 [02]: fe80::2a3b:4c5d:6e7f:8a9b%12")

        # Add timer for auto-refresh
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.check_command_status)
        self.timer.start(2000)

    def send_command(self):
        command = self.command_input.currentText()
        target = self.target_combo.currentText()

        if not command.strip():
            QMessageBox.warning(self, "Empty Command", "Please enter a command to send.")
            return

        # Show progress
        self.status_bar.setText(f"Sending command '{command}' to {target}...")
        self.status_bar.setStyleSheet("color: #f39c12; font-weight: bold;")

        # Send command to backend
        self.data_fetcher.send_command(command, target)

        # Simulate response after delay
        QTimer.singleShot(2000, lambda: self.command_completed(command, target))

    def command_completed(self, command, target):
        # Simulate response
        response = f">> {command}\nCommand executed successfully on {target}\n\nResult:\n- Success: True\n- Execution Time: 1.2 seconds\n- Output: Sample output data from the command"

        # Add to history
        self.command_history.append({
            "time": QDateTime.currentDateTime().toString("yyyy-MM-dd HH:mm:ss"),
            "command": command,
            "target": target,
            "status": "Success"
        })

        # Update output
        self.output_text.append("\n" + response)
        self.output_text.append("\n" + "=" * 80 + "\n")

        # Update status
        self.status_bar.setText(f"Command '{command}' completed successfully")
        self.status_bar.setStyleSheet("color: #2ecc71; font-weight: bold;")

    def check_command_status(self):
        # Check if any commands are still running
        # In real implementation, would check backend status
        pass

    def show_history(self):
        history_dialog = QDialog(self)
        history_dialog.setWindowTitle("Command History")
        history_dialog.setMinimumSize(600, 400)

        layout = QVBoxLayout(history_dialog)

        table = QTableWidget()
        table.setColumnCount(4)
        table.setHorizontalHeaderLabels(["Time", "Command", "Target", "Status"])
        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        table.setShowGrid(False)
        table.verticalHeader().setVisible(False)
        table.setAlternatingRowColors(True)

        for row, item in enumerate(self.command_history):
            table.insertRow(row)
            table.setItem(row, 0, QTableWidgetItem(item["time"]))
            table.setItem(row, 1, QTableWidgetItem(item["command"]))
            table.setItem(row, 2, QTableWidgetItem(item["target"]))

            status_item = QTableWidgetItem(item["status"])
            if item["status"] == "Success":
                status_item.setForeground(QBrush(QColor("#2ecc71")))
            else:
                status_item.setForeground(QBrush(QColor("#e74c3c")))
            table.setItem(row, 3, status_item)

        layout.addWidget(table)

        close_btn = QPushButton("Close")
        close_btn.clicked.connect(history_dialog.accept)
        layout.addWidget(close_btn)

        history_dialog.exec_()

    def _get_combo_style(self):
        return """
            QComboBox {
                padding: 6px 12px;
                border: 1px solid rgba(0, 229, 255, 0.2);
                border-radius: 6px;
                background-color: #111d30;
                color: #aeb9cc;
                font-size: 13px;
                font-weight: bold;
            }
            QComboBox::drop-down {
                border: none;
            }
            QComboBox QAbstractItemView {
                background-color: #1a263d;
                color: #00e5ff;
            }
        """

    def _get_btn_style(self):
        return """
            QPushButton {
                padding: 6px 16px;
                border: 1px solid rgba(0, 229, 255, 0.2);
                border-radius: 6px;
                background-color: #111d30;
                color: #aeb9cc;
                font-weight: bold;
                font-size: 13px;
            }
            QPushButton:hover {
                background-color: #1a263d;
                border-color: #00e5ff;
            }
        """

    def _get_groupbox_style(self):
        return """
            QGroupBox {
                border: 1px solid rgba(0, 229, 255, 0.2);
                border-radius: 8px;
                margin-top: 2ex;
                font-weight: bold;
                color: #00e5ff;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
                color: #00e5ff;
            }
        """


class StatisticsTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)

        # Create sub-tabs
        self.sub_tabs = QTabWidget()
        self.sub_tabs.setFont(QFont("Segoe UI", 10))
        self.sub_tabs.setDocumentMode(True)

        # Add sub-tabs
        self.sub_tabs.addTab(DailyStatsSubTab(), "Daily Stats")
        self.sub_tabs.addTab(WeeklyMonthlyTrendsSubTab(), "Weekly/Monthly Trends")
        self.sub_tabs.addTab(ComparisonsSubTab(), "Comparisons")

        layout.addWidget(self.sub_tabs)

        # Auto-refresh timer
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_charts)
        self.timer.start(10000)  # Update every 10 seconds

    def update_charts(self):
        # Simulate statistics updates
        pass


class DailyStatsSubTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        # Placeholder for daily charts
        self.charts_label = QLabel("Daily Statistics Charts (Coming Soon)")
        self.charts_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.charts_label)


class WeeklyMonthlyTrendsSubTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)


        self.trends_label = QLabel("Weekly/Monthly Trends (Coming Soon)")
        self.trends_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.trends_label)


class ComparisonsSubTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.comparison_label = QLabel("Network Comparisons (Coming Soon)")
        self.comparison_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.comparison_label)



class AboutTab(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("AboutTab")

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(25, 25, 25, 25)
        main_layout.setSpacing(15)

        sub_tabs = QTabWidget(self)
        sub_tabs.setObjectName("SubTabs")

        info_tab = InfoSubTab()
        license_tab = LicenseDisclaimerSubTab()
        support_tab = SupportSubTab()

        sub_tabs.addTab(info_tab, "Info")
        sub_tabs.addTab(license_tab, "License & Disclaimer")
        sub_tabs.addTab(support_tab, "Support")

        main_layout.addWidget(sub_tabs)
        self.setLayout(main_layout)


class InfoSubTab(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("ContentPane")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(25)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        logo_label = QLabel(self)

        title_label = QLabel("INMIDS - Intelligent Network Monitoring System", self)
        title_label.setObjectName("TitleLabel")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        details_layout = QFormLayout()
        details_layout.setSpacing(10)
        details_layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight)

        version_label = QLabel("2.0.0", self)
        developer_label = QLabel("Spydera", self)
        website_label = QLabel("<a href='http://www.yourcompany.com'>www.yourcompany.com</a>", self)
        website_label.setOpenExternalLinks(True)

        details_layout.addRow(QLabel("<b>Version:</b>"), version_label)
        details_layout.addRow(QLabel("<b>Developed by:</b>"), developer_label)
        details_layout.addRow(QLabel("<b>Website:</b>"), website_label)

        layout.addWidget(logo_label)
        layout.addWidget(title_label)
        layout.addLayout(details_layout)
        layout.addStretch()


class LicenseDisclaimerSubTab(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("ContentPane")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)

        text_content = """
        <h1>License Agreement</h1>
        <p>This software is provided under the MIT License. It permits use, copying, modification, merge, publication, distribution, sublicense, and/or selling copies of the Software.</p>

        <br>

        <h1>Disclaimer</h1>
        <p>The software is provided "as is", without warranty of any kind, express or implied, including but not limited to the warranties of merchantability, fitness for a particular purpose and non-infringement. In no event shall the authors or copyright holders be liable for any claim, damages or other liability, whether in an action of contract, tort or otherwise, arising from, out of or in connection with the software or the use or other dealings in the software.</p>
        """

        text_edit = QTextEdit(self)
        text_edit.setHtml(text_content)
        text_edit.setReadOnly(True)
        text_edit.setObjectName("LicenseText")

        layout.addWidget(text_edit)


class SupportSubTab(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("ContentPane")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        title_label = QLabel("Get in Touch", self)
        title_label.setObjectName("TitleLabel")

        support_layout = QFormLayout()
        support_layout.setSpacing(15)

        email_label = QLabel("<a href='mailto:support@yourcompany.com'>support@yourcompany.com</a>", self)
        email_label.setOpenExternalLinks(True)

        phone_label = QLabel("+1-800-123-4567", self)

        website_label = QLabel("<a href='http://www.yourcompany.com/support'>www.yourcompany.com/support</a>", self)
        website_label.setOpenExternalLinks(True)

        community_label = QLabel("Join our community channel for live support.", self)
        community_label.setWordWrap(True)

        support_layout.addRow(QLabel("<b>Email:</b>"), email_label)
        support_layout.addRow(QLabel("<b>Phone:</b>"), phone_label)
        support_layout.addRow(QLabel("<b>Support Portal:</b>"), website_label)
        support_layout.addRow(QLabel("<b>Community:</b>"), community_label)

        layout.addWidget(title_label)
        layout.addLayout(support_layout)
        layout.addStretch()
import socket
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QGroupBox, QFormLayout,
    QPushButton, QSpinBox, QComboBox
)
from PyQt5.QtCore import QTimer, Qt
from winotify import Notification
from win10toast import ToastNotifier


class SettingsTab(QWidget):
    """
    ⚙️ إعدادات النظام — Settings Tab
    تحتوي على:
      - إعدادات عامة
      - إعدادات الشبكة والسيرفر
      - إعدادات الالتقاط (Capture)
    """
    def __init__(self, server_manager):
        super().__init__()
        self.server_manager = server_manager
        self.notifier = ToastNotifier()
        self._server_was_running = False

        # 🎨 إعداد التصميم العام
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(25, 25, 25, 25)
        main_layout.setSpacing(25)
        self.setStyleSheet("""
            QGroupBox {
                font-size: 14px;
                font-weight: 700;
                color: #00bcd4;
                border: none;
                border-radius: 14px;
                margin-top: 14px;
                padding: 18px;
                background-color: #111d30;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                padding: 4px 14px;
                color: #4dd0e1;
                background-color: #0d1525;
                border: none;
                border-radius: 8px;
            }
            QLabel {
                font-size: 13px;
                color: #8899b5;
                border: none;
            }
            QPushButton {
                padding: 10px 20px;
                border-radius: 10px;
                font-weight: 700;
                border: none;
                font-size: 13px;
            }
            QPushButton:hover {
                background-color: rgba(0, 188, 212, 0.15);
                color: #80deea;
            }
            QSpinBox {
                background-color: #0d1525;
                border: none;
                border-radius: 8px;
                padding: 8px 12px;
                color: #d0d8e8;
            }
            QComboBox {
                background-color: #0d1525;
                border: none;
                border-radius: 8px;
                padding: 8px 12px;
                color: #d0d8e8;
            }
            QComboBox::drop-down { border: none; }
        """)

        general_group = QGroupBox("⚙️ General Settings")
        general_layout = QFormLayout()
        general_layout.setSpacing(14)

        self.alert_threshold = QSpinBox()
        self.alert_threshold.setRange(1, 10)
        self.alert_threshold.setValue(5)
        general_layout.addRow("Alert Threshold:", self.alert_threshold)

        self.refresh_interval = QSpinBox()
        self.refresh_interval.setRange(5, 60)
        self.refresh_interval.setValue(10)
        general_layout.addRow("Refresh Interval (sec):", self.refresh_interval)
        general_group.setLayout(general_layout)
        main_layout.addWidget(general_group)

        network_group = QGroupBox("🌐 Network Settings")
        net_layout = QFormLayout()
        net_layout.setSpacing(14)

        self.ip_label = QLabel(self.get_local_ip())
        self.ip_label.setStyleSheet("font-weight: 700; color: #4dd0e1; border: none;")
        net_layout.addRow("Server IP:", self.ip_label)

        self.port_input = QSpinBox()
        self.port_input.setRange(1024, 65535)
        self.port_input.setValue(5000)
        net_layout.addRow("Port:", self.port_input)

        self.conn_status = QLabel("Stopped ❌")
        self.conn_status.setStyleSheet("color: #f87171; font-weight: 700; border: none;")
        net_layout.addRow("Status:", self.conn_status)

        # أزرار التحكم
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(14)
        self.start_btn = QPushButton("▶ Start Server")
        self.stop_btn = QPushButton("■ Stop Server")

        self.start_btn.setStyleSheet("QPushButton { background-color: rgba(16, 185, 129, 0.12); color: #34d399; } QPushButton:hover { background-color: rgba(16, 185, 129, 0.22); color: #6ee7b7; }")
        self.stop_btn.setStyleSheet("QPushButton { background-color: rgba(239, 68, 68, 0.12); color: #f87171; } QPushButton:hover { background-color: rgba(239, 68, 68, 0.22); color: #fca5a5; }")

        btn_layout.addWidget(self.start_btn)
        btn_layout.addWidget(self.stop_btn)
        net_layout.addRow(btn_layout)
        network_group.setLayout(net_layout)
        main_layout.addWidget(network_group)

        capture_group = QGroupBox("📡 Capture Settings")
        capture_layout = QFormLayout()
        capture_layout.setSpacing(14)

        self.interface_combo = QComboBox()
        self.interface_combo.addItems(["eth0", "wlan0", "en0", "en1", "any"])
        capture_layout.addRow("Network Interface:", self.interface_combo)

        self.flow_limit = QSpinBox()
        self.flow_limit.setRange(100, 10000)
        self.flow_limit.setValue(1000)
        capture_layout.addRow("Flow Capture Limit:", self.flow_limit)
        capture_group.setLayout(capture_layout)
        main_layout.addWidget(capture_group)

        self.status_label = QLabel("")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setStyleSheet("color: #34d399; font-weight: 700; margin-top: 10px; border: none;")
        main_layout.addWidget(self.status_label)

        # 🔄 إشارات الأزرار
        self.start_btn.clicked.connect(self.start_server)
        self.stop_btn.clicked.connect(self.stop_server)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_status_live)
        self.timer.start(2000)

    def get_local_ip(self):
        try:
            return socket.gethostbyname(socket.gethostname())
        except:
            return "127.0.0.1"

    def show_notification(self, title: str, msg: str, duration: int = 5):
        """عرض إشعار جميل باستخدام winotify"""
        try:
            toast = Notification(
                app_id="INMIDS",
                title=title or "Notification",
                msg=msg or "",
                duration="short" if duration < 10 else "long"
            )
            toast.show()
        except Exception as e:
            print(f"⚠️ Notification Error: {e}")

    # -----------------------------------------------------------
    # 🚀 التحكم في السيرفر
    # -----------------------------------------------------------

    def start_server(self):
        ip = "0.0.0.0"
        port = self.port_input.value()

        if self.server_manager.start_server(ip, port):
            real_ip = self.get_local_ip()
            self.conn_status.setText(f"Running ✅ ({real_ip}:{port})")
            self.conn_status.setStyleSheet("color: #2ecc71; font-weight: bold;")
            self.show_notification("INMIDS — Server Started", f"Listening on {real_ip}:{port}")

            # تحديث الـ DataFetcher بالـ IP + Port الجديدين
            parent = self.parent()
            if parent and hasattr(parent, "data_fetcher"):
                parent.data_fetcher.base_url = f"http://{real_ip}:{port}"
        else:
            self.conn_status.setText("Already Running ⚠️")
            self.conn_status.setStyleSheet("color: #f39c12; font-weight: bold;")

    def stop_server(self):
        if self.server_manager.stop_server():
            self.conn_status.setText("Stopped ❌")
            self.conn_status.setStyleSheet("color: #e74c3c; font-weight: bold;")
            self.show_notification("INMIDS — Server Stopped", "Server has been stopped.")
        else:
            self.conn_status.setText("Not Running ⚠️")
            self.conn_status.setStyleSheet("color: #f39c12; font-weight: bold;")

    def update_status_live(self):
        ip = self.get_local_ip()
        self.ip_label.setText(ip)
        running = self.server_manager.is_running()

        if running:
            self.conn_status.setText(f"Running ✅ ({ip}:{self.port_input.value()})")
            self.conn_status.setStyleSheet("color: #2ecc71; font-weight: bold;")
        else:
            self.conn_status.setText("Stopped ❌")
            self.conn_status.setStyleSheet("color: #e74c3c; font-weight: bold;")

        # إشعارات في حالة تغير الحالة
        if running and not self._server_was_running:
            self.show_notification("INMIDS — Server Started", f"Now running on {ip}:{self.port_input.value()}")
        elif not running and self._server_was_running:
            self.show_notification("INMIDS — Server Stopped", "Server stopped unexpectedly.")

        self._server_was_running = running


class ReportsTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)

        # Add report options
        report_layout = QFormLayout()
        report_layout.setSpacing(15)

        # Report type
        self.report_type = QComboBox()
        self.report_type.addItems(["Daily", "Weekly", "Monthly", "Custom"])
        self.report_type.setFixedWidth(150)
        report_layout.addRow("Report Type:", self.report_type)

        # Date range
        date_layout = QHBoxLayout()
        self.start_date = QDateEdit(QDate.currentDate().addDays(-7))
        self.start_date.setFixedWidth(150)
        self.end_date = QDateEdit(QDate.currentDate())
        self.end_date.setFixedWidth(150)
        date_layout.addWidget(QLabel("From:"))
        date_layout.addWidget(self.start_date)
        date_layout.addWidget(QLabel("To:"))
        date_layout.addWidget(self.end_date)
        report_layout.addRow("Date Range:", date_layout)

        layout.addLayout(report_layout)

        # Generate button
        generate_btn = QPushButton("Generate Report")
        generate_btn.clicked.connect(self.generate_report)
        layout.addWidget(generate_btn)

        # Report preview
        preview_label = QLabel("Report Preview:")
        preview_label.setStyleSheet("font-weight: bold; margin-top: 10px;")
        layout.addWidget(preview_label)

        self.preview_text = QTextEdit()
        self.preview_text.setPlainText("لم يتم إنشاء تقرير بعد. اضغط على 'Generate Report' لرؤية النتائج.")
        self.preview_text.setReadOnly(True)
        self.preview_text.setStyleSheet("background: #2c3e50; border: 1px solid #34495e; border-radius: 6px;")
        layout.addWidget(self.preview_text)

    def generate_report(self):
        # Generate sample report
        report_type = self.report_type.currentText()
        start_date = self.start_date.date().toString("yyyy-MM-dd")
        end_date = self.end_date.date().toString("yyyy-MM-dd")

        # Generate sample report
        report = f"""
        INMIDS REPORT
        Type: {report_type}
        Date Range: {start_date} to {end_date}

        Total Alerts: 42
        Top Attack Types:
          - DDoS: 15
          - Port Scan: 10
          - Malware: 8
          - Other: 9

        Top Affected Devices:
          - Server-01: 12 alerts
          - Workstation-01: 8 alerts
          - Printer-01: 5 alerts

        Recommended Actions:
          - Block suspicious IPs from the DDoS attack
          - Investigate port scan activity on Server-01
          - Update firewall rules to prevent future attacks
        """

        self.preview_text.setPlainText(report)


from PyQt5.QtWidgets import QWidget, QHBoxLayout, QLabel, QPushButton
from PyQt5.QtGui import QIcon, QPixmap, QPainter
from PyQt5.QtCore import Qt, QByteArray, QPoint
from PyQt5.QtSvg import QSvgRenderer

from PyQt5.QtCore import Qt, QPoint, QByteArray
from PyQt5.QtGui import QIcon, QPixmap, QPainter
from PyQt5.QtSvg import QSvgRenderer
from PyQt5.QtWidgets import QWidget, QLabel, QPushButton, QHBoxLayout


class CustomTitleBar(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("CustomTitleBar")
        self.setFixedHeight(50)

        self.drag_start_position = QPoint()

        self._setup_ui()
        self._connect_signals()


    def _setup_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 0, 10, 0)
        layout.setSpacing(8)

        logo_label = QLabel()
        pixmap = QPixmap("assets/logo.png").scaled(120, 32, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        logo_label.setPixmap(pixmap)
        logo_label.setAlignment(Qt.AlignVCenter | Qt.AlignLeft)

        self.title_label = QLabel("Spydera")
        self.title_label.setObjectName("titleLabel")
        self.title_label.setStyleSheet("""
            QLabel {
                color: #00e5ff;
                font-size: 17px;
                font-weight: bold;
                font-family: 'Segoe UI';
                letter-spacing: 0.8px;
            }
        """)

        self.minimize_btn = QPushButton()
        self.minimize_btn.setObjectName("minimizeButton")
        self.minimize_btn.setIcon(self._create_svg_icon("minimize"))

        self.maximize_btn = QPushButton()
        self.maximize_btn.setObjectName("maximizeButton")
        self.maximize_btn.setIcon(self._create_svg_icon("maximize"))

        self.close_btn = QPushButton()
        self.close_btn.setObjectName("closeButton")
        self.close_btn.setIcon(self._create_svg_icon("close"))

        for btn in (self.minimize_btn, self.maximize_btn, self.close_btn):
            btn.setFixedSize(34, 28)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: transparent;
                    border: none;
                }
                QPushButton:hover {
                    background-color: rgba(255, 255, 255, 0.08);
                    border-radius: 6px;
                }
                QPushButton:pressed {
                    background-color: rgba(255, 255, 255, 0.18);
                }
            """)

        layout.addWidget(logo_label)
        layout.addSpacing(6)
        layout.addWidget(self.title_label)
        layout.addStretch()
        layout.addWidget(self.minimize_btn)
        layout.addWidget(self.maximize_btn)
        layout.addWidget(self.close_btn)

        # ----------------- Background ----------------- #
        self.setLayout(layout)
        self.setStyleSheet("""
            QWidget#CustomTitleBar {
                background-color: rgba(15, 25, 40, 240);
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
            }
        """)


    def _connect_signals(self):
        self.minimize_btn.clicked.connect(self.window().showMinimized)
        self.maximize_btn.clicked.connect(self._toggle_maximize)
        self.close_btn.clicked.connect(self.window().close)

    def _toggle_maximize(self):
        if self.window().isMaximized():
            self.window().showNormal()
            self.maximize_btn.setIcon(self._create_svg_icon("maximize"))
        else:
            self.window().showMaximized()
            self.maximize_btn.setIcon(self._create_svg_icon("restore"))


    def _create_svg_icon(self, icon_name: str, size=22) -> QIcon:
        svg_data = self._get_svg_data(icon_name)
        renderer = QSvgRenderer(QByteArray(svg_data.encode()))
        pixmap = QPixmap(size, size)
        pixmap.fill(Qt.transparent)
        painter = QPainter(pixmap)
        renderer.render(painter)
        painter.end()
        return QIcon(pixmap)

    def _get_svg_data(self, icon_name: str, color: str = "#c9d1d9") -> str:
        icons = {
            "minimize": f"""
                <svg width="24" height="24" xmlns="http://www.w3.org/2000/svg">
                <path d="M6 12H18" stroke="{color}" stroke-width="2" stroke-linecap="round"/>
                </svg>""",
            "maximize": f"""
                <svg width="24" height="24" xmlns="http://www.w3.org/2000/svg">
                <rect x="6" y="6" width="12" height="12" rx="2" stroke="{color}" stroke-width="2"/>
                </svg>""",
            "restore": f"""
                <svg width="24" height="24" xmlns="http://www.w3.org/2000/svg">
                <rect x="8" y="8" width="10" height="10" rx="2" stroke="{color}" stroke-width="2"/>
                <path d="M6 14V6C6 4.9 6.9 4 8 4H14" stroke="{color}" stroke-width="2" stroke-linecap="round"/>
                </svg>""",
            "close": f"""
                <svg width="24" height="24" xmlns="http://www.w3.org/2000/svg">
                <path d="M7 7L17 17M7 17L17 7" stroke="{color}" stroke-width="2" stroke-linecap="round"/>
                </svg>"""
        }
        return icons.get(icon_name, "")


    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drag_start_position = event.globalPos()
            event.accept()

    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.LeftButton:
            if self.window().isMaximized():
                self._toggle_maximize()
            delta = event.globalPos() - self.drag_start_position
            self.window().move(self.window().pos() + delta)
            self.drag_start_position = event.globalPos()
            event.accept()


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.dragging = False
        self.drag_start = QPoint()
        self.db = DatabaseManager()
        self.processor = FlowProcessor()
        self.ai = AIAttackDetector()
        self.monitor = NetworkMonitor()
        self.server_manager = ServerManager(self.db, self.processor, self.ai, self.monitor)
        self.data_fetcher = DataFetcher(self)

        self.monitor.new_flow_processed.connect(self.ai.process_flow)

        try:
            started = self.server_manager.start_server("127.0.0.1", 5000)
            if started:
                print("✅ Server started with shared objects")
                ready = self.data_fetcher.wait_until_server_ready(timeout=10)
                if not ready:
                    QMessageBox.warning(self, "Server Error",
                                        "⚠️ The server did not respond in time.\nPlease restart the app.")
                    return
            else:
                print("⚠️ Server did not start")
        except Exception as e:
            print("❌ Failed to auto-start server:", e)

        self.setup_window()
        self.setup_styles()
        self.setup_central_widget()
        self.setup_title_bar()
        self.setup_tabs()
        self.setup_status_bar()
        self.setup_data_fetcher()
        self.setup_backend()
        self.setup_database()

    def setup_window(self):
        self.setWindowTitle("Spyedra")
        self.setGeometry(QRect(WINDOW_POSITION, WINDOW_SIZE))
        self.setMinimumSize(MIN_WINDOW_SIZE)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Window)
        self.setAttribute(Qt.WA_TranslucentBackground, True)
        self.setAutoFillBackground(False)
        self.setWindowIcon(QIcon("icons/logo.png"))

        screen = QApplication.primaryScreen()
        if screen:
            screen_geometry = screen.availableGeometry()
            window_geometry = self.frameGeometry()
            window_geometry.moveCenter(screen_geometry.center())
            self.move(window_geometry.topLeft())


    def setup_styles(self):
        # Load the dedicated QSS theme file for the PyQt5 desktop app
        qss_file = Path("static/app_theme.qss")

        if qss_file.exists():
            try:
                with open(qss_file, "r", encoding="utf-8") as f:
                    self.setStyleSheet(f.read())
                print("✅ QSS theme loaded successfully")
            except Exception as e:
                print(f"⚠️ Error loading QSS theme: {e}")
        else:
            # Fallback: try old style.css
            css_file = Path("static/style.css")
            if css_file.exists():
                try:
                    with open(css_file, "r", encoding="utf-8") as f:
                        self.setStyleSheet(f.read())
                except Exception as e:
                    print(f"⚠️ Error loading CSS file: {e}")
            else:
                print("⚠️ No theme file found. Applying default fallback style.")
                self.setStyleSheet("""
                    QMainWindow {
                        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                            stop:0 #060b18, stop:1 #0a1225);
                        border: 1px solid rgba(0, 188, 212, 0.08);
                        border-radius: 12px;
                    }
                """)

    # -------------------- Layout & Widgets -------------------- #
    def setup_central_widget(self):
        """Create and configure the central widget and main layout"""
        central_widget = QWidget()
        central_widget.setObjectName("centralWidget")

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        self.setCentralWidget(central_widget)
        self.central_layout = main_layout

    def setup_title_bar(self):
        """Initialize and configure the custom title bar"""
        self.title_bar = CustomTitleBar(self)
        self.title_bar.setObjectName("CustomTitleBar")
        self.central_layout.addWidget(self.title_bar)

    @staticmethod
    def _draw_icon(draw_func, color="#5e8ab4", size=64):
        """Create a QIcon by drawing with QPainter for crisp, clear icons."""
        pixmap = QPixmap(size, size)
        pixmap.fill(Qt.transparent)
        p = QPainter(pixmap)
        p.setRenderHint(QPainter.Antialiasing, True)
        p.setRenderHint(QPainter.SmoothPixmapTransform, True)
        pen = QPen(QColor(color))
        pen.setWidthF(size / 12.0)
        pen.setCapStyle(Qt.RoundCap)
        pen.setJoinStyle(Qt.RoundJoin)
        p.setPen(pen)
        p.setBrush(Qt.NoBrush)
        draw_func(p, size)
        p.end()
        return QIcon(pixmap)

    def setup_tabs(self):
        """Initialize main tab widget with hand-drawn icons and animations"""

        self.tabs = QTabWidget()
        self.tabs.setFont(QFont("Segoe UI", 10))
        self.tabs.setDocumentMode(True)
        self.tabs.setTabPosition(QTabWidget.North)
        self.tabs.setIconSize(QSize(22, 22))

        # Make tabs expand to fill the full width evenly
        self.tabs.tabBar().setExpanding(True)

        # Connect tab change for animation
        self.tabs.currentChanged.connect(self._on_tab_changed)

        self.tabs.setStyleSheet("""
            QTabWidget::pane {
                border: none;
                background: transparent;
                top: 0px;
            }
            QTabBar {
                qproperty-drawBase: 0;
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #0a1220, stop:1 #080e1a);
                border-bottom: 1px solid #12203a;
            }
            QTabBar::tab {
                background: transparent;
                color: #4e6b8a;
                padding: 14px 8px;
                margin: 0px;
                border: none;
                border-bottom: 3px solid transparent;
                border-radius: 0px;
                font-weight: 600;
                font-size: 13px;
            }
            QTabBar::tab:selected {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(0, 229, 255, 0.08), stop:1 transparent);
                color: #00e5ff;
                font-weight: 700;
                border-bottom: 3px solid #00e5ff;
            }
            QTabBar::tab:hover:!selected {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(0, 188, 212, 0.04), stop:1 transparent);
                color: #7aa0c0;
                border-bottom: 3px solid rgba(0, 188, 212, 0.30);
            }
            QTabBar::tab:first {
                margin-left: 6px;
            }
            QTabBar::tab:last {
                margin-right: 6px;
            }
        """)

        self.logs_controller = LogsTabController()

        # --- Hand-drawn icon functions ---
        def _ico_dashboard(p, s):
            m, g = s * 0.18, s * 0.08
            w = (s - 2 * m - g) / 2
            p.drawRoundedRect(QRectF(m, m, w, w), s * 0.06, s * 0.06)
            p.drawRoundedRect(QRectF(m + w + g, m, w, w), s * 0.06, s * 0.06)
            p.drawRoundedRect(QRectF(m, m + w + g, w, w), s * 0.06, s * 0.06)
            p.drawRoundedRect(QRectF(m + w + g, m + w + g, w, w), s * 0.06, s * 0.06)

        def _ico_network(p, s):
            m = s * 0.15
            cy = s * 0.5
            pts = [
                (m, cy),
                (s * 0.30, cy),
                (s * 0.40, s * 0.80),
                (s * 0.60, s * 0.20),
                (s * 0.70, cy),
                (s - m, cy)
            ]
            path = QPainterPath()
            path.moveTo(pts[0][0], pts[0][1])
            for pt in pts[1:]:
                path.lineTo(pt[0], pt[1])
            p.drawPath(path)

        def _ico_bell(p, s):
            cx = s * 0.5
            p.drawEllipse(QRectF(cx - s * 0.05, s * 0.12, s * 0.10, s * 0.10))
            path = QPainterPath()
            path.moveTo(s * 0.20, s * 0.60)
            path.quadTo(s * 0.20, s * 0.30, cx, s * 0.22)
            path.quadTo(s * 0.80, s * 0.30, s * 0.80, s * 0.60)
            path.lineTo(s * 0.85, s * 0.70)
            path.lineTo(s * 0.15, s * 0.70)
            path.closeSubpath()
            p.drawPath(path)
            p.drawLine(int(s * 0.40), int(s * 0.75), int(s * 0.60), int(s * 0.75))
            p.drawArc(QRectF(s * 0.38, s * 0.72, s * 0.24, s * 0.16), 0, -180 * 16)

        def _ico_monitor(p, s):
            m = s * 0.12
            p.drawRoundedRect(QRectF(m, s * 0.18, s - 2 * m, s * 0.48), s * 0.05, s * 0.05)
            cx = s * 0.5
            p.drawLine(int(cx), int(s * 0.66), int(cx), int(s * 0.78))
            p.drawLine(int(s * 0.32), int(s * 0.78), int(s * 0.68), int(s * 0.78))

        def _ico_cpu(p, s):
            m = s * 0.22
            box = QRectF(m, m, s - 2 * m, s - 2 * m)
            p.drawRoundedRect(box, s * 0.05, s * 0.05)
            inner_m = s * 0.35
            p.drawRoundedRect(QRectF(inner_m, inner_m, s - 2 * inner_m, s - 2 * inner_m), s * 0.03, s * 0.03)
            pin_len = s * 0.08
            for frac in [0.38, 0.62]:
                pos = s * frac
                p.drawLine(int(pos), int(m - pin_len), int(pos), int(m))
                p.drawLine(int(pos), int(s - m), int(pos), int(s - m + pin_len))
                p.drawLine(int(m - pin_len), int(pos), int(m), int(pos))
                p.drawLine(int(s - m), int(pos), int(s - m + pin_len), int(pos))

        def _ico_barchart(p, s):
            m, b = s * 0.18, s * 0.80
            p.drawLine(int(m), int(b), int(s - m), int(b))
            bw = s * 0.12
            bars = [(0.28, 0.45), (0.45, 0.25), (0.62, 0.55)]
            for cx_frac, top_frac in bars:
                x = s * cx_frac - bw / 2
                top = s * top_frac
                p.drawRoundedRect(QRectF(x, top, bw, b - top), s * 0.03, s * 0.03)

        def _ico_file(p, s):
            m = s * 0.20
            fold = s * 0.18
            path = QPainterPath()
            path.moveTo(s * 0.65, m)
            path.lineTo(m, m)
            path.lineTo(m, s - m)
            path.lineTo(s - m, s - m)
            path.lineTo(s - m, m + fold)
            path.lineTo(s * 0.65, m)
            path.moveTo(s * 0.65, m)
            path.lineTo(s * 0.65, m + fold)
            path.lineTo(s - m, m + fold)
            p.drawPath(path)
            line_l, line_r = s * 0.32, s * 0.68
            p.drawLine(int(line_l), int(s * 0.52), int(line_r), int(s * 0.52))
            p.drawLine(int(line_l), int(s * 0.64), int(line_r), int(s * 0.64))

        def _ico_gear(p, s):
            cx, cy, r = s * 0.5, s * 0.5, s * 0.14
            p.drawEllipse(QRectF(cx - r, cy - r, r * 2, r * 2))
            import math
            teeth = 8
            r_out = s * 0.36
            r_in = s * 0.28
            for i in range(teeth):
                angle = i * (2 * math.pi / teeth) - math.pi / 2
                x1 = cx + r_in * math.cos(angle)
                y1 = cy + r_in * math.sin(angle)
                x2 = cx + r_out * math.cos(angle)
                y2 = cy + r_out * math.sin(angle)
                p.drawLine(int(x1), int(y1), int(x2), int(y2))
            p.drawEllipse(QRectF(cx - r_in, cy - r_in, r_in * 2, r_in * 2))

        def _ico_info(p, s):
            cx, cy, r = s * 0.5, s * 0.5, s * 0.32
            p.drawEllipse(QRectF(cx - r, cy - r, r * 2, r * 2))
            p.drawLine(int(cx), int(s * 0.45), int(cx), int(s * 0.65))
            p.drawEllipse(QRectF(cx - s * 0.03, s * 0.32, s * 0.06, s * 0.06))

        ico = self._draw_icon
        c_normal = "#5e8ab4"

        self.tabs.addTab(DashboardTab(self.data_fetcher), ico(_ico_dashboard, c_normal), "Dashboard")
        self.tabs.addTab(NetworkMonitoringTab(self.data_fetcher), ico(_ico_network, c_normal), "Network")
        self.tabs.addTab(AlertsAndLogsTab(self.data_fetcher, self.logs_controller), ico(_ico_bell, c_normal), "Alerts & Logs")
        self.tabs.addTab(MonitoredDevicesTab(self.data_fetcher), ico(_ico_monitor, c_normal), "Devices")
        self.tabs.addTab(AITab(self.ai), ico(_ico_cpu, c_normal), "AI")
        self.tabs.addTab(StatisticsTab(), ico(_ico_barchart, c_normal), "Statistics")
        self.tabs.addTab(ReportsTab(), ico(_ico_file, c_normal), "Reports")
        self.tabs.addTab(SettingsTab(self.server_manager), ico(_ico_gear, c_normal), "Settings")
        self.tabs.addTab(AboutTab(), ico(_ico_info, c_normal), "About")

        self.central_layout.addWidget(self.tabs, stretch=1)

    def _on_tab_changed(self, index):
        """Animate tab content when switching tabs."""
        widget = self.tabs.widget(index)
        if widget:
            fade_in_widget(widget, duration=350, delay=0)

    def setup_status_bar(self):
        """Custom floating status notification widget (no bottom bar)."""
        self.status_widget = QWidget()
        self.status_widget.setFixedHeight(0)  # Hidden until message shown
        self.status_layout = QHBoxLayout(self.status_widget)
        self.status_layout.setContentsMargins(0, 0, 0, 0)
        self.status_layout.setSpacing(0)

        self.status_label = QLabel("")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setStyleSheet("""
            QLabel {
                background-color: rgba(25, 40, 65, 200);
                color: #00e5ff;
                font-weight: bold;
                border-radius: 8px;
                padding: 8px 16px;
            }
        """)

        self.status_layout.addWidget(self.status_label, alignment=Qt.AlignCenter)
        self.central_layout.insertWidget(1, self.status_widget)  # يظهر أسفل شريط العنوان مباشرة

    def update_status(self, message: str, color: str = "#00e5ff"):
        """Show temporary floating status message"""
        self.status_label.setText(message)
        self.status_label.setStyleSheet(f"""
            QLabel {{
                background-color: rgba(25, 40, 65, 200);
                color: {color};
                font-weight: bold;
                border-radius: 8px;
                padding: 8px 16px;
            }}
        """)
        self.status_widget.setFixedHeight(40)

        # Hide after delay
        QTimer.singleShot(4000, lambda: self.status_widget.setFixedHeight(0))

    # -------------------- Services -------------------- #
    def setup_data_fetcher(self):
        try:
            self.data_fetcher = DataFetcher(self)
            self.fetcher_thread = QThread()
            self.data_fetcher.moveToThread(self.fetcher_thread)

            self.fetcher_thread.finished.connect(self.fetcher_thread.deleteLater)
            self.fetcher_thread.finished.connect(lambda: print("🧹 [DataFetcher] Thread finished and cleaned."))

            self.data_fetcher.error_occurred.connect(self.show_error)

            self.fetcher_thread.started.connect(lambda: print("🚀 [DataFetcher] Thread started successfully."))
            self.fetcher_thread.started.connect(
                lambda: self.update_status("📡 DataFetcher thread running", "#00ff88")
            )
            self.fetcher_thread.start()
            QTimer.singleShot(2000, self._check_fetcher_thread_status)

        except Exception as e:
            print(f"❌ [DataFetcherSetup] Failed to start: {e}")
            self.update_status(f"❌ Failed to start DataFetcher service: {e}", "#ff5555")

    def _check_fetcher_thread_status(self):
        try:
            if self.fetcher_thread and self.fetcher_thread.isRunning():
                print("✅ [DataFetcher] Worker thread is alive and stable.")
                self.update_status("✅ DataFetcher thread is active", "#00ff88")
            else:
                print("⚠️ [DataFetcher] Thread failed to start correctly.")
                self.update_status("⚠️ DataFetcher thread initialization issue", "#ffcc00")
        except Exception as e:
            print(f"❌ [ThreadStatusCheck] Error: {e}")
            self.update_status(f"❌ Error checking DataFetcher thread: {e}", "#ff5555")

    def setup_backend(self):
        try:
            print("⚙️ Mock backend disabled — using real server connection.")
            self.update_status("⚙️ Real backend activated", "#00ccff")
        except Exception as e:
            print(f"❌ [SetupBackend] Failed to initialize backend: {e}")
            self.update_status(f"❌ Backend initialization failed: {e}", "#ff5555")

    def setup_database(self):
        try:
            init_db()
            print("✅ [Database] Connection initialized successfully.")
            self.update_status("✅ Database initialized successfully", "#00ff88")
        except Exception as e:
            print(f"❌ [Database] Initialization failed: {e}")
            self.update_status(f"❌ Database initialization failed: {e}", "#ff5555")

    # -------------------- Utils -------------------- #
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        path = QPainterPath()
        path.addRoundedRect(QRectF(self.rect()), 8, 8)

        gradient = QLinearGradient(0, 0, self.width(), self.height())
        gradient.setColorAt(0, QColor("#0d1b2d"))
        gradient.setColorAt(0.5, QColor("#141e30"))
        gradient.setColorAt(1, QColor("#1a1a1a"))

        painter.fillPath(path, gradient)

        pen = QPen(QColor("#2c3e50"), 1)
        painter.setPen(pen)
        painter.drawPath(path)

    def toggle_maximize(self):
        if self.isMaximized():
            self.showNormal()
        else:
            self.showMaximized()



    def show_error(self, message: str):
        self.update_status(f"❌ {message}", "#ff4f4f")

        dialog = QMessageBox(self)
        dialog.setIcon(QMessageBox.Critical)
        dialog.setWindowTitle("Application Error")
        dialog.setText("An unexpected error occurred.")
        dialog.setInformativeText(message)
        dialog.setStandardButtons(QMessageBox.Ok)
        dialog.exec_()





#main.py
def main():
    logging.basicConfig(
        level=logging.DEBUG,
        format="%(asctime)s | %(name)-20s | %(levelname)-8s | %(message)s",
        handlers=[logging.StreamHandler(sys.stdout)]
    )

    app = QApplication(sys.argv)
    app.setStyle("Fusion")

    palette = QPalette()
    palette.setColor(QPalette.Window, QColor(6, 11, 24))
    palette.setColor(QPalette.WindowText, QColor(220, 228, 239))
    palette.setColor(QPalette.Base, QColor(8, 14, 30))
    palette.setColor(QPalette.AlternateBase, QColor(10, 18, 37))
    palette.setColor(QPalette.ToolTipBase, QColor(10, 20, 40))
    palette.setColor(QPalette.ToolTipText, QColor(77, 208, 225))
    palette.setColor(QPalette.Text, QColor(220, 228, 239))
    palette.setColor(QPalette.Button, QColor(15, 22, 40))
    palette.setColor(QPalette.ButtonText, QColor(184, 208, 232))
    palette.setColor(QPalette.BrightText, QColor(0, 229, 255))
    palette.setColor(QPalette.Highlight, QColor(0, 188, 212))
    palette.setColor(QPalette.HighlightedText, Qt.white)
    app.setPalette(palette)

    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    multiprocessing.freeze_support()
    try:
        main()
    except Exception as e:
        error_details = ''.join(traceback.format_exception(type(e), e, e.__traceback__))

        dialog = QMessageBox()
        dialog.setIcon(QMessageBox.Critical)
        dialog.setWindowTitle("Startup Error")
        dialog.setText("An unexpected error occurred while launching the application.")
        dialog.setDetailedText(error_details)
        dialog.setStandardButtons(QMessageBox.Ok)
        dialog.exec_()

        sys.exit(1)
