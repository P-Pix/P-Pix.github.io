import slicer,qt
w=slicer.qSlicerWebWidget();w.resize(390,844);w.show();w.setUrl('http://127.0.0.1:8780/index.html')
qt.QTimer.singleShot(120000, lambda:slicer.util.exit())
