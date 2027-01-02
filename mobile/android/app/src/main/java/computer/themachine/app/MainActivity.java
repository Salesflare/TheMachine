package computer.themachine.app;

import android.content.Intent;
import android.content.pm.PackageManager;
import android.os.Bundle;
import android.webkit.WebView;
import androidx.activity.OnBackPressedCallback;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {

    private static final String SETTLED = "machine_settled";
    static boolean onScreen; // for AssistActivity, which covers it without stopping it

    @Override
    public void onCreate(Bundle savedInstanceState) {
        // Android keeps the intent the app was first opened with and gives it again when it opens the app anew (its
        // process ended in the background, or from the recent apps): a notification tapped or a page shared yesterday.
        // One that never reached the dashboard is still taken.
        boolean again = savedInstanceState != null ? savedInstanceState.getBoolean(SETTLED)
            : (getIntent().getFlags() & Intent.FLAG_ACTIVITY_LAUNCHED_FROM_HISTORY) != 0;
        if (again) setIntent(new Intent(Intent.ACTION_MAIN));
        registerPlugin(MachineShellPlugin.class);
        super.onCreate(savedInstanceState);
        ((MachineShellPlugin) bridge.getPlugin("MachineShell").getInstance()).attach();
        // Back first closes the dashboard's open dialog or sheet (machineBack, dashboard/shell-back.js), then goes back in
        // the Machine's pages (a closed drawer, the view before); from the first page it leaves the app. Opened by the
        // assistant gesture, it ends that and leaves the app at once (machineAssistBack, dashboard/assist.js)
        getOnBackPressedDispatcher().addCallback(this, new OnBackPressedCallback(true) {
            @Override
            public void handleOnBackPressed() {
                WebView webView = bridge.getWebView();
                webView.evaluateJavascript("window.machineAssistBack&&machineAssistBack()?2:!!(window.machineBack&&window.machineBack())", closed -> {
                    if ("true".equals(closed)) return;
                    if ("2".equals(closed)) {
                        moveTaskToBack(true);
                        return;
                    }
                    if (webView.canGoBack()) webView.goBack();
                    else moveTaskToBack(true);
                });
            }
        });
    }

    @Override
    public void onSaveInstanceState(Bundle out) {
        super.onSaveInstanceState(out);
        if (bridge == null) return;
        out.putBoolean(SETTLED, ((MachineShellPlugin) bridge.getPlugin("MachineShell").getInstance()).settled());
    }

    @Override
    public void onStart() {
        super.onStart();
        onScreen = true;
    }

    @Override
    public void onStop() {
        super.onStop();
        onScreen = false;
        WearSync.onLeft(this);
    }

    @Override
    public void onResume() {
        super.onResume();
        MachinePushService.seen(this); // what the notifications counted is on screen now
        NoticePress.flush(this); // a press on a notification that still waits
        ((MachineShellPlugin) bridge.getPlugin("MachineShell").getInstance()).notesBack(); // back from notification access
    }

    @Override
    public void onRequestPermissionsResult(int requestCode, String[] permissions, int[] grantResults) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults);
        if (requestCode == MachineShellPlugin.ASK_PUSH) {
            boolean granted = grantResults.length > 0 && grantResults[0] == PackageManager.PERMISSION_GRANTED;
            ((MachineShellPlugin) bridge.getPlugin("MachineShell").getInstance()).pushAnswered(granted);
        } else if (requestCode == MachineShellPlugin.ASK_CALLS) { // the call log (CallLogReader)
            boolean granted = grantResults.length > 0 && grantResults[0] == PackageManager.PERMISSION_GRANTED;
            ((MachineShellPlugin) bridge.getPlugin("MachineShell").getInstance()).callsAnswered(granted);
        }
    }
}
