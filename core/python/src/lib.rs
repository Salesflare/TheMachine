//! The core as a Python module. Other threads of the app go on while it computes (`detach` lets go of Python's lock).
use pyo3::exceptions::PyValueError;
use pyo3::prelude::*;
use pyo3::types::PyBytes;

#[pyclass]
struct Vectors(machine_core::Vectors);

#[pymethods]
impl Vectors {
    #[new]
    fn new(dims: usize) -> PyResult<Self> {
        machine_core::Vectors::new(dims).map(Self).ok_or_else(|| PyValueError::new_err("dims"))
    }

    fn add(&mut self, rows: &[u8]) -> PyResult<()> {
        self.0.add(rows).then_some(()).ok_or_else(|| PyValueError::new_err("not whole vectors"))
    }

    fn count(&self) -> usize {
        self.0.count()
    }

    /// The sums as little-endian 32-bit numbers: memoryview(...).cast('i') reads them without a copy.
    fn scores<'py>(&self, py: Python<'py>, probe: &[u8]) -> PyResult<Bound<'py, PyBytes>> {
        let probe: Vec<i8> = probe.iter().map(|b| *b as i8).collect();
        let found = py.detach(|| self.0.scores(&probe)).ok_or_else(|| PyValueError::new_err("dims"))?;
        let bytes: Vec<u8> = found.iter().flat_map(|s| s.to_le_bytes()).collect();
        Ok(PyBytes::new(py, &bytes))
    }

    fn best(&self, py: Python<'_>, probe: &[u8], most: usize) -> PyResult<Vec<(u32, i32)>> {
        let probe: Vec<i8> = probe.iter().map(|b| *b as i8).collect();
        py.detach(|| self.0.best(&probe, most)).ok_or_else(|| PyValueError::new_err("dims"))
    }
}

#[pyfunction]
fn fold(text: &str) -> String {
    machine_core::fold(text)
}

#[pyfunction]
fn nearest(py: Python<'_>, codes: &[u8], probe: &[u8], skip: &[u8], keep: usize) -> Vec<(u32, u32)> {
    py.detach(|| machine_core::scan::nearest(codes, probe, skip, keep))
}

#[pyfunction]
fn fold_all(py: Python<'_>, texts: Vec<String>) -> Vec<String> {
    py.detach(|| texts.iter().map(|t| machine_core::fold(t)).collect())
}

/// Breaks on purpose, to see what the app gets: an exception, not the end of the app.
#[pyfunction]
fn broken() {
    panic!("on purpose");
}

#[pymodule(name = "machine_core")]
fn everything(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<Vectors>()?;
    m.add_function(wrap_pyfunction!(fold, m)?)?;
    m.add_function(wrap_pyfunction!(fold_all, m)?)?;
    m.add_function(wrap_pyfunction!(nearest, m)?)?;
    m.add_function(wrap_pyfunction!(broken, m)?)?;
    m.add("__version__", env!("CARGO_PKG_VERSION"))
}
