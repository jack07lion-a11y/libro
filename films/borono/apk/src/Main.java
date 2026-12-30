package com.zprojects.borono;

import android.app.Activity;
import android.content.res.AssetFileDescriptor;
import android.os.Build;
import android.os.Bundle;
import android.view.View;
import android.view.WindowManager;
import android.webkit.WebChromeClient;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;
import java.io.IOException;
import java.io.InputStream;

public class Main extends Activity {
    private WebView web;
    private long backAt;

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        if (Build.VERSION.SDK_INT >= 28) {
            WindowManager.LayoutParams p = getWindow().getAttributes();
            p.layoutInDisplayCutoutMode = WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES;
            getWindow().setAttributes(p);
        }
        Server server;
        try {
            server = new Server(new Server.Source() {
                public long length(String path) throws IOException {
                    try (AssetFileDescriptor f = getAssets().openFd("web/" + path)) { return f.getLength(); }
                }
                public InputStream open(String path) throws IOException { return getAssets().open("web/" + path); }
            }, 38471);   // port o'zgarmasa, saqlangan yutuqlar ham o'zgarmaydi
        } catch (IOException e) {
            Toast.makeText(this, "O'yin ochilmadi: " + e.getMessage(), Toast.LENGTH_LONG).show();
            finish();
            return;
        }
        server.start();
        web = new WebView(this);
        web.setBackgroundColor(0xFF000000);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setUseWideViewPort(true);
        s.setTextZoom(100);
        web.setWebViewClient(new WebViewClient());
        web.setWebChromeClient(new WebChromeClient());
        setContentView(web);
        web.loadUrl("http://127.0.0.1:" + server.port() + "/?apk");
    }

    private void js(String code) { if (web != null) web.evaluateJavascript(code, null); }

    @Override public void onWindowFocusChanged(boolean focus) {
        super.onWindowFocusChanged(focus);
        if (focus) getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
                | View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
                | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
    }

    @Override protected void onPause() {
        js("window.toxta&&toxta()");
        if (web != null) web.onPause();
        super.onPause();
    }

    @Override protected void onResume() {
        super.onResume();
        if (web != null) web.onResume();
        js("window.davom&&davom()");
    }

    /** "Orqaga": avval o'yin ichida orqaga, bo'lmasa ikki marta bosib chiqish. */
    @Override public void onBackPressed() {
        if (web == null) { finish(); return; }
        web.evaluateJavascript("!!(window.orqaga&&orqaga())", v -> {
            if ("true".equals(v)) return;
            long now = System.currentTimeMillis();
            if (now - backAt < 2000) finish();
            else Toast.makeText(this, "Chiqish uchun yana bir marta bosing", Toast.LENGTH_SHORT).show();
            backAt = now;
        });
    }

    @Override protected void onDestroy() {
        if (web != null) web.destroy();
        web = null;
        super.onDestroy();
    }
}
