import subprocess
import sys
from pathlib import Path


def test_logger_reads_log_level_from_dotenv(tmp_path, monkeypatch):
    source = Path(__file__).resolve().parents[2] / "src"
    monkeypatch.setenv("PYTHONPATH", str(source))
    monkeypatch.delenv("LOG_LEVEL", raising=False)
    (tmp_path / ".env").write_text("LOG_LEVEL=ERROR\n", encoding="utf-8")

    result = subprocess.run(
        [
            sys.executable,
            "-c",
            "from ai_ticket_agent.monitoring.logger import logger; "
            "logger.info('info_test'); logger.error('error_test')",
        ],
        cwd=tmp_path,
        check=True,
        capture_output=True,
        text=True,
        timeout=10,
    )

    assert "error_test" in result.stdout
    assert "info_test" not in result.stdout
