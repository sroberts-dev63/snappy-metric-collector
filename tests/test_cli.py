from metric_collector.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_8d8db6():
    raw = [" nord ", "vertex\n", "  ", "ledger"]
    assert process_data(raw) == ["nord", "vertex", "ledger"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ","
    assert run_diagnostic(verbose=False) == 0
