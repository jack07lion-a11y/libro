package uz.inqilob;

import android.app.Activity;
import android.content.Intent;
import android.content.SharedPreferences;
import android.os.Bundle;
import android.provider.Settings;
import android.speech.RecognizerIntent;
import android.text.InputType;
import android.view.View;
import android.widget.*;
import java.util.ArrayList;

public class MainActivity extends Activity {
    private EditText key, task;
    private SharedPreferences prefs;

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        prefs = getSharedPreferences("p", MODE_PRIVATE);
        LinearLayout box = new LinearLayout(this);
        box.setOrientation(LinearLayout.VERTICAL);
        int p = (int) (20 * getResources().getDisplayMetrics().density);
        box.setPadding(p, p * 2, p, p);

        text(box, "INQILOB", 30);
        text(box, "1) Ruxsatni yoqing: Maxsus imkoniyatlar → Inqilob.", 15);
        button(box, "Ruxsat sozlamalarini ochish",
                v -> startActivity(new Intent(Settings.ACTION_ACCESSIBILITY_SETTINGS)));
        text(box, "2) Sinov (kalit kerak emas): Sozlamalarni ochib, ekranni suradi.", 15);
        button(box, "SINOV", v -> { if (ready()) AgentService.instance.demo(); });
        text(box, "3) Claude API kaliti:", 15);
        key = field(box, "sk-ant-…");
        key.setInputType(InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_VARIATION_PASSWORD);
        key.setText(prefs.getString("key", ""));
        text(box, "4) Buyruq:", 15);
        task = field(box, "Masalan: Soatni och va ertalab 7 ga budilnik qo'y");
        button(box, "🎤 Ovoz bilan aytish", v -> listen());
        button(box, "BAJAR", v -> {
            String k = key.getText().toString().trim(), t = task.getText().toString().trim();
            prefs.edit().putString("key", k).apply();
            if (k.isEmpty() || t.isEmpty()) { toast("Kalit va buyruqni yozing"); return; }
            if (ready()) AgentService.instance.run(k, t);
        });
        ScrollView s = new ScrollView(this);
        s.addView(box);
        setContentView(s);
    }

    private boolean ready() {
        if (AgentService.instance != null) return true;
        toast("Avval ruxsatni yoqing (1-qadam)");
        return false;
    }

    private void listen() {
        Intent i = new Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH)
                .putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
                .putExtra(RecognizerIntent.EXTRA_LANGUAGE, "uz-UZ");
        try { startActivityForResult(i, 1); }
        catch (Exception e) { toast("Telefonda ovoz tanish xizmati yo'q"); }
    }

    @Override protected void onActivityResult(int req, int res, Intent data) {
        if (req != 1 || data == null) return;
        ArrayList<String> r = data.getStringArrayListExtra(RecognizerIntent.EXTRA_RESULTS);
        if (r != null && !r.isEmpty()) task.setText(r.get(0));
    }

    private void text(LinearLayout box, String s, int size) {
        TextView t = new TextView(this);
        t.setText(s);
        t.setTextSize(size);
        t.setPadding(0, 24, 0, 8);
        box.addView(t);
    }
    private void button(LinearLayout box, String s, View.OnClickListener l) {
        Button b = new Button(this);
        b.setText(s);
        b.setOnClickListener(l);
        box.addView(b);
    }
    private EditText field(LinearLayout box, String hint) {
        EditText e = new EditText(this);
        e.setHint(hint);
        box.addView(e);
        return e;
    }
    private void toast(String s) { Toast.makeText(this, s, Toast.LENGTH_LONG).show(); }
}
