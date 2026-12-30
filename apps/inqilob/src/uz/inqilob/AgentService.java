package uz.inqilob;

import android.accessibilityservice.AccessibilityService;
import android.accessibilityservice.GestureDescription;
import android.content.Intent;
import android.content.pm.ResolveInfo;
import android.graphics.Color;
import android.graphics.Path;
import android.graphics.PixelFormat;
import android.graphics.Rect;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.provider.Settings;
import android.util.DisplayMetrics;
import android.view.Gravity;
import android.view.WindowManager;
import android.view.accessibility.AccessibilityEvent;
import android.view.accessibility.AccessibilityNodeInfo;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.TextView;
import android.widget.Toast;

import org.json.JSONArray;
import org.json.JSONObject;

import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.Callable;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.FutureTask;
import java.util.concurrent.TimeUnit;
import java.util.regex.Pattern;

/** Ekranni o'qiydi va boshqaradi. Claude har qadamda bitta amal tanlaydi. */
public class AgentService extends AccessibilityService {
    static volatile AgentService instance;
    private static final int MAX_STEPS = 30;
    private static final Pattern RISKY = Pattern.compile(
            "send|pay|buy|order|delete|remove|confirm|transfer|install|reset|format|call"
            + "|yubor|to.?la|sotib|buyurtma|o.?chir|tasdiq|o.?tkaz|qo.?ng.?iroq"
            + "|отправ|оплат|купить|заказ|удал|подтверд|перев[ео]|позвон|установ|сброс",
            Pattern.CASE_INSENSITIVE | Pattern.UNICODE_CASE);

    private final Handler main = new Handler(Looper.getMainLooper());
    private final List<AccessibilityNodeInfo> nodes = new ArrayList<>();
    private volatile Thread worker;
    private Button stop;

    @Override protected void onServiceConnected() { instance = this; }
    @Override public void onAccessibilityEvent(AccessibilityEvent e) {}
    @Override public void onInterrupt() { cancel(); }
    @Override public boolean onUnbind(Intent i) { cancel(); instance = null; return false; }

    // ---------- ishga tushirish ----------

    void demo() {
        start(() -> {
            onMain(() -> { startActivity(new Intent(Settings.ACTION_SETTINGS)
                    .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); return null; });
            Thread.sleep(2000);
            for (int i = 0; i < 3; i++) { swipe("up"); Thread.sleep(900); }
            for (int i = 0; i < 3; i++) { swipe("down"); Thread.sleep(900); }
            onMain(() -> performGlobalAction(GLOBAL_ACTION_HOME));
            say("Sinov tugadi ✅");
        });
    }

    void run(String key, String task) {
        start(() -> {
            performGlobalAction(GLOBAL_ACTION_HOME);
            Thread.sleep(1200);
            Claude claude = new Claude(key, task);
            String screen = onMain(this::readScreen);
            claude.addUserText("Buyruq: " + task + "\n\nHozirgi ekran:\n" + screen);
            for (int step = 0; step < MAX_STEPS; step++) {
                JSONArray content = claude.next();
                JSONArray results = new JSONArray();
                String said = "", finished = null;
                for (int i = 0; i < content.length(); i++) {
                    JSONObject block = content.getJSONObject(i);
                    if ("text".equals(block.optString("type"))) said = block.optString("text");
                    if (!"tool_use".equals(block.optString("type"))) continue;
                    if (Thread.currentThread().isInterrupted()) return;
                    JSONObject in = block.getJSONObject("input");
                    String name = block.getString("name"), out;
                    boolean failed = false;
                    if (name.equals("done")) {
                        finished = in.optString("message", "Tayyor");
                        out = "ok";
                    } else try {
                        out = act(name, in);
                        Thread.sleep(1100);
                    } catch (InterruptedException e) {
                        throw e;
                    } catch (Exception e) {
                        out = "Xato: " + e.getMessage();
                        failed = true;
                    }
                    results.put(new JSONObject().put("type", "tool_result")
                            .put("tool_use_id", block.getString("id"))
                            .put("content", out).put("is_error", failed));
                }
                if (finished != null) { say(finished); return; }
                if (results.length() == 0) { say(said.isEmpty() ? "Tayyor" : said); return; }
                results.put(new JSONObject().put("type", "text")
                        .put("text", "Yangi ekran:\n" + onMain(this::readScreen)));
                claude.addUser(results);
            }
            say("To'xtadim: " + MAX_STEPS + " qadamdan oshdi.");
        });
    }

    private interface Job { void run() throws Exception; }

    private synchronized void start(Job job) {
        if (worker != null) { Toast.makeText(this, "Oldingi ish hali tugamadi", Toast.LENGTH_SHORT).show(); return; }
        showStop();
        worker = new Thread(() -> {
            try { job.run(); }
            catch (InterruptedException e) { say("To'xtatildi"); }
            catch (Exception e) { say("Xato: " + e.getMessage()); }
            finally { worker = null; main.post(this::hideStop); }
        });
        worker.start();
    }

    private void cancel() {
        Thread t = worker;
        if (t != null) t.interrupt();
    }

    // ---------- ekranni o'qish ----------

    private String readScreen() {
        nodes.clear();
        StringBuilder sb = new StringBuilder();
        AccessibilityNodeInfo root = getRootInActiveWindow();
        if (root == null) return "(ekran o'qilmadi)";
        sb.append("Ilova: ").append(root.getPackageName()).append('\n');
        walk(root, sb, 0);
        return sb.toString();
    }

    private void walk(AccessibilityNodeInfo n, StringBuilder sb, int depth) {
        if (n == null || depth > 40 || nodes.size() >= 150) return;
        if (n.isVisibleToUser()) {
            String label = label(n);
            if (n.isPassword()) label = "(parol maydoni)";
            if (!label.isEmpty() || n.isClickable() || n.isEditable() || n.isScrollable()) {
                sb.append('[').append(nodes.size()).append("] ");
                String cls = String.valueOf(n.getClassName());
                sb.append(cls.substring(cls.lastIndexOf('.') + 1));
                if (!label.isEmpty()) sb.append(" \"").append(label).append('"');
                if (n.isClickable()) sb.append(" bosiladi");
                if (n.isEditable()) sb.append(" yoziladi");
                if (n.isScrollable()) sb.append(" suriladi");
                if (n.isChecked()) sb.append(" yoqilgan");
                sb.append('\n');
                nodes.add(n);
            }
        }
        for (int i = 0; i < n.getChildCount(); i++) walk(n.getChild(i), sb, depth + 1);
    }

    private static String label(AccessibilityNodeInfo n) {
        CharSequence t = n.getText(), d = n.getContentDescription();
        String s = t != null && t.length() > 0 ? t.toString() : d != null ? d.toString() : "";
        s = s.replace('\n', ' ');
        return s.length() > 80 ? s.substring(0, 80) + "…" : s;
    }

    /** Tugma va uning ichidagi yozuvlar (xavfli amalni aniqlash uchun). */
    private static String deepLabel(AccessibilityNodeInfo n, int depth) {
        if (n == null || depth > 3) return "";
        StringBuilder s = new StringBuilder(label(n));
        if (n.getViewIdResourceName() != null && depth == 0)
            s.append(' ').append(n.getViewIdResourceName().replaceAll(".*/", ""));
        for (int i = 0; i < n.getChildCount() && s.length() < 200; i++)
            s.append(' ').append(deepLabel(n.getChild(i), depth + 1));
        return s.toString().trim();
    }

    // ---------- amallar ----------

    private String act(String name, JSONObject in) throws Exception {
        switch (name) {
            case "tap": {
                AccessibilityNodeInfo n = node(in);
                String what = onMain(() -> deepLabel(n, 0));
                if ((in.optBoolean("risky") || RISKY.matcher(what).find()) && !ask("Bosaymi: \"" + what + "\"?"))
                    return "Egasi ruxsat bermadi. Bu amalni qilma.";
                onMain(() -> {
                    for (AccessibilityNodeInfo c = n; c != null; c = c.getParent())
                        if (c.isClickable() && c.performAction(AccessibilityNodeInfo.ACTION_CLICK)) return null;
                    Rect r = new Rect();
                    n.getBoundsInScreen(r);
                    Path path = new Path();
                    path.moveTo(r.exactCenterX(), r.exactCenterY());
                    gesture(path, 60);
                    return null;
                });
                return "Bosildi";
            }
            case "type_text": {
                AccessibilityNodeInfo n = node(in);
                if (n.isPassword()) return "Parol yozmayman. Egasi o'zi kiritsin.";
                Bundle b = new Bundle();
                b.putCharSequence(AccessibilityNodeInfo.ACTION_ARGUMENT_SET_TEXT_CHARSEQUENCE, in.getString("text"));
                boolean ok = onMain(() -> {
                    n.performAction(AccessibilityNodeInfo.ACTION_FOCUS);
                    return n.performAction(AccessibilityNodeInfo.ACTION_SET_TEXT, b);
                });
                return ok ? "Yozildi" : "Bu maydonga yozib bo'lmadi";
            }
            case "swipe": swipe(in.getString("direction")); return "Surildi";
            case "back": onMain(() -> performGlobalAction(GLOBAL_ACTION_BACK)); return "Orqaga";
            case "home": onMain(() -> performGlobalAction(GLOBAL_ACTION_HOME)); return "Bosh ekran";
            case "open_app": return onMain(() -> openApp(in.getString("name")));
            case "wait": Thread.sleep(2000); return "Kutildi";
            default: throw new IllegalArgumentException("noma'lum amal " + name);
        }
    }

    private AccessibilityNodeInfo node(JSONObject in) throws Exception {
        int id = in.getInt("id");
        if (id < 0 || id >= nodes.size()) throw new IllegalArgumentException("bunday raqam yo'q: " + id);
        return nodes.get(id);
    }

    private String openApp(String want) {
        Intent q = new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER);
        String w = want.toLowerCase(), best = null, bestName = null;
        List<String> all = new ArrayList<>();
        for (ResolveInfo r : getPackageManager().queryIntentActivities(q, 0)) {
            String name = r.loadLabel(getPackageManager()).toString();
            all.add(name);
            if (name.toLowerCase().equals(w) || (best == null && name.toLowerCase().contains(w))) {
                best = r.activityInfo.packageName;
                bestName = name;
            }
        }
        if (best == null) return "Topilmadi. Bor ilovalar: " + String.join(", ", all);
        startActivity(getPackageManager().getLaunchIntentForPackage(best)
                .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_CLEAR_TASK));
        return bestName + " ochildi";
    }

    private void swipe(String dir) throws Exception {
        DisplayMetrics m = getResources().getDisplayMetrics();
        float x = m.widthPixels / 2f, y = m.heightPixels / 2f;
        float dx = m.widthPixels * 0.35f, dy = m.heightPixels * 0.25f;
        Path p = new Path();
        switch (dir) {
            case "up": p.moveTo(x, y + dy); p.lineTo(x, y - dy); break;
            case "down": p.moveTo(x, y - dy); p.lineTo(x, y + dy); break;
            case "left": p.moveTo(x + dx, y); p.lineTo(x - dx, y); break;
            default: p.moveTo(x - dx, y); p.lineTo(x + dx, y);
        }
        onMain(() -> { gesture(p, 350); return null; });
    }

    private void gesture(Path p, long ms) {
        dispatchGesture(new GestureDescription.Builder()
                .addStroke(new GestureDescription.StrokeDescription(p, 0, ms)).build(), null, null);
    }

    // ---------- ustki oynalar ----------

    private WindowManager.LayoutParams overlay(int gravity) {
        WindowManager.LayoutParams lp = new WindowManager.LayoutParams(-2, -2,
                WindowManager.LayoutParams.TYPE_ACCESSIBILITY_OVERLAY,
                WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE, PixelFormat.TRANSLUCENT);
        lp.gravity = gravity;
        return lp;
    }

    private WindowManager windows() { return (WindowManager) getSystemService(WINDOW_SERVICE); }

    private void showStop() {
        stop = new Button(this);
        stop.setText("■ TO'XTAT");
        stop.setBackgroundColor(Color.RED);
        stop.setTextColor(Color.WHITE);
        stop.setOnClickListener(v -> cancel());
        windows().addView(stop, overlay(Gravity.TOP | Gravity.END));
    }

    private void hideStop() {
        if (stop != null) windows().removeView(stop);
        stop = null;
    }

    /** Egasidan ruxsat so'raydi. 60 soniyada javob bo'lmasa: yo'q. */
    private boolean ask(String question) throws InterruptedException {
        CountDownLatch latch = new CountDownLatch(1);
        boolean[] yes = {false};
        LinearLayout box = new LinearLayout(this);
        box.setOrientation(LinearLayout.VERTICAL);
        box.setBackgroundColor(0xF0202020);
        box.setPadding(40, 40, 40, 40);
        TextView t = new TextView(this);
        t.setText(question);
        t.setTextColor(Color.WHITE);
        t.setTextSize(18);
        box.addView(t);
        Button y = new Button(this), n = new Button(this);
        y.setText("HA");
        n.setText("YO'Q");
        y.setOnClickListener(v -> { yes[0] = true; latch.countDown(); });
        n.setOnClickListener(v -> latch.countDown());
        box.addView(y);
        box.addView(n);
        main.post(() -> windows().addView(box, overlay(Gravity.CENTER)));
        try { latch.await(60, TimeUnit.SECONDS); }
        finally { main.post(() -> windows().removeView(box)); }
        Thread.sleep(400);
        return yes[0];
    }

    private void say(String s) {
        main.post(() -> Toast.makeText(this, s, Toast.LENGTH_LONG).show());
    }

    private <T> T onMain(Callable<T> c) throws Exception {
        FutureTask<T> f = new FutureTask<>(c);
        main.post(f);
        return f.get(10, TimeUnit.SECONDS);
    }
}
