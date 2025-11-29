import sys
import os
from PySide6.QtCore import *
from PySide6.QtGui import *
from PySide6.QtWidgets import *
from PySide6.QtSvg import *
from PySide6.QtSvgWidgets import *
from pyqtgraph import PlotWidget
import resources_rc

def resource_path():
    try:
        app_path = os.path.join(sys._MEIPASS, "gui")
    except Exception:
        app_path = os.path.join(os.path.abspath(os.getcwd()), "GL_Factory_Interface_Design")
    folder = "resources"
    path = os.path.join(app_path, folder)
    return path

def local_path():
    try:
        dummy_path = sys._MEIPASS
        app_path = os.getenv('LOCALAPPDATA')
    except Exception:
        app_path = os.path.abspath(os.getcwd())
    folder = "GLPrinter"
    path = os.path.join(app_path, folder)
    return path