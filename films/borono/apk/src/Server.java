package com.zprojects.borono;

import java.io.*;
import java.net.*;

/** O'yin fayllarini faqat telefon ichida (127.0.0.1) beradigan mayda server. Video uchun Range bor. */
public class Server extends Thread {
    public interface Source { long length(String path) throws IOException; InputStream open(String path) throws IOException; }
    private final Source src;
    private final ServerSocket sock;

    public Server(Source src, int port) throws IOException {
        this.src = src;
        ServerSocket s;
        InetAddress me = InetAddress.getByName("127.0.0.1");
        try { s = new ServerSocket(port, 64, me); } catch (IOException e) { s = new ServerSocket(0, 64, me); }
        sock = s;
        setDaemon(true);
    }

    public int port() { return sock.getLocalPort(); }

    @Override public void run() {
        while (!sock.isClosed()) {
            try {
                final Socket c = sock.accept();
                new Thread(() -> serve(c)).start();
            } catch (IOException e) { return; }
        }
    }

    private static String type(String p) {
        if (p.endsWith(".html")) return "text/html; charset=utf-8";
        if (p.endsWith(".js")) return "text/javascript; charset=utf-8";
        if (p.endsWith(".json")) return "application/json";
        if (p.endsWith(".webp")) return "image/webp";
        if (p.endsWith(".jpg")) return "image/jpeg";
        if (p.endsWith(".mp3")) return "audio/mpeg";
        if (p.endsWith(".mp4")) return "video/mp4";
        if (p.endsWith(".ttf")) return "font/ttf";
        return "application/octet-stream";
    }

    private void serve(Socket c) {
        try (Socket s = c) {
            s.setSoTimeout(15000);
            BufferedReader in = new BufferedReader(new InputStreamReader(s.getInputStream(), "ISO-8859-1"));
            String first = in.readLine();
            if (first == null) return;
            String range = null, line;
            while ((line = in.readLine()) != null && !line.isEmpty())
                if (line.regionMatches(true, 0, "Range:", 0, 6)) range = line.substring(6).trim();
            OutputStream out = new BufferedOutputStream(s.getOutputStream(), 65536);
            String[] part = first.split(" ");
            String path = part.length > 1 ? part[1] : "/";
            int q = path.indexOf('?');
            if (q >= 0) path = path.substring(0, q);
            path = path.equals("/") ? "index.html" : path.substring(1);
            long len;
            try {
                if (path.contains("..")) throw new IOException("yo'q");
                len = src.length(path);
            } catch (IOException e) {
                out.write("HTTP/1.1 404 Not Found\r\nContent-Length: 0\r\nConnection: close\r\n\r\n".getBytes("US-ASCII"));
                out.flush();
                return;
            }
            long from = 0, to = len - 1;
            boolean partial = false;
            if (range != null && range.startsWith("bytes=")) {
                String[] r = range.substring(6).split(",")[0].split("-", -1);
                try {
                    if (r[0].isEmpty()) from = Math.max(0, len - Long.parseLong(r[1]));
                    else {
                        from = Long.parseLong(r[0]);
                        if (r.length > 1 && !r[1].isEmpty()) to = Math.min(len - 1, Long.parseLong(r[1]));
                    }
                    partial = from <= to;
                } catch (RuntimeException ignored) { }
                if (!partial) { from = 0; to = len - 1; }
            }
            long n = to - from + 1;
            String head = "HTTP/1.1 " + (partial ? "206 Partial Content" : "200 OK")
                    + "\r\nContent-Type: " + type(path) + "\r\nContent-Length: " + n
                    + (partial ? "\r\nContent-Range: bytes " + from + "-" + to + "/" + len : "")
                    + "\r\nAccept-Ranges: bytes\r\nCache-Control: no-store\r\nConnection: close\r\n\r\n";
            out.write(head.getBytes("US-ASCII"));
            if (!"HEAD".equals(part[0])) {
                try (InputStream f = src.open(path)) {
                    long skip = from;
                    while (skip > 0) { long k = f.skip(skip); if (k <= 0) return; skip -= k; }
                    byte[] buf = new byte[65536];
                    while (n > 0) {
                        int k = f.read(buf, 0, (int) Math.min(buf.length, n));
                        if (k < 0) break;
                        out.write(buf, 0, k);
                        n -= k;
                    }
                }
            }
            out.flush();
        } catch (IOException ignored) {
            // o'yin so'rovni o'zi uzishi mumkin (video o'tkazilganda)
        }
    }
}
