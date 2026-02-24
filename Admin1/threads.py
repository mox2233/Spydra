import threading
import logging
from typing import Callable, Any, Dict
from PyQt5.QtCore import QObject, QThread, pyqtSignal

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] [%(threadName)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

class _QtWorker(QObject):
    finished = pyqtSignal(str)
    error = pyqtSignal(str, str)

    def __init__(self, name: str, target: Callable, interval: float = 0, stop_event: threading.Event = None, *args, **kwargs):
        super().__init__()
        self.name = name
        self.target = target
        self.interval = interval
        self.stop_event = stop_event or threading.Event()
        self.args = args
        self.kwargs = kwargs

    def run(self):
        logging.info(f"🚀 بدء QThread Worker: {self.name}")
        try:
            if self.interval > 0:
                while not self.stop_event.is_set():
                    self.target(*self.args, **self.kwargs)
                    self.stop_event.wait(self.interval)
            else:
                self.target(*self.args, **self.kwargs)
        except Exception as e:
            logging.error(f"❌ خطأ داخل QThread '{self.name}': {e}")
            self.error.emit(self.name, str(e))
        finally:
            logging.info(f"🛑 QThread '{self.name}' انتهى.")
            self.finished.emit(self.name)

class ThreadManager:
    def __init__(self):
        self.threads: Dict[str, Any] = {}
        self.stop_flags: Dict[str, threading.Event] = {}
        self.workers: Dict[str, _QtWorker] = {}
        logging.info("🧩 ThreadManager (Hybrid) جاهز لإدارة الخيوط")

    def run_periodic_task(self, name: str, target: Callable, interval: float = 5.0, daemon: bool = True, *args, **kwargs):
        if self.is_running(name):
            logging.warning(f"⚠️ المهمة '{name}' تعمل بالفعل.")
            return

        stop_event = threading.Event()
        self.stop_flags[name] = stop_event

        def loop():
            logging.info(f"🔁 بدء المهمة الدورية: {name}")
            while not stop_event.is_set():
                try:
                    target(*args, **kwargs)
                except Exception as e:
                    logging.error(f"❌ خطأ في '{name}': {e}")
                stop_event.wait(interval)
            logging.info(f"🛑 توقفت المهمة: {name}")
            self._cleanup(name)

        t = threading.Thread(target=loop, name=name, daemon=daemon)
        t.start()
        self.threads[name] = t

    def run_qt_object(self, name: str, obj: QObject):
        if self.is_running(name):
            logging.warning(f"⚠️ الكائن '{name}' يعمل بالفعل.")
            return

        thread = QThread()
        obj.moveToThread(thread)

        if hasattr(obj, "run") and callable(obj.run):
            thread.started.connect(obj.run)

        thread.finished.connect(lambda: self._cleanup(name))
        thread.finished.connect(thread.deleteLater)
        self.threads[name] = thread
        thread.start()

        logging.info(f"🚀 تم تشغيل الكائن '{name}' في خيط منفصل.")

    def run_qt_task(self, name: str, target: Callable, interval: float = 0, *args, **kwargs):
        if self.is_running(name):
            logging.warning(f"⚠️ QThread '{name}' يعمل بالفعل.")
            return

        stop_event = threading.Event()
        self.stop_flags[name] = stop_event

        worker = _QtWorker(name, target, interval, stop_event, *args, **kwargs)
        self.workers[name] = worker
        thread = QThread()
        worker.moveToThread(thread)

        thread.started.connect(worker.run)
        worker.finished.connect(lambda n: self._cleanup(n))
        worker.error.connect(lambda n, e: logging.error(f"⚠️ QThread '{n}' Error: {e}"))
        worker.finished.connect(thread.quit)
        worker.finished.connect(worker.deleteLater)
        thread.finished.connect(thread.deleteLater)

        self.threads[name] = thread
        thread.start()
        logging.info(f"🚀 تم تشغيل QThread: {name}")

    def run_task_once(self, name: str, target: Callable, daemon: bool = True, *args, **kwargs):
        if self.is_running(name):
            logging.warning(f"⚠️ المهمة '{name}' تعمل بالفعل.")
            return

        def wrapper():
            try:
                logging.info(f"🚀 بدء مهمة لمرة واحدة: {name}")
                target(*args, **kwargs)
                logging.info(f"✅ المهمة '{name}' انتهت.")
            except Exception as e:
                logging.error(f"❌ خطأ في '{name}': {e}")
            finally:
                self._cleanup(name)

        t = threading.Thread(target=wrapper, name=name, daemon=daemon)
        t.start()
        self.threads[name] = t

    def stop_task(self, name: str):
        if name not in self.stop_flags:
            logging.warning(f"⚠️ لا توجد مهمة '{name}' لإيقافها.")
            return
        self.stop_flags[name].set()

        thread = self.threads.get(name)
        if isinstance(thread, QThread):
            thread.quit()
            thread.wait(2000)
        elif isinstance(thread, threading.Thread):
            if thread.is_alive():
                thread.join(timeout=2.0)

        self._cleanup(name)
        logging.info(f"🛑 تم إيقاف '{name}'.")

    def stop_all(self):
        logging.info("🧯 جاري إيقاف كل الخيوط...")
        for name in list(self.threads.keys()):
            self.stop_task(name)
        logging.info("✅ تم إيقاف جميع الخيوط.")

    def is_running(self, name: str) -> bool:
        thread = self.threads.get(name)
        if isinstance(thread, QThread):
            return thread.isRunning()
        elif isinstance(thread, threading.Thread):
            return thread.is_alive()
        return False

    def active_threads(self) -> Dict[str, bool]:
        return {n: self.is_running(n) for n in self.threads}

    def _cleanup(self, name: str):
        self.stop_flags.pop(name, None)
        self.threads.pop(name, None)
        self.workers.pop(name, None)