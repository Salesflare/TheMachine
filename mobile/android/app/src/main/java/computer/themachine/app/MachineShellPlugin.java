package computer.themachine.app;

import android.Manifest;
import android.app.Activity;
import android.app.role.RoleManager;
import android.content.ContentResolver;
import android.content.pm.PackageManager;
import android.content.pm.ResolveInfo;
import android.provider.Settings;
import androidx.core.app.ActivityCompat;
import androidx.core.content.ContextCompat;
import android.content.ActivityNotFoundException;
import android.content.ClipData;
import android.content.ContentValues;
import android.os.Build;
import android.provider.MediaStore;
import android.webkit.MimeTypeMap;
import android.webkit.PermissionRequest;
import android.webkit.URLUtil;
import android.webkit.ValueCallback;
import android.widget.Toast;
import androidx.activity.result.ActivityResultLauncher;
import androidx.activity.result.contract.ActivityResultContracts;
import androidx.core.content.FileProvider;
import androidx.core.app.NotificationManagerCompat;
import androidx.webkit.JavaScriptReplyProxy;
import androidx.webkit.WebViewCompat;
import com.google.firebase.messaging.FirebaseMessaging;
import androidx.webkit.WebViewFeature;
import com.getcapacitor.Bridge;
import com.getcapacitor.BridgeWebChromeClient;
import com.getcapacitor.util.PermissionHelper;
import java.io.File;
import java.io.FileOutputStream;
import java.io.OutputStream;
import java.util.Collections;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.database.Cursor;
import android.net.Uri;
import android.provider.OpenableColumns;
import android.util.Base64;
import android.webkit.WebView;
import androidx.browser.customtabs.CustomTabsIntent;
import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.WebViewListener;
import com.getcapacitor.annotation.CapacitorPlugin;
import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.Inet4Address;
import java.net.Inet6Address;
import java.net.InetAddress;
import java.net.URI;
import java.net.URISyntaxException;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.security.SecureRandom;
import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import java.util.Locale;
import java.util.regex.Pattern;
import org.json.JSONArray;
import org.json.JSONException;
import org.json.JSONObject;

/**
 * The app's whole native part on Android (mobile/README.md): where the owner's Machine is, the account's sign-in in the
 * system browser (Custom Tab, so passkeys and the phone's own unlock work), which pages the app's WebView may open,
 * push tokens and the share sheet. What it does inside the Machine's page is www/inject.js, the same on iOS.
 *
 * Only the app's own start page (https://localhost) may change the saved Machine or start a sign-in: the Machine's
 * page, or anything it links to, never can.
 */
@CapacitorPlugin(name = "MachineShell")
public class MachineShellPlugin extends Plugin {

    static final String HOSTED = UploadHost.HOSTED;
    static final String ZONE = "themachine.computer";
    /** The names right under ZONE the cloud serves itself: never a self-hosted Machine's. Same as www/machine-url.js. */
    static final List<String> CLOUD_NAMES = java.util.Arrays.asList("www", "app", "mcp", "api", "network", "network2", "relay", "mail");
    static final int OWN_PORT = 8443;
    static final String SCHEME = "computer.themachine.app";
    static final String GMAIL_HOST = "mail.google.com", GMAIL_APP = "com.google.android.gm";
    private static final String PREFS = "machine_shell";
    private static final Pattern LABEL = UploadHost.LABEL;
    private static final Pattern TOKEN = Pattern.compile("[A-Za-z0-9_-]{20,100}");
    private static final Pattern TAG = Pattern.compile("[A-Za-z0-9_-]{1,64}");
    private static final long SIGNIN_TTL = 10 * 60 * 1000L;
    private static final int SHARE_FILES = 5;
    private static final long SHARE_BYTES = 10L * 1024 * 1024;

    /** Whether the page in the WebView can take a share now: the signed-in dashboard, not a page that says the Machine is
     *  starting, nor a dashboard whose sign-in ran out (it reloads for a new one). The same probe as the iOS app's. */
    static final String TAKES_SHARE = "typeof window.machineShare==='function'&&(typeof csrfLive==='undefined'||!!csrfLive)";
    private static final int SHARE_TRIES = 120; // half a second apart, while its page is in

    private final ArrayDeque<JSONObject> shares = new ArrayDeque<>(); // oldest first, until the dashboard takes them
    private int sharesReading;
    private boolean handing;
    private String pendingTag;
    private boolean pendingCard;
    private String pendingPlace; // a link's #card= or #chat= (AppLink), or #connect= (connected), for when the saved Machine's page is in
    private long assistAt; // the assistant gesture (AssistActivity) that still waits for the Machine's page
    private boolean assistHere;
    private static final long ASSIST_TTL = 60 * 1000L; // later, after a sign-in say, nobody expects the microphone any more
    private String injectSource;
    private boolean signingOut;
    final MicGate micGate = new MicGate();
    final MicGate cameraGate = new MicGate(MicOrigin.VIDEO);

    @Override
    public void load() {
        handleIntent(getActivity().getIntent());
        NotificationReader.reattach(getContext()); // Android may have let go of it since the app last ran
        CallLogReader.revive(getContext()); // calls only: no listener reconnect sets their jobs again
    }

    /**
     * From MainActivity once the bridge is built: Capacitor sets a bridge's page listeners after its plugins load, so
     * one added in load() is dropped and the Machine's page would never get www/inject.js (push, share, a tapped
     * notification). Also the page's microphone (only for the Machine itself) and its downloads.
     */
    void attach() {
        bridge.addWebViewListener(
            new WebViewListener() {
                @Override
                public void onPageLoaded(WebView webView) {
                    if (signingOut && machine() == null && onStartPage()) {
                        webView.clearHistory();
                        signingOut = false;
                    }
                    onMachinePage(webView.getUrl());
                }
            }
        );
        WebView webView = bridge.getWebView();
        webView.setWebChromeClient(new MachineChrome(bridge, this));
        webView.setDownloadListener((url, userAgent, disposition, mime, length) -> onDownload(url, disposition, mime));
        ensureFiles();
    }

    /** The saved Machine's origin, "https://host[:port]", or null. */
    String machineOrigin() {
        String saved = machine();
        if (saved == null) return null;
        Uri m = Uri.parse(saved);
        return "https://" + m.getHost() + (m.getPort() == -1 ? "" : ":" + m.getPort());
    }

    /** Whether a page's origin is the saved Machine's (scheme, host and port). */
    boolean isMachine(Uri origin) {
        return origin != null && MicOrigin.same(machineOrigin(), origin.getScheme(), origin.getHost(), origin.getPort());
    }

    /**
     * The WebView's microphone and camera: only for the Machine's own main frame, and each alone (MicGate, MicOrigin); this
     * client asks the phone for RECORD_AUDIO or CAMERA itself, on the press that needs it, and never hands the request to
     * Capacitor's. A No to the microphone the phone won't ask again for (a second No, or no question shown at all) is
     * kept, for micState.
     */
    static class MachineChrome extends BridgeWebChromeClient {
        private final MachineShellPlugin shell;
        private final ActivityResultLauncher<String> cameraPermission;
        private final ActivityResultLauncher<Intent> camera;
        private final ActivityResultLauncher<Intent> pictures;
        private final ActivityResultLauncher<String> viewPermission;
        private final ActivityResultLauncher<String> micPermission;
        private long micAsked;
        private ValueCallback<Uri[]> captureCallback;
        private File captureFile;
        private Uri captureUri;
        private boolean captureVideo;

        MachineChrome(Bridge bridge, MachineShellPlugin shell) {
            super(bridge);
            this.shell = shell;
            cameraPermission = bridge.registerForActivityResult(new ActivityResultContracts.RequestPermission(), granted -> {
                if (granted) launchCapture();
                else pickInstead();
            });
            camera = bridge.registerForActivityResult(new ActivityResultContracts.StartActivityForResult(),
                result -> finishCapture(result.getResultCode() == Activity.RESULT_OK));
            pictures = bridge.registerForActivityResult(new ActivityResultContracts.StartActivityForResult(), result -> {
                ValueCallback<Uri[]> callback = captureCallback;
                captureCallback = null;
                if (callback != null) callback.onReceiveValue(FileChooserParams.parseResult(result.getResultCode(), result.getData()));
            });
            viewPermission = bridge.registerForActivityResult(new ActivityResultContracts.RequestPermission(), this::viewAnswered);
            micPermission = bridge.registerForActivityResult(new ActivityResultContracts.RequestPermission(), this::micAnswered);
        }

        @Override
        public boolean onShowFileChooser(WebView view, ValueCallback<Uri[]> callback, FileChooserParams params) {
            if (!params.isCaptureEnabled()) return super.onShowFileChooser(view, callback, params);
            if (captureCallback != null) {
                callback.onReceiveValue(null);
                return true;
            }

            captureCallback = callback;
            captureVideo = false;
            for (String accept : params.getAcceptTypes()) {
                String type = accept.trim().toLowerCase(Locale.ROOT);
                if (type.startsWith(".")) type = MimeTypeMap.getSingleton().getMimeTypeFromExtension(type.substring(1));
                if (type != null && type.startsWith("video/")) {
                    captureVideo = true;
                    break;
                }
            }
            Context context = shell.getContext();
            // The phone's camera app needs no permission from us unless the manifest declares it. It does, for the camera
            // inside the app (onPermissionRequest), and Android then refuses this intent until the owner allowed it.
            if (PermissionHelper.hasDefinedPermission(context, Manifest.permission.CAMERA) &&
                ContextCompat.checkSelfPermission(context, Manifest.permission.CAMERA) != PackageManager.PERMISSION_GRANTED) {
                cameraPermission.launch(Manifest.permission.CAMERA);
            } else {
                launchCapture();
            }
            return true;
        }

        /** The owner said No to the camera: a picture the phone already has, so the button still does something. */
        private void pickInstead() {
            if (captureCallback == null) return;
            try {
                pictures.launch(new Intent(Intent.ACTION_GET_CONTENT).addCategory(Intent.CATEGORY_OPENABLE).setType(captureVideo ? "video/*" : "image/*"));
            } catch (ActivityNotFoundException e) {
                finishCapture(false);
            }
        }

        private void launchCapture() {
            if (captureCallback == null) return;
            Context context = shell.getContext();
            try {
                captureFile = File.createTempFile("capture-", captureVideo ? ".mp4" : ".jpg", context.getCacheDir());
                captureUri = FileProvider.getUriForFile(context, context.getPackageName() + ".fileprovider", captureFile);
                Intent intent = new Intent(captureVideo ? MediaStore.ACTION_VIDEO_CAPTURE : MediaStore.ACTION_IMAGE_CAPTURE);
                intent.putExtra(MediaStore.EXTRA_OUTPUT, captureUri);
                intent.setClipData(ClipData.newRawUri(null, captureUri));
                intent.addFlags(Intent.FLAG_GRANT_WRITE_URI_PERMISSION | Intent.FLAG_GRANT_READ_URI_PERMISSION);
                // A camera can handle the intent even when Android's package visibility hides it from resolveActivity().
                camera.launch(intent);
            } catch (IOException | IllegalArgumentException | ActivityNotFoundException | SecurityException e) {
                finishCapture(false);
            }
        }

        private void finishCapture(boolean ok) {
            Uri[] result = null;
            if (captureFile != null) {
                if (ok && captureFile.length() > 0) result = new Uri[] { captureUri };
                else captureFile.delete();
            }
            ValueCallback<Uri[]> callback = captureCallback;
            captureCallback = null;
            captureFile = null;
            captureUri = null;
            if (callback != null) callback.onReceiveValue(result);
        }

        @Override
        public void onPermissionRequest(PermissionRequest request) {
            Uri origin = request.getOrigin();
            if (Arrays.asList(request.getResources()).contains(MicOrigin.VIDEO)) { // with sound too: refused, the gate takes video alone
                boolean may = ContextCompat.checkSelfPermission(shell.getContext(), Manifest.permission.CAMERA) == PackageManager.PERMISSION_GRANTED;
                MicGate.Step view = origin == null ? MicGate.Step.DENY : shell.cameraGate.request(request, request.getResources(),
                    shell.machineOrigin(), origin.getScheme(), origin.getHost(), origin.getPort(), System.currentTimeMillis(), may);
                if (view == MicGate.Step.DENY) request.deny();
                else if (view == MicGate.Step.GRANT) request.grant(new String[] { MicOrigin.VIDEO });
                else viewPermission.launch(Manifest.permission.CAMERA);
                return;
            }
            boolean permitted = ContextCompat.checkSelfPermission(shell.getContext(), Manifest.permission.RECORD_AUDIO) == PackageManager.PERMISSION_GRANTED;
            MicGate.Step step = origin == null ? MicGate.Step.DENY : shell.micGate.request(request, request.getResources(),
                shell.machineOrigin(), origin.getScheme(), origin.getHost(), origin.getPort(), System.currentTimeMillis(), permitted);
            if (step == MicGate.Step.DENY) {
                request.deny();
            } else if (step == MicGate.Step.GRANT) {
                shell.prefs().edit().remove("micDenied").remove("micBlocked").apply();
                request.grant(new String[] { MicOrigin.AUDIO });
            } else {
                micAsked = System.currentTimeMillis();
                micPermission.launch(Manifest.permission.RECORD_AUDIO);
            }
        }

        @Override
        public void onPermissionRequestCanceled(PermissionRequest request) {
            shell.micGate.canceled(request);
            shell.cameraGate.canceled(request);
            super.onPermissionRequestCanceled(request);
        }

        private void viewAnswered(boolean granted) {
            MicGate.Answer answer = shell.cameraGate.answered(granted, shell.machineOrigin());
            PermissionRequest request = (PermissionRequest) answer.request;
            if (request == null) return;
            if (answer.grant) request.grant(new String[] { MicOrigin.VIDEO });
            else request.deny();
        }

        private void micAnswered(boolean granted) {
            MicGate.Answer answer = shell.micGate.answered(granted, shell.machineOrigin());
            PermissionRequest request = (PermissionRequest) answer.request;
            if (granted) {
                shell.prefs().edit().remove("micDenied").remove("micBlocked").apply();
            } else {
                boolean again = ActivityCompat.shouldShowRequestPermissionRationale(shell.getActivity(), Manifest.permission.RECORD_AUDIO);
                boolean fast = System.currentTimeMillis() - micAsked < 400; // no question was shown
                boolean before = shell.prefs().getBoolean("micDenied", false);
                shell.prefs().edit().putBoolean("micDenied", true).putBoolean("micBlocked", !again && (fast || before)).apply();
            }
            if (request == null) return;
            if (answer.grant) request.grant(new String[] { MicOrigin.AUDIO });
            else request.deny();
        }
    }

    // -- the phone's own questions, for the Machine's page (www/inject.js, MachinePhone): the microphone's and
    // notifications' state, notifications on (the phone's own question, then the push token) and the app's settings page

    static final int ASK_PUSH = 7301, ASK_CALLS = 7302;
    private JavaScriptReplyProxy pushReply;
    private String pushId;
    private long pushAsked;

    private void phone(JSONObject m, JavaScriptReplyProxy reply) {
        String id = m.optString("id", "");
        switch (m.optString("ask", "")) {
            case "mic":
                answer(reply, id, micState(), null);
                break;
            case "micIntent": // the main frame's getUserMedia is next (www/inject.js): MicGate lets that one request through
                micGate.intent(System.currentTimeMillis());
                answer(reply, id, "ok", null);
                break;
            case "cameraIntent": // the same for the camera inside the app (dashboard/shell-attach.js)
                cameraGate.intent(System.currentTimeMillis());
                answer(reply, id, "ok", null);
                break;
            case "push":
                answer(reply, id, pushState(), null);
                break;
            case "settings":
                Intent intent = new Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, Uri.fromParts("package", getContext().getPackageName(), null));
                intent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
                try {
                    getContext().startActivity(intent);
                    answer(reply, id, "ok", null);
                } catch (ActivityNotFoundException e) {
                    answer(reply, id, "off", null);
                }
                break;
            case "pushOn":
                pushOn(reply, id);
                break;
            case "recordMeeting":
                // MachinePhone already checks the origin and frame. Open only from the owner's dashboard,
                // not another page on the same Machine. Recording still requires Start recording in RecordActivity.
                String page = bridge.getWebView().getUrl();
                if (page == null || !page.split("[?#]", 2)[0].equals(machine())) {
                    answer(reply, id, "off", null);
                    break;
                }
                getActivity().startActivity(new Intent(getActivity(), RecordActivity.class));
                answer(reply, id, "ok", null);
                break;
            case "notes": // notification access (NotificationReader): with show, the app's own screen, then Android's settings
                notes(reply, id, m.optBoolean("show", false));
                break;
            case "calls": // the call log (CallLogReader), its own connection: with show, the app's own screen, then Android's question
                calls(reply, id, m.optBoolean("show", false));
                break;
            case "signedOut": // Sign out in the app (www/inject.js): this phone's pairing, its slug and the owner's yes go
                PhoneUpload.unlink(getContext());
                WearSync.onSignedOut(getContext());
                signingOut = true;
                answer(reply, id, "ok", null);
                break;
            case "notesToken": // the token the signed-in dashboard got for this phone (phone_notifications_register)
                String token = m.optString("token", ""), device = m.optString("device", ""), saved = MachinePushService.machine(getContext());
                String host = m.isNull("host") ? null : m.optString("host", null); // the slug host, from the cloud around the register
                if (!PhoneNotes.TOKEN.matcher(token).matches() || !PhoneNotes.DEVICE.matcher(device).matches() || saved == null) {
                    answer(reply, id, "off", null);
                    break;
                }
                // only for the Machine the owner said yes to on the app's own screen (notifications or calls), and for
                // a hosted one only with its slug: "off" and the page takes the token back on the Machine
                answer(reply, id, PhoneUpload.keep(getContext(), token, device, saved, host) ? "on" : "off", null);
                break;
            case "assistant": // whether The Machine is the phone's digital assistant app; with show, Android's own page to pick it
                answer(reply, id, m.optBoolean("show", false) && !openAssistantSettings() ? "none" : assistantState(), null);
                break;
            case "tailscale": // the offline bar's Open Tailscale: the Tailscale app (queried in AndroidManifest.xml); "off" when it isn't on the phone
                Intent ts = getContext().getPackageManager().getLaunchIntentForPackage("com.tailscale.ipn");
                if (ts == null) {
                    answer(reply, id, "off", null);
                    break;
                }
                ts.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
                try {
                    getContext().startActivity(ts);
                    answer(reply, id, "ok", null);
                } catch (ActivityNotFoundException e) {
                    answer(reply, id, "off", null);
                }
                break;
            case "canSay": // whether the phone has its own voice for this language (PhoneVoice), then a text said by it, and stopping it
                bridge.executeOnMainThread(() -> voice().can(m.optString("lang", ""), state -> answer(reply, id, state, null)));
                break;
            case "say":
                bridge.executeOnMainThread(() -> voice().say(m.optString("text", ""), m.optString("lang", ""), state -> answer(reply, id, state, null)));
                break;
            case "sayStop":
                bridge.executeOnMainThread(() -> voice().stop());
                answer(reply, id, "ok", null);
                break;
            default:
                break;
        }
    }

    private String assistantState() {
        if (Build.VERSION.SDK_INT < 29) return "none";
        RoleManager roles = getContext().getSystemService(RoleManager.class);
        if (roles == null || !roles.isRoleAvailable(RoleManager.ROLE_ASSISTANT)) return "none";
        return roles.isRoleHeld(RoleManager.ROLE_ASSISTANT) ? "on" : "off";
    }

    /** Android has no question for this role: its own page, or where a maker left that out, the default apps. */
    private boolean openAssistantSettings() {
        for (String page : new String[] { Settings.ACTION_VOICE_INPUT_SETTINGS, Settings.ACTION_MANAGE_DEFAULT_APPS_SETTINGS }) {
            try {
                getActivity().startActivity(new Intent(page));
                return true;
            } catch (ActivityNotFoundException | SecurityException e) {
                // the next one
            }
        }
        return false;
    }

    private PhoneVoice phoneVoice;

    private PhoneVoice voice() {
        if (phoneVoice == null) phoneVoice = new PhoneVoice(getContext(), work -> bridge.executeOnMainThread(work));
        return phoneVoice;
    }

    @Override
    protected void handleOnDestroy() {
        if (phoneVoice != null) phoneVoice.close();
        phoneVoice = null;
        super.handleOnDestroy();
    }

    private void answer(JavaScriptReplyProxy reply, String id, String state, String token) {
        answer(reply, id, state, token, null);
    }

    private void answer(JavaScriptReplyProxy reply, String id, String state, String token, String replaces) {
        bridge.executeOnMainThread(() -> {
            try {
                JSONObject out = new JSONObject().put("id", id).put("state", state);
                if (token != null) out.put("token", token);
                if (replaces != null) out.put("replaces", replaces);
                reply.postMessage(out.toString());
            } catch (JSONException | RuntimeException e) {
                // the page is gone
            }
        });
    }

    // -- notification access (mobile/README.md, Notifications): on (allowed, with a token), token (allowed: the page
    // asks the Machine for one, replacing this phone's earlier one) or off. The app's own screen (notes_body: what goes
    // where) comes first, once per Machine, before any token, also when access was allowed in Android's settings
    // directly. The owner's yes is for one Machine: another Machine or signing out asks again. A phone removed on the
    // Machine stays off until the owner taps Allow notification access again.

    private JavaScriptReplyProxy notesReply;
    private String notesId;

    private void notes(JavaScriptReplyProxy reply, String id, boolean ask) {
        Context c = getContext();
        if (!ask) { // on each load: only for the Machine the owner said yes to, with access still on
            if (PhoneUpload.consented(c) && NotificationReader.allowed(c)) answerNotes(reply, id, false);
            else answer(reply, id, "off", null);
            return;
        }
        // the owner saw the app's screen for this Machine, and the phone's pairing is bound to it: straight on. A pairing
        // made before slugs, or none yet, asks on the screen again: a new pairing with another Machine needs that yes
        if (PhoneUpload.consented(c) && PhoneUpload.bound(c)) {
            PhoneUpload.consent(c);
            notesAllow(reply, id);
            return;
        }
        // The app's own screen first, once per Machine, also when access was already allowed in Android's settings
        bridge.executeOnMainThread(() -> {
            try {
                new androidx.appcompat.app.AlertDialog.Builder(getActivity())
                    .setTitle(R.string.notes_title)
                    .setMessage(R.string.notes_body)
                    .setPositiveButton(R.string.notes_continue, (d, w) -> {
                        PhoneUpload.consent(c);
                        PhoneUpload.said(c, "notes");
                        notesAllow(reply, id);
                    })
                    .setNegativeButton(R.string.notes_later, (d, w) -> answer(reply, id, "off", null))
                    .setOnCancelListener(d -> answer(reply, id, "off", null))
                    .show();
            } catch (RuntimeException e) {
                answer(reply, id, "off", null);
            }
        });
    }

    /** After the owner's yes: on (or a token) when access is allowed already, else Android's settings. Then only the
     *  battery step: calls are their own connection, asked from their own page (calls), never chained on here. */
    private void notesAllow(JavaScriptReplyProxy reply, String id) {
        if (NotificationReader.allowed(getContext())) {
            answerNotes(reply, id, true);
            notesOnNow();
            notesBattery();
        } else notesSettings(reply, id);
    }

    /**
     * Setup's last step, after notification access: set the app's battery use to Unrestricted, so the phone never pauses
     * the listener or its uploads. Skipped when the phone already counts the app as unrestricted. The button opens the
     * app's own settings page (where App battery usage is, on Pixel and most phones), else the list of apps. No
     * foreground service, no ongoing notification and no REQUEST_IGNORE_BATTERY_OPTIMIZATIONS: Android rebinds the
     * listener itself (NotificationReader.reattach).
     */
    private void notesBattery() {
        android.os.PowerManager power = getContext().getSystemService(android.os.PowerManager.class);
        if (power == null || power.isIgnoringBatteryOptimizations(getContext().getPackageName())) return;
        bridge.executeOnMainThread(() -> {
            try {
                Context c = getContext();
                new androidx.appcompat.app.AlertDialog.Builder(getActivity())
                    .setMessage(c.getString(R.string.notes_battery) + "\n\n" + c.getString(R.string.notes_battery_how))
                    .setPositiveButton(R.string.notes_battery_open, (d, w) -> appSettings())
                    .setNegativeButton(R.string.notes_later, null)
                    .show();
            } catch (RuntimeException e) {
                // the page is gone
            }
        });
    }

    // -- the phone's calls (mobile/README.md, Calls): their own connection, from their own page in Connections
    // (machinePhone.callAccess). The app's own screen (calls_body: what goes where), once per Machine, then Android's
    // call log permission. Nothing is read until the owner says yes on both. Answers on (allowed, with a token), token
    // (allowed: the page asks the Machine for one, as for notifications), blocked (Android won't ask again: only its
    // settings) or off. Without show: on or off, quietly.

    private JavaScriptReplyProxy callsReply;
    private String callsId;

    private void calls(JavaScriptReplyProxy reply, String id, boolean ask) {
        Context c = getContext();
        CallLogReader.check(c); // a yes whose permission Android no longer gives goes: the screen asks again
        if (!ask) {
            CallLogReader.revive(c);
            answer(reply, id, CallLogReader.on(c) ? "on" : "off", null);
            return;
        }
        if (CallLogReader.consented(c) && PhoneUpload.bound(c)) { // saw the calls screen for this Machine, bound to it: straight to Android's question
            callsAsk(reply, id);
            return;
        }
        bridge.executeOnMainThread(() -> {
            try {
                new androidx.appcompat.app.AlertDialog.Builder(getActivity())
                    .setTitle(R.string.calls_title)
                    .setMessage(R.string.calls_body)
                    .setPositiveButton(R.string.calls_agree, (d, w) -> {
                        CallLogReader.consent(c);
                        PhoneUpload.said(c, "calls");
                        callsAsk(reply, id);
                    })
                    .setNegativeButton(R.string.notes_later, (d, w) -> answer(reply, id, "off", null))
                    .setOnCancelListener(d -> answer(reply, id, "off", null))
                    .show();
            } catch (RuntimeException e) {
                answer(reply, id, "off", null);
            }
        });
    }

    /** Android's own question for the call log; its answer comes back in callsAnswered. */
    private void callsAsk(JavaScriptReplyProxy reply, String id) {
        if (CallLogReader.allowed(getContext())) {
            callsOn(reply, id);
            return;
        }
        callsReply = reply;
        callsId = id;
        try {
            ActivityCompat.requestPermissions(getActivity(), new String[] {Manifest.permission.READ_CALL_LOG}, ASK_CALLS);
        } catch (RuntimeException e) {
            callsReply = null;
            answer(reply, id, "off", null);
        }
    }

    /** From MainActivity: Android's answer. Denied without the question shown again (never ask again): blocked. */
    void callsAnswered(boolean granted) {
        JavaScriptReplyProxy reply = callsReply;
        callsReply = null;
        if (reply == null) return;
        if (granted) callsOn(reply, callsId);
        else {
            boolean again = ActivityCompat.shouldShowRequestPermissionRationale(getActivity(), Manifest.permission.READ_CALL_LOG);
            answer(reply, callsId, again ? "off" : "blocked", null);
        }
    }

    /** Allowed: with the phone's token, the calls go in the next upload and each time the call log changes; without
     *  one (calls before notifications, or the phone removed on the Machine), the page asks the Machine for it. */
    private void callsOn(JavaScriptReplyProxy reply, String id) {
        Context c = getContext();
        if (PhoneUpload.token(c) != null) {
            CallLogReader.watch(c);
            PhoneUpload.soon(c);
            answer(reply, id, "on", null, PhoneUpload.device(c)); // the page keeps it for Sign out (www/inject.js)
        } else answer(reply, id, "token", null, PhoneUpload.device(c));
    }

    /** This app's page in Android's settings, else the list of apps (a phone without the page). */
    private void appSettings() {
        Intent own = new Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, Uri.fromParts("package", getContext().getPackageName(), null));
        for (Intent intent : new Intent[] {own, new Intent(Settings.ACTION_MANAGE_APPLICATIONS_SETTINGS), new Intent(Settings.ACTION_SETTINGS)}) {
            try {
                getActivity().startActivity(intent);
                return;
            } catch (ActivityNotFoundException | SecurityException e) {
                // the next one
            }
        }
    }

    /** tapped: the owner set notifications up (again) on the page, so the page gets a new token from the Machine in
     *  place of this phone's earlier one (replaces). Removed on the Machine, the phone still holds its old token until
     *  its next upload is turned away: answered "on" with it, the page would wait on a phone the Machine no longer has,
     *  and only a reinstall cleared it. Each load (not tapped) keeps the token it has. */
    private void answerNotes(JavaScriptReplyProxy reply, String id, boolean tapped) {
        Context c = getContext();
        NotificationReader.reattach(c);
        if (!tapped && PhoneUpload.token(c) != null) answer(reply, id, "on", null, PhoneUpload.device(c)); // kept for Sign out
        else if (!tapped && PhoneUpload.ended(c)) answer(reply, id, "off", null);
        else answer(reply, id, "token", null, PhoneUpload.device(c));
    }

    /** Android's notification access page, this app's own where the phone has one; the answer comes once back here. */
    private void notesSettings(JavaScriptReplyProxy reply, String id) {
        Context c = getContext();
        Intent intent = Build.VERSION.SDK_INT >= 30
            ? new Intent(Settings.ACTION_NOTIFICATION_LISTENER_DETAIL_SETTINGS)
                .putExtra(Settings.EXTRA_NOTIFICATION_LISTENER_COMPONENT_NAME, new android.content.ComponentName(c, NotificationReader.class).flattenToString())
            : new Intent(Settings.ACTION_NOTIFICATION_LISTENER_SETTINGS);
        try {
            getActivity().startActivity(intent);
        } catch (ActivityNotFoundException e) {
            try {
                getActivity().startActivity(new Intent(Settings.ACTION_NOTIFICATION_LISTENER_SETTINGS));
            } catch (ActivityNotFoundException again) {
                answer(reply, id, "off", null);
                return;
            }
        }
        notesReply = reply;
        notesId = id;
    }

    /** From MainActivity.onResume: back from Android's settings, with notification access or without. */
    void notesBack() {
        JavaScriptReplyProxy reply = notesReply;
        notesReply = null;
        if (reply == null) return;
        if (NotificationReader.allowed(getContext())) {
            answerNotes(reply, notesId, true);
            notesOnNow();
            notesBattery();
        } else answer(reply, notesId, "off", null);
    }

    /** Notifications just said yes to: the Machine hears it now, not at the next hourly call. Access allowed before the
     *  yes (or a phone already sending its calls) never reconnects the listener, which would do the same. */
    private void notesOnNow() {
        Context c = getContext();
        if (!PhoneUpload.notesOn(c)) return; // no token yet: the page registers, and notesToken starts it
        PhoneUpload.heartbeat(c);
        PhoneUpload.soon(c);
    }

    /** granted, prompt (the phone asks) or blocked (only the phone's settings change it). */
    private String micState() {
        if (ContextCompat.checkSelfPermission(getContext(), Manifest.permission.RECORD_AUDIO) == PackageManager.PERMISSION_GRANTED) {
            prefs().edit().remove("micDenied").remove("micBlocked").apply(); // allowed in settings: asked afresh if taken back
            return "granted";
        }
        boolean again = ActivityCompat.shouldShowRequestPermissionRationale(getActivity(), Manifest.permission.RECORD_AUDIO);
        return !again && prefs().getBoolean("micBlocked", false) ? "blocked" : "prompt";
    }

    private boolean pushReady() {
        Context c = getContext();
        return c.getResources().getIdentifier("google_app_id", "string", c.getPackageName()) != 0;
    }

    private String pushState() {
        if (!pushReady()) return "off";
        boolean shown = NotificationManagerCompat.from(getContext()).areNotificationsEnabled();
        if (Build.VERSION.SDK_INT < 33) return shown ? "granted" : "blocked"; // no question to ask: only settings
        String perm = Manifest.permission.POST_NOTIFICATIONS;
        if (ContextCompat.checkSelfPermission(getContext(), perm) == PackageManager.PERMISSION_GRANTED) {
            prefs().edit().remove("pushDenied").remove("pushBlocked").apply();
            return shown ? "granted" : "blocked";
        }
        if (ActivityCompat.shouldShowRequestPermissionRationale(getActivity(), perm)) return "prompt";
        // a No for good: from this question, or from the start page's (Capacitor keeps that one)
        boolean capacitor = "denied".equals(getContext().getSharedPreferences("PluginPermStates", Context.MODE_PRIVATE).getString(perm, null));
        return prefs().getBoolean("pushBlocked", false) || capacitor ? "blocked" : "prompt";
    }

    private void pushOn(JavaScriptReplyProxy reply, String id) {
        String state = pushState();
        if (state.equals("granted")) pushToken(reply, id);
        else if (!state.equals("prompt") || Build.VERSION.SDK_INT < 33) answer(reply, id, state, null);
        else {
            pushReply = reply;
            pushId = id;
            pushAsked = System.currentTimeMillis();
            ActivityCompat.requestPermissions(getActivity(), new String[] {Manifest.permission.POST_NOTIFICATIONS}, ASK_PUSH);
        }
    }

    /** From MainActivity: the phone's answer to pushOn's question. */
    void pushAnswered(boolean granted) {
        JavaScriptReplyProxy reply = pushReply;
        String id = pushId;
        pushReply = null;
        if (reply == null) return;
        if (granted) {
            prefs().edit().remove("pushBlocked").apply();
            pushToken(reply, id);
            return;
        }
        boolean again = Build.VERSION.SDK_INT >= 33 && ActivityCompat.shouldShowRequestPermissionRationale(getActivity(), Manifest.permission.POST_NOTIFICATIONS);
        boolean fast = System.currentTimeMillis() - pushAsked < 400; // no question was shown
        boolean blocked = !again && (fast || prefs().getBoolean("pushDenied", false));
        prefs().edit().putBoolean("pushDenied", true).putBoolean("pushBlocked", blocked).apply();
        answer(reply, id, blocked ? "blocked" : "off", null);
    }

    private void pushToken(JavaScriptReplyProxy reply, String id) {
        try {
            FirebaseMessaging.getInstance().getToken().addOnCompleteListener(task -> {
                String token = task.isSuccessful() ? task.getResult() : null;
                if (token == null || !token.matches("[A-Za-z0-9_:-]{20,4096}")) {
                    answer(reply, id, "off", null);
                    return;
                }
                prefs().edit().putString("pushToken", token).apply();
                answer(reply, id, "on", token);
            });
        } catch (RuntimeException e) { // Firebase not set up
            answer(reply, id, "off", null);
        }
    }

    // -- downloads: www/inject.js hands the Machine's files over (MachineFiles), saved to the phone's Downloads

    private static final long FILE_BYTES = 25L * 1024 * 1024;
    private String filesOrigin;

    /** The page's MachineFiles and MachinePhone objects, there for the saved Machine's origin only (from its next page on). */
    void ensureFiles() {
        String origin = machineOrigin();
        if (origin == null || origin.equals(filesOrigin) || !WebViewFeature.isFeatureSupported(WebViewFeature.WEB_MESSAGE_LISTENER)) return;
        WebView webView = bridge.getWebView();
        if (filesOrigin != null) {
            WebViewCompat.removeWebMessageListener(webView, "MachineFiles");
            WebViewCompat.removeWebMessageListener(webView, "MachinePhone");
        }
        filesOrigin = origin;
        WebViewCompat.addWebMessageListener(webView, "MachineFiles", Collections.singleton(origin), (view, message, source, mainFrame, reply) -> {
            if (!mainFrame || !isMachine(source) || message.getData() == null) return;
            String data = message.getData();
            new Thread(() -> saveFile(data)).start();
        });
        WebViewCompat.addWebMessageListener(webView, "MachinePhone", Collections.singleton(origin), (view, message, source, mainFrame, reply) -> {
            if (!mainFrame || !isMachine(source) || message.getData() == null) return;
            try {
                phone(new JSONObject(message.getData()), reply);
            } catch (JSONException e) {
                // not a question
            }
        });
    }

    private void onDownload(String url, String disposition, String mime) {
        String origin = machineOrigin();
        if (url == null) return;
        if (origin != null && (url.startsWith(origin + "/") || url.startsWith("blob:" + origin + "/"))) {
            String name = URLUtil.guessFileName(url, disposition, mime);
            bridge.getWebView().evaluateJavascript("window.__machineFiles&&window.__machineFiles(" + JSONObject.quote(url) + "," + JSONObject.quote(name) + ")", null);
            return;
        }
        if (url.startsWith("https://")) openOutside(Uri.parse(url));
    }

    static String fileName(String name) {
        String clean = name == null ? "" : name.replaceAll("[\\\\/:*?\"<>|\\x00-\\x1f]", "_").trim();
        if (clean.isEmpty() || clean.startsWith(".")) clean = "file" + clean;
        return clean.length() > 120 ? clean.substring(clean.length() - 120) : clean;
    }

    private void saveFile(String json) {
        try {
            JSONObject o = new JSONObject(json);
            String b64 = o.optString("data", "");
            if (b64.length() > FILE_BYTES * 4 / 3 + 4) return;
            byte[] bytes = Base64.decode(b64, Base64.DEFAULT);
            String name = fileName(o.optString("name", "file"));
            String type = o.optString("type", "");
            if (!type.matches("[a-z]+/[A-Za-z0-9.+-]+") || type.equals("application/octet-stream")) { // by its name, then
                String ext = MimeTypeMap.getFileExtensionFromUrl(Uri.encode(name)).toLowerCase(java.util.Locale.ROOT);
                String guess = MimeTypeMap.getSingleton().getMimeTypeFromExtension(ext);
                type = guess != null ? guess : "application/octet-stream";
            }
            Context c = getContext();
            // A file the owner opened (a link to it, not a download): an app on the phone shows it; none, it's saved
            if (o.optBoolean("open", false) && !type.equals("application/octet-stream")) {
                Uri u = FileProvider.getUriForFile(c, c.getPackageName() + ".fileprovider", cacheFile(c, name, bytes));
                Intent view = new Intent(Intent.ACTION_VIEW).setDataAndType(u, type)
                        .addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION | Intent.FLAG_ACTIVITY_NEW_TASK);
                try {
                    c.startActivity(view);
                    return;
                } catch (ActivityNotFoundException e) {
                    // nothing opens this type: saved below
                }
            }
            // A file the page made for sharing (a milestone's image), or before Android 10, where there is no
            // Downloads to write to without a storage permission: the phone's share sheet (Copy, Save, any app)
            if (o.optBoolean("share", false) || Build.VERSION.SDK_INT < 29) {
                Uri u = FileProvider.getUriForFile(c, c.getPackageName() + ".fileprovider", cacheFile(c, name, bytes));
                Intent send = new Intent(Intent.ACTION_SEND).setType(type).putExtra(Intent.EXTRA_STREAM, u).addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
                send.setClipData(ClipData.newRawUri(name, u)); // the sheet's preview and Copy read it from here
                Intent chooser = Intent.createChooser(send, name).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
                c.startActivity(chooser);
            } else if (Build.VERSION.SDK_INT >= 29) {
                ContentValues v = new ContentValues();
                v.put(MediaStore.Downloads.DISPLAY_NAME, name);
                v.put(MediaStore.Downloads.MIME_TYPE, type);
                v.put(MediaStore.Downloads.IS_PENDING, 1);
                Uri item = c.getContentResolver().insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, v);
                if (item == null) return;
                try (OutputStream out = c.getContentResolver().openOutputStream(item)) {
                    out.write(bytes);
                    v.clear();
                    v.put(MediaStore.Downloads.IS_PENDING, 0);
                    c.getContentResolver().update(item, v, null, null);
                } catch (IOException | RuntimeException e) { // e.g. a stale Downloads entry of that name: not kept half
                    c.getContentResolver().delete(item, null, null);
                    throw e;
                }
                String said = c.getString(R.string.saved_download, name);
                bridge.executeOnMainThread(() -> Toast.makeText(c, said, Toast.LENGTH_SHORT).show());
            }
        } catch (JSONException | IOException | RuntimeException e) { // on its own thread: never takes the app down
            bridge.executeOnMainThread(() -> Toast.makeText(getContext(), R.string.not_saved, Toast.LENGTH_SHORT).show());
        }
    }

    private static File cacheFile(Context c, String name, byte[] bytes) throws IOException {
        File dir = new File(c.getCacheDir(), "files");
        dir.mkdirs();
        File f = new File(dir, name);
        try (OutputStream out = new FileOutputStream(f)) {
            out.write(bytes);
        }
        return f;
    }

    // -- which pages the WebView opens

    static boolean hostedHost(String host) {
        return UploadHost.hostedHost(host);
    }

    static boolean tailnetHost(String host) {
        if (host == null || !host.endsWith(".ts.net")) return false;
        String[] parts = host.split("\\.", -1);
        if (parts.length < 4) return false;
        for (String p : parts) if (!LABEL.matcher(p).matches()) return false;
        return true;
    }

    /**
     * A self-hosted Machine's host: a tailnet name, or a public DNS name (two labels or more, a top level of letters, so
     * never an IP address or a bare name). Under themachine.computer only one label deep and not the cloud's
     * (CLOUD_NAMES): a hosted Machine's come through sign-in, and deeper names are the cloud's or a tenant's
     * (&lt;name&gt;.mcp.themachine.computer). Same as www/machine-url.js.
     */
    static boolean ownHost(String host) {
        if (host == null) return false;
        if (host.endsWith(".ts.net")) return tailnetHost(host);
        if (host.length() > 253) return false;
        String[] parts = host.split("\\.", -1);
        if (parts.length < 2 || !parts[parts.length - 1].matches("[a-z]{2,63}")) return false;
        for (String p : parts) if (!LABEL.matcher(p).matches()) return false;
        if (!host.equals(ZONE) && !host.endsWith("." + ZONE)) return true;
        return parts.length == 3 && !CLOUD_NAMES.contains(parts[0]);
    }

    /** The port a URL goes to: 443 when it names none. */
    static int portOf(Uri u) {
        return u.getPort() == -1 ? 443 : u.getPort();
    }

    /**
     * A Machine address the app may save: https and no user, a hosted Machine's root on 443, or a self-hosted one
     * (ownHost) on 443 or 8443 (a self-hosted Machine's default port). No other port. Plain java.net.URI, so the rules
     * run in a JVM unit test (src/test).
     */
    static String normalMachine(String url) {
        if (url == null) return null;
        URI u;
        try {
            u = new URI(url);
        } catch (URISyntaxException e) {
            return null;
        }
        String host = u.getHost() == null ? null : u.getHost().toLowerCase();
        if (!"https".equals(u.getScheme()) || u.getRawUserInfo() != null || host == null) return null;
        int port = u.getPort() == -1 ? 443 : u.getPort();
        if (hostedHost(host)) return port == 443 ? "https://" + host + "/" : null;
        if (!ownHost(host) || (port != 443 && port != OWN_PORT)) return null;
        if (port == OWN_PORT) host += ":" + OWN_PORT;
        String path = u.getRawPath() == null || u.getRawPath().isEmpty() ? "/" : u.getRawPath();
        if (!path.endsWith("/")) path += "/";
        if (!path.matches("/(?:[A-Za-z0-9._~-]+/)*")) return null;
        return "https://" + host + path;
    }

    private static final Pattern START_LINK = Pattern.compile("/connect/start/[A-Za-z0-9_-]{32}");
    private static final Pattern DASHBOARD_PART =
        Pattern.compile("connect=[a-z_]{1,32}(?:/(?:[cf]_[0-9a-f]{16}|stopped))?|signed-in=[a-z_]{1,32}(?:/again)?");

    /**
     * A connection's sign-in the Machine's page starts ("Sign in with Shortcut"): the hosted dashboard's hop to the
     * account (/hop?t=...&app=1, which the account gives the app's WebView only) or a self-hosted Machine's start link
     * (/connect/start/&lt;id&gt;). The address to open in a Custom Tab, with app=1, or null for anything else (the
     * account's other pages keep opening in the phone's browser). Same as www/machine-url.js connectionStart.
     */
    static String connectionStart(String url) {
        if (url == null) return null;
        URI u;
        try {
            u = new URI(url);
        } catch (URISyntaxException e) {
            return null;
        }
        if (!"https".equals(u.getScheme()) || !HOSTED.equals(u.getHost()) || u.getPort() != -1 || u.getRawUserInfo() != null
                || u.getRawFragment() != null) return null;
        String path = u.getRawPath() == null ? "" : u.getRawPath(), query = u.getRawQuery();
        if ("/hop".equals(path) && query != null && query.startsWith("t=") && query.endsWith("&app=1")
                && TOKEN.matcher(query.substring(2, query.length() - 6)).matches()) return url;
        if (START_LINK.matcher(path).matches() && query == null) return "https://" + HOSTED + path + "?app=1";
        return null;
    }

    /**
     * Where such a sign-in ends (computer.themachine.app://connected?h=...): the part of the saved Machine's dashboard to
     * open, + Add's form (connect=&lt;source&gt;[/&lt;ref&gt;|/stopped]) or "connected" (signed-in=&lt;source&gt;[/again]);
     * null otherwise. Same as www/machine-url.js connectedPart.
     */
    static String connectedPart(String h) {
        return h != null && DASHBOARD_PART.matcher(h).matches() ? h : null;
    }

    SharedPreferences prefs() {
        return getContext().getSharedPreferences(PREFS, Context.MODE_PRIVATE);
    }

    private String machine() {
        return normalMachine(prefs().getString("machine", null));
    }

    /** Saves the Machine the app opens. Another Machine than before: the phone's notification token, queue and the
     *  owner's yes were for that one, so they go (PhoneUpload.unlink) before anything can reach the new one. Another
     *  hosted name may be the same Machine renamed, or not: the owner's yes follows, and uploads wait until the phone
     *  is paired again there (PhoneUpload.moved, Pairing.moved). */
    private void saveMachine(String url, boolean newConnect) {
        String before = machine();
        if (before != null && !url.equals(before) && hostedHost(Uri.parse(before).getHost()) && hostedHost(Uri.parse(url).getHost())) {
            PhoneUpload.moved(getContext(), before, url);
        } else if (!url.equals(before)) PhoneUpload.unlink(getContext());
        SharedPreferences.Editor edit = prefs().edit().putString("machine", url);
        if (newConnect) edit.remove("connect");
        edit.apply();
    }

    private boolean onStartPage() {
        String url = bridge.getWebView().getUrl();
        return url != null && Uri.parse(url).getHost() != null && Uri.parse(url).getHost().equals(bridge.getHost());
    }

    @Override
    public Boolean shouldOverrideLoad(Uri url) {
        String scheme = url.getScheme();
        String host = url.getHost() == null ? "" : url.getHost().toLowerCase();
        if ("https".equals(scheme) && host.equals(bridge.getHost())) return false; // the app's own pages
        if (SignInAnswer.STOPPED.equals(url.toString())) { // Cancel in the dashboard
            if (signInAnswer != null) signInAnswer.stop();
            return true;
        }
        if (signingOut && "https".equals(scheme) && portOf(url) == 443) {
            String path = url.getPath();
            // The dashboard's POST ends its session. Let the account's one-time link end its WebView session too.
            if (host.equals(HOSTED) && "/signout".equals(path)) return false;
            // The account sends this browser home (or the dashboard sends an already signed-out browser to setup).
            if ((host.equals("themachine.computer") && (path == null || path.isEmpty() || "/".equals(path)))
                || (host.equals(HOSTED) && "/setup".equals(path))) {
                prefs().edit().remove("machine").apply();
                bridge.executeOnMainThread(() -> bridge.getWebView().loadUrl(bridge.getLocalUrl() + "/index.html"));
                return true;
            }
        }
        String saved = machine();
        if ("https".equals(scheme) && saved != null) {
            Uri m = Uri.parse(saved);
            // A hosted Machine may move to its owner's new name: any hosted dashboard host, the account checks whose
            if (host.equals(m.getHost()) && portOf(url) == portOf(m)) return false;
            if (hostedHost(m.getHost()) && hostedHost(host) && portOf(url) == 443) return false;
            if (host.equals(HOSTED) && hostedHost(m.getHost())) {
                String path = url.getPath() == null ? "/" : url.getPath();
                if (path.equals("/open") || path.equals("/login")) { // the dashboard's sign-in ran out: sign in again
                    bridge.executeOnMainThread(() -> startSignIn(null));
                    return true;
                }
            }
        }
        String connection = saved == null ? null : connectionStart(url.toString());
        if (connection != null) { // a connection's sign-in: a Custom Tab, back into the app at its end (handleIntent)
            bridge.executeOnMainThread(() -> openSignInTab(Uri.parse(connection)));
            return true;
        }
        if (saved != null && machinePageOpen()) signInAnswer(url);
        openOutside(url); // everything else (links in mail, the account's other pages): the phone's browser
        return true;
    }

    private SignInAnswer signInAnswer; // the sign-in to ChatGPT or Google going on: one at a time

    /** OpenAI's or Google's sign-in page leaves for the browser: its answer comes back to this phone, and goes to the dashboard. */
    private void signInAnswer(Uri url) {
        SignInAnswer next = SignInAnswer.of(url.toString());
        if (next == null) return;
        if (signInAnswer != null) signInAnswer.stop();
        signInAnswer = next;
        Context app = getContext().getApplicationContext();
        String of = machine(), back = SCHEME + "://back", words = android.text.Html.escapeHtml(app.getString(R.string.signin_back));
        // The browser may want a press before it opens an app, so there is a link too
        String page = "<!doctype html><meta charset=utf-8><meta name=viewport content=\"width=device-width\"><title>The Machine</title>"
            + "<style>body{margin:0;min-height:100vh;display:grid;place-items:center;font:18px system-ui,sans-serif;color-scheme:light dark}</style>"
            + "<a href=\"" + back + "\">" + words + "</a><script>history.replaceState(null,\"\",\"/\");location.replace(\"" + back + "\")</script>";
        boolean listens = next.listen(page, query -> bridge.executeOnMainThread(() -> signInCame(of, next.event, JSONObject.quote(query))),
            late -> bridge.executeOnMainThread(() -> {
                if (signInAnswer != next) return;
                SignInForeground.stop(app);
                if (late) signInCame(of, next.event, "null");
            }));
        if (listens) SignInForeground.start(app);
        else { // its port is taken
            SignInForeground.stop(app); // an earlier one's
            signInCame(of, next.event, "null");
        }
    }

    /** To the dashboard of the Machine that sign-in was started on, never another's. null: the app doesn't listen (any more). */
    private void signInCame(String of, String event, String detail) {
        if (of == null || !of.equals(machine()) || !machinePageOpen()) return;
        bridge.getWebView().evaluateJavascript("dispatchEvent(new CustomEvent('" + event + "',{detail:" + detail + "}))", null);
    }

    /** The saved Machine's own page is the one open. */
    private boolean machinePageOpen() {
        String now = bridge.getWebView().getUrl(), saved = machine();
        return now != null && saved != null && now.startsWith(saved);
    }

    private void openSignInTab(Uri url) {
        try {
            new CustomTabsIntent.Builder().setShowTitle(true).build().launchUrl(getActivity(), url);
        } catch (Exception e) {
            openOutside(url);
        }
    }

    /** Back from a connection's sign-in, or a step a browser hands to the app (dashboard/settings-device.js handOpen): the
     *  saved Machine's dashboard at that part (on it already: only its #part). The link that started the app waits for
     *  the start page to open the Machine, which would take the part away. */
    private void connected(String h) {
        String part = connectedPart(h), saved = machine();
        if (part == null || saved == null) return;
        String now = bridge.getWebView().getUrl();
        if (now != null && now.startsWith(saved)) {
            showPart(part);
        } else if (now == null || onStartPage()) {
            pendingPlace = part; // onMachinePage
        } else {
            bridge.getWebView().loadUrl(saved + "#" + part);
        }
    }

    private void openOutside(Uri url) {
        String scheme = url.getScheme();
        if (!"https".equals(scheme) && !"http".equals(scheme) && !"mailto".equals(scheme) && !"tel".equals(scheme)) return;
        if ("https".equals(scheme) && GMAIL_HOST.equals(url.getHost())) { // a mail in Gmail: the Gmail app, else the browser
            try {
                getContext().startActivity(new Intent(Intent.ACTION_VIEW, url).setPackage(GMAIL_APP).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK));
                return;
            } catch (Exception e) {
                // no Gmail app: as any other link
            }
        }
        try {
            Intent intent = new Intent(Intent.ACTION_VIEW, url);
            intent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
            getContext().startActivity(intent);
        } catch (Exception e) {
            // nothing on the phone opens it
        }
    }

    // -- methods for the start page (www/app.js)

    @PluginMethod
    public void get(PluginCall call) {
        JSObject out = new JSObject();
        out.put("machine", machine());
        String connect = prefs().getString("connect", null);
        if (connect != null) out.put("connect", connect);
        if (assistAt != 0) out.put("assist", true); // the start page then goes straight on
        if (prefs().getBoolean("signinStopped", false)) {
            out.put("signin", "stopped");
            prefs().edit().remove("signinStopped").apply();
        }
        call.resolve(out);
    }

    @PluginMethod
    public void info(PluginCall call) {
        JSObject out = new JSObject();
        out.put("platform", "android");
        // Firebase is set up when the build had a google-services.json (mobile/README.md, Push)
        Context c = getContext();
        out.put("pushReady", c.getResources().getIdentifier("google_app_id", "string", c.getPackageName()) != 0);
        boolean tailscale;
        try {
            c.getPackageManager().getPackageInfo("com.tailscale.ipn", 0);
            tailscale = true;
        } catch (android.content.pm.PackageManager.NameNotFoundException e) {
            tailscale = false;
        }
        out.put("tailscale", tailscale);
        call.resolve(out);
    }

    @PluginMethod
    public void setMachine(PluginCall call) {
        bridge.executeOnMainThread(() -> { // the WebView is only read on its own thread
            if (!onStartPage()) {
                call.reject("not allowed");
                return;
            }
            String url = normalMachine(call.getString("url"));
            if (url == null || !url.equals(call.getString("url"))) {
                call.reject("not a Machine address");
                return;
            }
            saveMachine(url, true);
            ensureFiles();
            call.resolve();
        });
    }

    /**
     * Before a Machine of their own is saved: {machine: true} when its manifest answers as a Machine's (the same rule
     * as www/machine-url.js isMachine), else {machine: false}. Never the answer itself. Rejects when it can't be
     * reached, or when its name leads to the phone itself or its local network (publicOrTailnet). No redirects
     * followed, no cookies, a short wait and a small body.
     */
    @PluginMethod
    public void check(PluginCall call) {
        bridge.executeOnMainThread(() -> { // only the start page asks, never a Machine's page or what it links to
            if (!onStartPage()) {
                call.reject("not allowed");
                return;
            }
            String url = normalMachine(call.getString("url"));
            if (url == null || !url.equals(call.getString("url")) || !ownHost(Uri.parse(url).getHost())) {
                call.reject("not a Machine address");
                return;
            }
            new Thread(() -> fetchManifest(call, url)).start();
        });
    }

    /**
     * Where check may go: a public address, or a tailnet one (100.64.0.0/10, fd7a:115c:a1e0::/48). Never the phone
     * itself, its local network, link-local or multicast addresses, so a typed or linked name can't reach them.
     */
    static boolean publicOrTailnet(InetAddress a) {
        if (a.isAnyLocalAddress() || a.isLoopbackAddress() || a.isLinkLocalAddress() || a.isSiteLocalAddress()
                || a.isMulticastAddress()) return false;
        byte[] b = a.getAddress();
        if (a instanceof Inet4Address) {
            int x = b[0] & 0xff, y = b[1] & 0xff;
            if (x == 100 && (y & 0xc0) == 64) return true; // tailnet (CGNAT)
            return x != 0 && x != 127 && !(x == 169 && y == 254) && !(x == 192 && y == 0 && (b[2] & 0xff) == 0)
                    && !(x == 198 && (y == 18 || y == 19)) && x < 224;
        }
        if (a instanceof Inet6Address) {
            if ((b[0] & 0xff) == 0xfd && (b[1] & 0xff) == 0x7a && (b[2] & 0xff) == 0x11 && (b[3] & 0xff) == 0x5c
                    && (b[4] & 0xff) == 0xa1 && (b[5] & 0xff) == 0xe0) return true; // tailnet
            return (b[0] & 0xfe) != 0xfc; // unique local fc00::/7
        }
        return false;
    }

    /** A Machine's manifest, or its refusal to anyone off its tailnet: the same rule as www/machine-url.js isMachine. */
    static boolean manifestIsMachine(int status, String body) {
        try {
            JSONObject data = new JSONObject(body);
            if (status == 200) return "The Machine".equals(data.opt("name")) && data.opt("start_url") instanceof String
                    && data.opt("icons") instanceof JSONArray;
            if (status == 403) return "Use the owner-authenticated Tailscale dashboard".equals(data.opt("error"));
        } catch (JSONException | RuntimeException e) {
            return false;
        }
        return false;
    }

    /** The owner's own typed address only (check): https on 443 or 8443 to a DNS name, never an IP address. */
    private static void fetchManifest(PluginCall call, String url) {
        HttpURLConnection c = null;
        try {
            for (InetAddress a : InetAddress.getAllByName(Uri.parse(url).getHost())) {
                if (!publicOrTailnet(a)) {
                    call.reject("not a Machine address");
                    return;
                }
            }
            c = (HttpURLConnection) new URL(url + "manifest.webmanifest").openConnection();
            c.setInstanceFollowRedirects(false);
            c.setUseCaches(false);
            c.setConnectTimeout(8000);
            c.setReadTimeout(8000);
            c.setRequestProperty("Accept", "application/manifest+json, application/json");
            int status = c.getResponseCode();
            InputStream in = status >= 400 ? c.getErrorStream() : c.getInputStream();
            byte[] body = in == null ? new byte[0] : read(in, 64 * 1024);
            JSObject out = new JSObject();
            out.put("machine", body != null && manifestIsMachine(status, new String(body, StandardCharsets.UTF_8)));
            call.resolve(out);
        } catch (IOException | ClassCastException e) {
            call.reject("unreachable");
        } finally {
            if (c != null) c.disconnect();
        }
    }

    @PluginMethod
    public void clearConnect(PluginCall call) {
        prefs().edit().remove("connect").apply();
        call.resolve();
    }

    @PluginMethod
    public void forget(PluginCall call) {
        bridge.executeOnMainThread(() -> { // the WebView is only read on its own thread
            if (!onStartPage()) {
                call.reject("not allowed");
                return;
            }
            prefs().edit().remove("machine").apply();
            PhoneUpload.unlink(getContext()); // the owner's yes was for that Machine and sign-in: asked again next time
            WearSync.onSignedOut(getContext());
            NoticePress.forget(getContext());
            call.resolve();
        });
    }

    @PluginMethod
    public void pushToken(PluginCall call) {
        String token = call.getString("token", "");
        if (token == null || !token.matches("[A-Za-z0-9_:-]{20,4096}")) {
            call.reject("not a push token");
            return;
        }
        prefs().edit().putString("pushToken", token).apply();
        call.resolve();
    }

    @PluginMethod
    public void signIn(PluginCall call) {
        bridge.executeOnMainThread(() -> { // the WebView is only read on its own thread
            if (!onStartPage()) {
                call.reject("not allowed");
                return;
            }
            startSignIn(call);
        });
    }

    /** The account's sign-in in a Custom Tab; it comes back as computer.themachine.app://signed-in (handleIntent). */
    private void startSignIn(PluginCall call) {
        byte[] raw = new byte[32];
        new SecureRandom().nextBytes(raw);
        String verifier = b64(raw);
        String challenge;
        try {
            challenge = b64(MessageDigest.getInstance("SHA-256").digest(verifier.getBytes(StandardCharsets.US_ASCII)));
        } catch (NoSuchAlgorithmException e) {
            if (call != null) call.reject("no sha-256");
            return;
        }
        prefs().edit().putString("verifier", verifier).putLong("verifierAt", System.currentTimeMillis()).apply();
        PhoneUpload.signingIn(getContext()); // nothing asked or sent until the dashboard loads with the new sign-in
        Uri.Builder open = Uri.parse("https://" + HOSTED + "/open").buildUpon().appendQueryParameter("to", "app")
            .appendQueryParameter("c", challenge);
        // the browser may be signed in to another account: then the account says which one first, and never goes along silently
        String saved = machine(), was = saved == null ? null : Uri.parse(saved).getHost();
        if (hostedHost(was)) open.appendQueryParameter("was", was);
        Uri start = open.build();
        try {
            new CustomTabsIntent.Builder().setShowTitle(true).build().launchUrl(getActivity(), start);
        } catch (Exception e) {
            openOutside(start);
        }
        if (call != null) call.resolve();
    }

    private static String b64(byte[] bytes) {
        return Base64.encodeToString(bytes, Base64.URL_SAFE | Base64.NO_PADDING | Base64.NO_WRAP);
    }

    // -- coming back: the sign-in, a connect link, the share sheet, a tapped notification

    @Override
    protected void handleOnNewIntent(Intent intent) {
        super.handleOnNewIntent(intent);
        handleIntent(intent);
    }

    @Override
    protected void handleOnResume() {
        super.handleOnResume();
        // Back from the Custom Tab without finishing: show the start page again, with a note
        long at = prefs().getLong("verifierAt", 0);
        if (at != 0 && System.currentTimeMillis() - at > 1500 && !returning) {
            prefs().edit().remove("verifier").remove("verifierAt").putBoolean("signinStopped", true).apply();
            // also from the dashboard: signed out there, it would open the sign-in again on its own, over and over
            bridge.getWebView().loadUrl(bridge.getLocalUrl() + "/index.html");
        }
        returning = false;
    }

    private boolean returning;

    private void handleIntent(Intent intent) {
        if (intent == null) return;
        String action = intent.getAction();
        Uri data = intent.getData();
        if (Intent.ACTION_VIEW.equals(action) && data != null && SCHEME.equals(data.getScheme())) {
            if ("signed-in".equals(data.getHost())) {
                returning = true;
                if (data.getQueryParameter("m") != null) signedInOwn(data.getQueryParameter("m"));
                else signedIn(data.getQueryParameter("u"));
            } else if ("connected".equals(data.getHost())) { // a connection's sign-in, done in the Custom Tab
                connected(data.getQueryParameter("h"));
            } else if ("connect".equals(data.getHost())) {
                String url = normalMachine(data.getQueryParameter("u"));
                if (url != null && ownHost(Uri.parse(url).getHost())) { // asked on the start page before it counts
                    prefs().edit().putString("connect", url).apply();
                    bridge.getWebView().loadUrl(bridge.getLocalUrl() + "/index.html");
                }
            } else if ("chat".equals(data.getHost())) { // the watch's "Continue on phone"
                String place = AppLink.chat(data.getQueryParameter("id"), "1".equals(data.getQueryParameter("signin")));
                if (place != null && machine() != null) open(place);
            }
            intent.setData(null);
            return;
        }
        if (Intent.ACTION_VIEW.equals(action) && data != null && "https".equals(data.getScheme())) { // App Links
            intent.setData(null);
            linked(data);
            return;
        }
        boolean opened =Intent.ACTION_VIEW.equals(action) && data != null && "content".equals(data.getScheme()); // Open with
        if (Intent.ACTION_SEND.equals(action) || Intent.ACTION_SEND_MULTIPLE.equals(action) || opened) {
            Intent shared = new Intent(intent);
            intent.setAction(null);
            intent.setData(null);
            sharesReading++;
            // Read off the main thread: a file from Drive or mail may still be coming in
            new Thread(() -> {
                JSONObject share = readShare(shared);
                getActivity().runOnUiThread(() -> {
                    sharesReading--;
                    if (share != null) shares.add(share);
                    handShares(SHARE_TRIES);
                });
            }).start();
            return;
        }
        if (AssistActivity.TALK.equals(action)) {
            assistAt = System.currentTimeMillis();
            assistHere = intent.getBooleanExtra(AssistActivity.HERE, false);
            intent.setAction(null);
            String url = bridge.getWebView().getUrl();
            if (url != null && machine() != null && url.startsWith(machine()) && !url.contains("/_machine/") && bridge.getWebView().getProgress() == 100) assist();
            return;
        }
        String tag = intent.getStringExtra("tag"); // a tapped notification (FCM data: kind, tag)
        if (tag != null && TAG.matcher(tag).matches()) {
            pendingTag = tag;
            pendingCard = intent.getBooleanExtra("card", false);
            intent.removeExtra("tag");
            intent.removeExtra("card");
            String url = bridge.getWebView().getUrl();
            if (url != null && machine() != null && url.startsWith(machine())) onMachinePage(url);
        }
    }

    /** The assistant gesture, to the dashboard once it's in (machineAssist); one from before that only opens. */
    private void assist() {
        boolean now = assistAt != 0 && System.currentTimeMillis() - assistAt < ASSIST_TTL;
        assistAt = 0;
        if (now) bridge.getWebView().evaluateJavascript("window.machineAssist&&void machineAssist(" + assistHere + ")", null);
    }

    /** The saved Machine's dashboard, already open, at a checked #part (connectedPart, AppLink.place). */
    private void showPart(String part) {
        bridge.getWebView().evaluateJavascript("location.hash=" + JSONObject.quote(part) + ";", null);
    }

    /**
     * A hosted Machine's dashboard link (a to-do's "Open in The Machine" in a task app), verified for this app: the
     * saved Machine's own to-do opens here (on its page already: only its #place; else once its page is in), its bare
     * front page just opens the app. Anything else (another Machine's, another page or #part, no Machine saved yet):
     * the browser, at that same address.
     */
    private void linked(Uri link) {
        String place = AppLink.place(link.toString(), machine());
        if (place == null) {
            openBrowser(link);
            return;
        }
        if (!place.isEmpty()) open(place); // "": the app opens as it does anyway
    }

    /** The saved Machine at a to-do: on its page already only its #place, else once its page is in. */
    private void open(String place) {
        String now = bridge.getWebView().getUrl(), saved = machine();
        if (now != null && now.startsWith(saved) && !now.contains("/_machine/")) {
            showPart(place);
        } else {
            pendingPlace = place; // onMachinePage, once the start page opened the Machine
        }
    }

    /**
     * In the phone's browser, never back in this app: a plain https view, pinned to the browser that opens an https
     * link no app claims (AppLink.browser; the browsers are visible through the manifest's queries).
     */
    private void openBrowser(Uri link) {
        PackageManager pm = getContext().getPackageManager();
        Intent any = new Intent(Intent.ACTION_VIEW, Uri.parse("https://example.com/")).addCategory(Intent.CATEGORY_BROWSABLE);
        ResolveInfo preferred = pm.resolveActivity(any, PackageManager.MATCH_DEFAULT_ONLY);
        List<String> browsers = new ArrayList<>();
        for (ResolveInfo r : pm.queryIntentActivities(any, 0)) browsers.add(r.activityInfo.packageName);
        String browser = AppLink.browser(preferred == null ? null : preferred.activityInfo.packageName, browsers, getContext().getPackageName());
        if (browser == null) return; // no browser on the phone
        Intent view = new Intent(Intent.ACTION_VIEW, link).addCategory(Intent.CATEGORY_BROWSABLE).setPackage(browser);
        try {
            getContext().startActivity(view.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK));
        } catch (Exception e) {
            // that browser went away meanwhile
        }
    }

    private void signedIn(String u) {
        String verifier = prefs().getString("verifier", null);
        long at = prefs().getLong("verifierAt", 0);
        prefs().edit().remove("verifier").remove("verifierAt").apply();
        Uri target = u == null ? null : Uri.parse(u);
        if (
            verifier == null || System.currentTimeMillis() - at > SIGNIN_TTL || target == null ||
            !"https".equals(target.getScheme()) || target.getPort() != -1 || target.getUserInfo() != null ||
            !hostedHost(target.getHost()) || !"/_machine/auth".equals(target.getPath()) ||
            target.getQueryParameter("t") == null || !TOKEN.matcher(target.getQueryParameter("t")).matches()
        ) {
            prefs().edit().putBoolean("signinStopped", true).apply();
            bridge.getWebView().loadUrl(bridge.getLocalUrl() + "/index.html");
            return;
        }
        saveMachine("https://" + target.getHost() + "/", false);
        ensureFiles();
        Uri auth = target.buildUpon().appendQueryParameter("v", verifier).build();
        bridge.getWebView().loadUrl(auth.toString());
    }

    /**
     * A self-hosted Machine on The Machine Network: the account knows its address (its Tailscale one, else the
     * dashboard's own https address it reported; its owner's only) and the sign-in hands it back. No token: the Machine's own Tailscale sign-in applies, as in its browser.
     */
    private void signedInOwn(String m) {
        boolean pending = prefs().getString("verifier", null) != null &&
            System.currentTimeMillis() - prefs().getLong("verifierAt", 0) <= SIGNIN_TTL;
        prefs().edit().remove("verifier").remove("verifierAt").apply();
        String url = normalMachine(m);
        if (!pending || url == null || !ownHost(Uri.parse(url).getHost())) { // only right after a sign-in it started
            prefs().edit().putBoolean("signinStopped", true).apply();
            bridge.getWebView().loadUrl(bridge.getLocalUrl() + "/index.html");
            return;
        }
        saveMachine(url, false);
        ensureFiles();
        bridge.getWebView().loadUrl(url);
    }

    private JSONObject readShare(Intent intent) {
        JSONObject share = new JSONObject();
        try {
            StringBuilder text = new StringBuilder();
            String subject = String.valueOf(intent.getType()).startsWith("image/") ? null : intent.getStringExtra(Intent.EXTRA_SUBJECT);  // a picture's is the phone's name for it
            CharSequence body = intent.getCharSequenceExtra(Intent.EXTRA_TEXT);
            if (subject != null && !subject.isEmpty()) text.append(subject);
            if (body != null && body.length() > 0 && (subject == null || !body.toString().contains(subject))) {
                if (text.length() > 0) text.append("\n");
                text.append(body);
            }
            share.put("text", text.length() > 20000 ? text.substring(0, 20000) : text.toString());
            List<Uri> uris = new ArrayList<>();
            if (Intent.ACTION_VIEW.equals(intent.getAction())) {
                uris.add(intent.getData());
            } else if (Intent.ACTION_SEND_MULTIPLE.equals(intent.getAction())) {
                ArrayList<Uri> list = Build.VERSION.SDK_INT >= 33
                    ? intent.getParcelableArrayListExtra(Intent.EXTRA_STREAM, Uri.class)
                    : intent.getParcelableArrayListExtra(Intent.EXTRA_STREAM);
                if (list != null) uris.addAll(list);
            } else {
                Uri one = Build.VERSION.SDK_INT >= 33
                    ? intent.getParcelableExtra(Intent.EXTRA_STREAM, Uri.class)
                    : intent.getParcelableExtra(Intent.EXTRA_STREAM);
                if (one != null) uris.add(one);
            }
            JSONArray files = new JSONArray();
            long total = 0;
            ContentResolver resolver = getContext().getContentResolver();
            for (Uri uri : uris) {
                if (files.length() >= SHARE_FILES || !"content".equals(uri.getScheme())) continue;
                byte[] bytes = read(resolver, uri, SHARE_BYTES - total);
                if (bytes == null) continue;
                total += bytes.length;
                String type = resolver.getType(uri) != null ? resolver.getType(uri)
                    : intent.getType() != null && !intent.getType().endsWith("/*") ? intent.getType() : "application/octet-stream";
                JSONObject file = new JSONObject();
                file.put("name", ShareName.of(displayName(resolver, uri), type));
                file.put("type", type);
                file.put("data", Base64.encodeToString(bytes, Base64.NO_WRAP));
                files.put(file);
            }
            share.put("files", files);
        } catch (JSONException e) {
            return null;
        }
        return share;
    }

    private static byte[] read(ContentResolver resolver, Uri uri, long limit) {
        try (InputStream in = resolver.openInputStream(uri)) {
            if (in == null) return null;
            return read(in, limit);
        } catch (IOException | SecurityException e) {
            return null;
        }
    }

    /** At most limit bytes of a stream, else null (too big). */
    private static byte[] read(InputStream in, long limit) {
        try (InputStream stream = in) {
            ByteArrayOutputStream out = new ByteArrayOutputStream();
            byte[] buf = new byte[16384];
            int n;
            while ((n = in.read(buf)) > 0) {
                if (out.size() + n > limit) return null; // too big for the app to hand over: left out
                out.write(buf, 0, n);
            }
            return out.toByteArray();
        } catch (IOException | SecurityException e) {
            return null;
        }
    }

    private static String displayName(ContentResolver resolver, Uri uri) {
        try (Cursor c = resolver.query(uri, new String[] { OpenableColumns.DISPLAY_NAME }, null, null, null)) {
            if (c != null && c.moveToFirst()) {
                String name = c.getString(0);
                if (name != null) return name.replaceAll("[/\\\\]", "_");
            }
        } catch (Exception e) {
            // fall through
        }
        return "file";
    }

    // -- in the Machine's page: www/inject.js

    private void onMachinePage(String url) {
        String saved = machine();
        if (url == null || saved == null) return;
        String host = Uri.parse(url).getHost();
        if (hostedHost(Uri.parse(saved).getHost()) && hostedHost(host) && !host.equals(Uri.parse(saved).getHost())) {
            saved = "https://" + host + "/"; // the hosted Machine moved to its owner's name: follow it
            String before = machine();
            prefs().edit().putString("machine", saved).apply();
            // perhaps the same Machine, perhaps not: the owner's yes follows, uploads wait until the phone is paired
            // again there (Pairing.moved)
            PhoneUpload.moved(getContext(), before, saved);
            ensureFiles();
        }
        if (!url.startsWith(saved) || url.contains("/_machine/")) return;
        if (pendingPlace != null) { // a link's to-do (linked), now that its page is in
            showPart(pendingPlace);
            pendingPlace = null;
        }
        PhoneUpload.opened(getContext()); // signed in on the dashboard: uploads held for a sign-in go now
        WearSync.onOpened(getContext());
        try {
            JSONObject payload = new JSONObject();
            payload.put("base", saved);
            JSONObject device = new JSONObject(); // for a push token, now (push) or later (machinePhone.pushOn)
            device.put("platform", "fcm");
            device.put("label", Build.MODEL == null ? "Android" : Build.MODEL);
            device.put("fetch", true); // the app shows the notification itself, with the line it asks the Machine for
            payload.put("device", device);
            String token = prefs().getString("pushToken", null);
            if (token != null) { // inject.js hands it to the Machine once a week at most
                JSONObject push = new JSONObject(device.toString());
                push.put("token", token);
                payload.put("push", push);
            }
            if (pendingTag != null) {
                payload.put("tag", pendingTag);
                if (pendingCard) payload.put("card", true);
                pendingTag = null;
                pendingCard = false;
            }
            bridge.getWebView().evaluateJavascript("(" + inject() + ")(" + payload + ")", null);
            assist(); // after inject.js, which lets the page ask for the microphone
            handing = false; // a question to the page before this one may never be answered
            handShares(SHARE_TRIES);
        } catch (JSONException e) {
            // nothing to hand over
        }
    }

    /**
     * What was shared to the app, one after another, to the dashboard once it can take it (TAKES_SHARE). Until then it
     * stays here: the Machine may be starting, or the owner still signing in, and the next page that loads asks again.
     */
    private void handShares(int tries) {
        String saved = machine(), url = bridge.getWebView().getUrl();
        if (handing || shares.isEmpty() || saved == null || url == null || !url.startsWith(saved) || url.contains("/_machine/")) return;
        handing = true;
        bridge.getWebView().evaluateJavascript(TAKES_SHARE, takes -> {
            handing = false;
            if ("true".equals(takes) && !shares.isEmpty()) {
                try {
                    JSONObject payload = new JSONObject().put("base", saved).put("share", shares.peek());
                    shares.remove();
                    bridge.getWebView().evaluateJavascript("(" + inject() + ")(" + payload + ")", null);
                } catch (JSONException e) {
                    shares.remove(); // can't be written down: never tried again and again
                }
                handShares(tries);
            } else if (tries > 0) {
                handing = true;
                bridge.getWebView().postDelayed(() -> {
                    handing = false;
                    handShares(tries - 1);
                }, 500);
            }
        });
    }

    /** Whether nothing the app was opened with still waits for the dashboard (MainActivity.onSaveInstanceState). */
    boolean settled() {
        return shares.isEmpty() && sharesReading == 0 && pendingTag == null && pendingPlace == null && assistAt == 0;
    }

    private String inject() {
        if (injectSource == null) {
            try (InputStream in = getContext().getAssets().open("public/inject.js")) {
                ByteArrayOutputStream out = new ByteArrayOutputStream();
                byte[] buf = new byte[8192];
                int n;
                while ((n = in.read(buf)) > 0) out.write(buf, 0, n);
                injectSource = out.toString("UTF-8");
            } catch (IOException e) {
                injectSource = "(async()=>({}))";
            }
        }
        return injectSource;
    }
}
