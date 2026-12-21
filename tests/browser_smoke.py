"""Run the standalone page in real Chromium using a loopback-only test server."""
import functools
import http.server
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import threading

ROOT = Path(__file__).resolve().parents[1]
HARNESS = """<!doctype html><html><body>
<iframe id="demo" height="800"></iframe>
<pre id="result">PENDING</pre>
<script>
const frame = document.getElementById("demo");
frame.onload = () => {
  const out = document.getElementById("result");
  try {
    const doc = frame.contentDocument;
    const check = (ok, message) => { if (!ok) throw Error(message); };
    check(doc.title.includes("Prototype Lab"), "title");
    const buttons = [...doc.querySelectorAll("[data-step]")];
    check(buttons.length === 3, "control count");
    const patterns = [/feature branch/i, /pull request/i, /merge/i];
    buttons.forEach((button, i) => {
      button.focus();
      check(doc.activeElement === button, "focus " + i);
      button.click();
      check(patterns[i].test(doc.getElementById("stage-description").textContent), "description " + i);
      buttons.forEach((other, j) => check(other.getAttribute("aria-pressed") === String(i === j), "pressed " + i + "/" + j));
    });
    check(doc.documentElement.scrollWidth <= frame.clientWidth, "horizontal overflow");
    out.textContent = "BROWSER_SMOKE_PASS";
  } catch (error) {
    out.textContent = "BROWSER_SMOKE_FAIL: " + error.message;
  }
};
frame.src = "/index.html";
</script></body></html>"""


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def main():
    browser = os.environ.get("CHROME_BIN") or next(
        (p for name in ("google-chrome", "chromium", "chromium-browser")
         if (p := shutil.which(name))), None
    )
    if not browser:
        raise SystemExit("Install Chromium or set CHROME_BIN to its executable.")
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        shutil.copy(ROOT / "docs/index.html", root / "index.html")
        handler = functools.partial(QuietHandler, directory=str(root))
        with http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                for width in (375, 1280):
                    (root / "harness.html").write_text(
                        HARNESS.replace('height="800"', f'width="{width}" height="800"'),
                        encoding="utf-8",
                    )
                    profile = root / f"profile-{width}"
                    result = subprocess.run([
                        browser, "--headless", "--no-sandbox", "--disable-gpu",
                        "--disable-dev-shm-usage", "--disable-background-networking",
                        f"--user-data-dir={profile}", "--virtual-time-budget=5000",
                        "--dump-dom", f"http://127.0.0.1:{server.server_port}/harness.html",
                    ], capture_output=True, text=True, timeout=45)
                    # Look for the result element, excluding the script source.
                    if result.returncode or '<pre id="result">BROWSER_SMOKE_PASS</pre>' not in result.stdout:
                        raise SystemExit(f"Browser smoke test failed at {width}px: {result.stderr[-1200:]}\n{result.stdout[-2000:]}")
                    print(f"Chromium smoke test passed at {width}px")
            finally:
                server.shutdown()


if __name__ == "__main__":
    main()
