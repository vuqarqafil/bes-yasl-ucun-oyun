package az.ravin.ferma;

import android.Manifest;
import android.app.Activity;
import android.content.pm.PackageManager;
import android.graphics.Color;
import android.media.AudioManager;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.view.View;
import android.view.WindowManager;
import android.webkit.JavascriptInterface;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.PermissionRequest;
import android.webkit.WebChromeClient;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import java.io.IOException;

public class MainActivity extends Activity {
    // Bütün fayllar tətbiqin içindən verilir; internet icazəsi yoxdur.
    private static final String HOST = "ravin.local";
    private WebView web;

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        setVolumeControlStream(AudioManager.STREAM_MUSIC);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        if (Build.VERSION.SDK_INT >= 28)
            getWindow().getAttributes().layoutInDisplayCutoutMode = WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES;
        open();
    }

    private void open() {
        web = new WebView(this);
        web.setBackgroundColor(Color.rgb(143, 212, 255));
        web.getSettings().setJavaScriptEnabled(true);
        web.getSettings().setDomStorageEnabled(true);
        web.getSettings().setMediaPlaybackRequiresUserGesture(false);
        web.getSettings().setTextZoom(100);
        web.addJavascriptInterface(new App(), "App");
        web.setOverScrollMode(View.OVER_SCROLL_NEVER);
        web.setLongClickable(false);
        web.setOnLongClickListener(v -> true);
        web.setHapticFeedbackEnabled(false);
        // Mikrofon yalnız valideyn bölməsində səs yazmaq üçündür; yazı cihazdan kənara çıxmır.
        web.setWebChromeClient(new WebChromeClient() {
            @Override public void onPermissionRequest(PermissionRequest q) {
                boolean mic = HOST.equals(q.getOrigin().getHost()) && q.getResources().length == 1
                    && PermissionRequest.RESOURCE_AUDIO_CAPTURE.equals(q.getResources()[0]);
                if (!mic) { q.deny(); return; }
                if (checkSelfPermission(Manifest.permission.RECORD_AUDIO) == PackageManager.PERMISSION_GRANTED) { q.grant(q.getResources()); return; }
                if (pending != null) pending.deny();
                pending = q;
                requestPermissions(new String[]{Manifest.permission.RECORD_AUDIO}, 1);
            }
            @Override public void onPermissionRequestCanceled(PermissionRequest q) { if (q == pending) pending = null; }
        });
        web.setWebViewClient(new WebViewClient() {
            @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest q) {
                Uri u = q.getUrl();
                if (!HOST.equals(u.getHost())) return null;
                String p = u.getPath() == null || u.getPath().equals("/") ? "index.html" : u.getPath().substring(1);
                try {
                    return new WebResourceResponse(mime(p), p.endsWith(".html") || p.endsWith(".js") ? "utf-8" : null, getAssets().open("www/" + p));
                } catch (IOException e) {
                    return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", null, null);
                }
            }
            @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest q) {
                return !HOST.equals(q.getUrl().getHost());
            }
            // Yaddaş çatmayanda sistem WebView prosesini bağlaya bilər — oyunu yenidən açırıq.
            @Override public boolean onRenderProcessGone(WebView v, android.webkit.RenderProcessGoneDetail d) {
                v.destroy();
                open();
                return true;
            }
        });
        setContentView(web);
        web.loadUrl("https://" + HOST + "/");
    }

    private PermissionRequest pending;
    @Override public void onRequestPermissionsResult(int code, String[] names, int[] results) {
        if (pending == null) return;
        if (results.length > 0 && results[0] == PackageManager.PERMISSION_GRANTED) pending.grant(pending.getResources()); else pending.deny();
        pending = null;
    }

    static String mime(String p) {
        if (p.endsWith(".html")) return "text/html";
        if (p.endsWith(".js")) return "text/javascript";
        if (p.endsWith(".svg")) return "image/svg+xml";
        if (p.endsWith(".mp3")) return "audio/mpeg";
        if (p.endsWith(".ogg")) return "audio/ogg";
        if (p.endsWith(".woff2")) return "font/woff2";
        if (p.endsWith(".webp")) return "image/webp";
        if (p.endsWith(".json")) return "application/json";
        return "application/octet-stream";
    }

    @Override public void onWindowFocusChanged(boolean focus) {
        super.onWindowFocusChanged(focus);
        if (focus) getWindow().getDecorView().setSystemUiVisibility(
            View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN
            | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
            | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
    }

    @Override protected void onPause() {
        web.evaluateJavascript("window.onHide&&onHide()", null);
        super.onPause();
    }

    @Override protected void onResume() {
        super.onResume();
        web.evaluateJavascript("window.onShow&&onShow()", null);
    }

    // "Geri" düyməsi oyunun öz çıxış sualını açır; sual açıq ikən oyuna qaytarır.
    @Override public void onBackPressed() { web.evaluateJavascript("window.onBack&&onBack()", null); }

    // Oyunun çıxış düyməsi buranı çağırır.
    private class App {
        @JavascriptInterface public void exit() { runOnUiThread(() -> finishAndRemoveTask()); }
    }

    @Override protected void onDestroy() { web.destroy(); super.onDestroy(); }
}
