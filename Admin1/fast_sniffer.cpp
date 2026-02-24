#include <Python.h>
#include <winsock2.h>
#include <windows.h>

#define WPCAP
#define HAVE_REMOTE
#include <pcap.h>

#pragma comment(lib, "ws2_32.lib")
#pragma comment(lib, "wpcap.lib")
#pragma comment(lib, "packet.lib")

pcap_t *adhandle = NULL;
volatile int is_running = 0;

static PyObject* start_capture(PyObject* self, PyObject* args) {
    char *device_name;
    char errbuf[PCAP_ERRBUF_SIZE];

    if (!PyArg_ParseTuple(args, "s", &device_name)) {
        return NULL;
    }

    if (adhandle != NULL) {
        pcap_close(adhandle);
        adhandle = NULL;
    }

    adhandle = pcap_open_live(device_name, 65536, 1, 20, errbuf);

    if (adhandle == NULL) {
        PyErr_SetString(PyExc_RuntimeError, errbuf);
        return NULL;
    }

    is_running = 1;
    return Py_BuildValue("i", 1);
}

static PyObject* get_batch(PyObject* self, PyObject* args) {
    if (!is_running || adhandle == NULL) {
        return PyList_New(0);
    }

    int batch_size = 50;
    PyObject *py_list = PyList_New(0);
    if (!py_list) return NULL;

    struct pcap_pkthdr *header;
    const u_char *pkt_data;
    int res;

    for (int i = 0; i < batch_size; i++) {
        if (!is_running) break;

        Py_BEGIN_ALLOW_THREADS
        res = pcap_next_ex(adhandle, &header, &pkt_data);
        Py_END_ALLOW_THREADS

        if (res <= 0) break;

        PyObject *py_bytes = PyBytes_FromStringAndSize((const char*)pkt_data, header->caplen);
        if (!py_bytes) continue;

        PyObject *py_dict = PyDict_New();
        if (!py_dict) {
            Py_DECREF(py_bytes);
            continue;
        }

        double timestamp = (double)header->ts.tv_sec + ((double)header->ts.tv_usec / 1000000.0);

        PyDict_SetItemString(py_dict, "ts", PyFloat_FromDouble(timestamp));
        PyDict_SetItemString(py_dict, "raw", py_bytes);
        PyDict_SetItemString(py_dict, "len", PyLong_FromLong(header->len));

        PyList_Append(py_list, py_dict);

        Py_DECREF(py_bytes);
        Py_DECREF(py_dict);
    }

    return py_list;
}

static PyObject* stop_capture(PyObject* self, PyObject* args) {
    if (!is_running) {
        Py_RETURN_NONE;
    }

    is_running = 0;
    Sleep(30);

    if (adhandle != NULL) {
        Py_BEGIN_ALLOW_THREADS
        pcap_close(adhandle);
        Py_END_ALLOW_THREADS
        adhandle = NULL;
    }

    Py_RETURN_NONE;
}

static PyMethodDef SnifferMethods[] = {
    {"start", start_capture, METH_VARARGS, ""},
    {"get_batch", get_batch, METH_VARARGS, ""},
    {"stop", stop_capture, METH_VARARGS, ""},
    {NULL, NULL, 0, NULL}
};

static struct PyModuleDef sniffermodule = {
    PyModuleDef_HEAD_INIT,
    "fast_sniffer",
    NULL,
    -1,
    SnifferMethods
};

PyMODINIT_FUNC PyInit_fast_sniffer(void) {
    return PyModule_Create(&sniffermodule);
}