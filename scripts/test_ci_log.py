"""Offline CLI checks. Run with python3 scripts/test_ci_log.py."""

import os
from pathlib import Path
import random
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().with_name("ci-log")


class LogTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.directory = Path(tmp.name)
        gh = self.directory / "gh"
        gh.write_text("""#!/bin/sh
test "$GH_PROMPT_DISABLED:$GH_PAGER:$NO_COLOR" = "1:cat:1" || exit 10
printf '%s\\n' "$@" >args
printf '\\033]0;untrusted\\007diagnostic' >&2
/bin/cat data
exit "$STATUS"
""")
        gh.chmod(0o755)

    def start(self, *args, data=b"", status=0):
        (self.directory / "data").write_bytes(data)
        return subprocess.Popen(
            [sys.executable, "-I", SCRIPT, *args],
            cwd=self.directory, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            env=dict(os.environ, PATH=str(self.directory), STATUS=str(status)),
        )

    def invoke(self, *args, **kwargs):
        with self.start(*args, **kwargs) as proc:
            stdout, stderr = proc.communicate(timeout=10)
            return subprocess.CompletedProcess(proc.args, proc.returncode, stdout, stderr)

    def args(self):
        return (self.directory / "args").read_text().splitlines()

    def test_run(self):
        result = self.invoke("-R", "club/tool", "12", data=(
            b"test\t\x1b[1;31mFailed\x1b[0m \x00\x08\x7f"
            b"\x1b]8;;https://example.test\x1b\\link\x1b]8;;\x07\n"
            + "café\u202e\u2066\u009b0m\u009dtitle\u009c\n".encode()
        ))
        self.assertEqual(result.returncode, 0)
        self.assertEqual(self.args(), ["run", "view", "--log-failed", "--repo", "club/tool", "12"])
        self.assertEqual(result.stdout, "test  Failed link\ncafé\n".encode())
        self.assertEqual(result.stderr, b"")

    def test_job_and_split_controls(self):
        prefix = b"A" * 65535
        result = self.invoke("--job", "45", data=(
            prefix + b"\x1b]52;c;abc\ndef\x1b\\\x1bPhidden\x1b\\"
            b"\x9b31merror\x9b0m\x9dtitle\x9c\xff\n\x1b]open"
        ))
        self.assertEqual(result.returncode, 0)
        self.assertEqual(self.args(), ["run", "view", "--log-failed", "--job", "45"])
        self.assertEqual(result.stdout, prefix + b"error\n")
        self.assertEqual(result.stderr, b"")

    def test_plain_output_with_arbitrary_bytes(self):
        data = (b"one\rtwo\r\n\x1b^canary\x1b\\\x1bXcanary\x9c\x1b_canary\x1b\\"
                + "文é\n".encode() + bytes(range(256)) + random.Random(5).randbytes(524288))
        result = self.invoke("--job", "45", "--repo", "club/tool", data=data)
        self.assertEqual(result.returncode, 0)
        self.assertFalse(result.stderr)
        output = result.stdout.decode()
        self.assertTrue(output.startswith("one\ntwo\n文é\n"))
        self.assertTrue(all(c == "\n" or c.isprintable() for c in output))

    def test_short_reader(self):
        with self.start("--job", "45", data=b"failure\n" * 131072) as proc:
            self.assertEqual(proc.stdout.readline(), b"failure\n")
            proc.stdout.close()
            proc.wait(timeout=10)
            self.assertNotIn(b"Traceback", proc.stderr.read())

    def test_missing_gh(self):
        (self.directory / "gh").unlink()
        result = self.invoke("45")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(result.stdout)
        self.assertIn(b"requires gh", result.stderr)
        self.assertNotIn(b"Traceback", result.stderr)

    def test_failure(self):
        result = self.invoke("123", status=4)
        self.assertEqual(result.returncode, 4)
        self.assertFalse(result.stdout)
        self.assertNotIn(b"diagnostic", result.stderr)
        self.assertNotIn(b"\x1b", result.stderr)

    def test_invalid_target(self):
        for args in [(), ("0",), ("5", "--job", "8"), ("--job", "bad"), ("-R", "../foo", "3"),
                     ("-R", "club/.", "45"), ("-R", "club/..", "45"), ("--bad\x1b[31m",)]:
            result = self.invoke(*args)
            self.assertNotEqual(result.returncode, 0, args)
            self.assertNotIn(b"\x1b", result.stderr)
        self.assertFalse((self.directory / "args").exists())


if __name__ == "__main__":
    unittest.main()
