from setuptools import setup
from pybind11.setup_helpers import Pybind11Extension, build_ext

setup(
    name = "cycles",
    ext_modules = [Pybind11Extension("cycles", ["cycles.cpp"])],
    cmdclass = {"build_ext": build_ext},
)