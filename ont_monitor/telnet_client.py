import re
import socket
import time


class TelnetClient:
    """Minimal raw-socket Telnet client (stdlib only, no telnetlib).

    Handles the Huawei ONT login flow: ``Login:`` -> ``Password:`` ->
    ``WAP>`` prompt, an optional "session to be removed" prompt when too
    many sessions are open, and entering ``SU_WAP>`` mode with ``su``
    (the display commands live there). Falls back to plain ``WAP>`` /
    generic ``>``/``#`` prompts on models without an SU mode.
    """

    def __init__(self, host, port, username, password, timeout=8):
        self.host = host
        self.port = port
        self.username = username
        self.password = password
        self.timeout = timeout
        self.sock = None
        self.buf = b""

    # -- low level -----------------------------------------------------
    def _clean(self, data):
        """Strip Telnet IAC negotiation, replying WONT/DONT."""
        out = bytearray()
        i = 0
        while i < len(data):
            if data[i] == 255 and i + 1 < len(data):
                cmd = data[i + 1]
                if cmd in (251, 252, 253, 254) and i + 2 < len(data):
                    opt = data[i + 2]
                    reply = 252 if cmd == 253 else 254 if cmd == 251 else None
                    if reply and self.sock:
                        try:
                            self.sock.sendall(bytes([255, reply, opt]))
                        except OSError:
                            pass
                    i += 3
                    continue
                if cmd == 250:  # subnegotiation until IAC SE
                    j = i + 2
                    while j + 1 < len(data) and not (
                        data[j] == 255 and data[j + 1] == 240
                    ):
                        j += 1
                    i = j + 2
                    continue
                i += 2
                continue
            out.append(data[i])
            i += 1
        return bytes(out)

    def _read_until(self, patterns, timeout):
        """Read until any regex pattern matches; return (text, matched)."""
        end = time.time() + timeout
        while True:
            text = self.buf.decode("utf-8", "ignore")
            for pat in patterns:
                if re.search(pat, text, re.I):
                    return text, pat
            if time.time() >= end:
                return text, None
            self.sock.settimeout(max(0.1, end - time.time()))
            try:
                chunk = self.sock.recv(4096)
            except socket.timeout:
                return self.buf.decode("utf-8", "ignore"), None
            if not chunk:
                return self.buf.decode("utf-8", "ignore"), None
            self.buf += self._clean(chunk)

    def _send_line(self, text):
        self.sock.sendall((text + "\r\n").encode("utf-8"))

    # -- session -------------------------------------------------------
    def connect(self):
        self.sock = socket.create_connection(
            (self.host, self.port), timeout=self.timeout
        )
        _, matched = self._read_until(
            [r"login\s*:", r"username\s*:"], self.timeout
        )
        if not matched:
            raise RuntimeError("Prompt login telnet tidak diterima")
        time.sleep(0.15)
        self.buf = b""
        self._send_line(self.username)

        _, matched = self._read_until([r"password\s*:"], self.timeout)
        if not matched:
            raise RuntimeError("Prompt password telnet tidak diterima")
        time.sleep(0.15)
        self.buf = b""
        self._send_line(self.password)

        text, matched = self._read_until(
            [
                r"SU_WAP>",
                r"WAP>",
                r"session to be removed",
                r"wrong|fail|incorrect",
            ],
            self.timeout,
        )
        if matched and "session to be removed" in matched:
            time.sleep(0.2)
            self.buf = b""
            self._send_line("1")
            text, matched = self._read_until(
                [r"SU_WAP>", r"WAP>"], self.timeout
            )

        if matched and matched == r"WAP>":
            # Display commands live in SU mode on Huawei ONTs.
            time.sleep(0.2)
            self.buf = b""
            self._send_line("su")
            _, su_matched = self._read_until([r"SU_WAP>"], 6)
            if not su_matched:
                # Model without SU mode: stay at WAP> and let the
                # parser report whatever fields it can read.
                self.buf = b""
                self._send_line("")
                self._read_until([r"WAP>", r"[>#]\s*$"], 3)
        elif not matched or "wrong" in (matched or ""):
            raise RuntimeError(
                "Login telnet gagal — cek username/password di .env"
            )
        self.buf = b""

    def cmd(self, command, timeout=6):
        self.buf = b""
        self._send_line(command)
        text, _ = self._read_until(
            [r"SU_WAP>", r"WAP>", r"[>#]\s*$"], timeout
        )
        lines = text.replace("\r", "").split("\n")
        if lines and command.strip() in lines[0]:
            lines = lines[1:]
        if lines and re.search(r"(SU_WAP>|WAP>|[>#])\s*$", lines[-1]):
            lines = lines[:-1]
        return "\n".join(lines).strip()

    def close(self):
        if self.sock:
            try:
                self._send_line("quit")
                time.sleep(0.15)
                self._send_line("quit")
                time.sleep(0.1)
            except OSError:
                pass
            try:
                self.sock.close()
            except OSError:
                pass
            self.sock = None
