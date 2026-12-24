package computer.themachine.app;

import android.app.Notification;
import android.app.PendingIntent;
import android.app.RemoteInput;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.os.Bundle;
import android.provider.Settings;
import android.service.notification.NotificationListenerService;
import android.service.notification.StatusBarNotification;
import androidx.core.app.NotificationCompat;
import androidx.core.app.Person;
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.TimeUnit;

/**
 * Android's notification access for The Machine (mobile/README.md, Notifications): each notification the phone
 * shows, and each one it takes away, goes in the queue for the owner's Machine (PhoneQueue, PhoneUpload). Only once the
 * owner said yes on the app's own screen and the phone has its token from the signed-in app (www/inject.js), and never
 * the app's own, ongoing or system ones (PhoneNotes.skip). Each callback only hands the line to PhoneQueue's own
 * thread: no file is read or written on Android's main thread (PhoneLink is kept in memory once read). Nothing is
 * logged.
 *
 * Once the owner also said yes to chats (PhoneUpload.chatsOn), a Messenger or Instagram notification goes with its whole
 * message list, and a reply they approved on the Machine goes out through the notification's own reply action (reply).
 */
public class NotificationReader extends NotificationListenerService {

    /** Whether the owner allowed notification access for this app in Android's settings. */
    static boolean allowed(Context c) {
        String on = Settings.Secure.getString(c.getContentResolver(), "enabled_notification_listeners");
        ComponentName me = new ComponentName(c, NotificationReader.class);
        if (on == null) return false;
        for (String name : on.split(":")) {
            if (me.equals(ComponentName.unflattenFromString(name))) return true;
        }
        return false;
    }

    /** Android sometimes lets go of a listener (an update, memory, a battery saver): ask it to take this one again. */
    static void reattach(Context c) {
        if (!allowed(c)) return;
        try {
            requestRebind(new ComponentName(c, NotificationReader.class));
        } catch (RuntimeException e) {
            // already attached
        }
    }

    /** The attached listener: only it can see the notifications that show now. */
    private static volatile NotificationReader attached;

    @Override
    public void onListenerConnected() {
        attached = this;
        if (!PhoneUpload.notesOn(this)) return;
        PhoneUpload.heartbeat(this);
        PhoneUpload.soon(this);
    }

    @Override
    public void onListenerDisconnected() {
        attached = null;
        reattach(this);
    }

    @Override
    public void onNotificationPosted(StatusBarNotification sbn) {
        note(sbn, false);
    }

    @Override
    public void onNotificationRemoved(StatusBarNotification sbn) {
        note(sbn, true);
    }

    private void note(StatusBarNotification sbn, boolean removed) {
        // the pairing this notification is for, taken now: it is queued only while that one is still the pairing
        String pairing = sbn == null ? null : PhoneUpload.notesPairing(this);
        if (pairing == null) return;
        Notification n = sbn.getNotification();
        if (n == null) return;
        Bundle extras = n.extras;
        String title = text(extras, Notification.EXTRA_TITLE);
        String body = PhoneNotes.body(text(extras, Notification.EXTRA_BIG_TEXT), lines(extras), text(extras, Notification.EXTRA_TEXT));
        boolean ongoing = sbn.isOngoing() || !sbn.isClearable() || (n.flags & Notification.FLAG_FOREGROUND_SERVICE) != 0;
        boolean summary = (n.flags & Notification.FLAG_GROUP_SUMMARY) != 0;
        if (PhoneNotes.skip(sbn.getPackageName(), getPackageName(), ongoing, summary, n.category, title, body, removed)) return;
        Context app = getApplicationContext();
        String sub = text(extras, Notification.EXTRA_SUB_TEXT);
        String item = PhoneNotes.item(sbn.getKey(), sbn.getPackageName(), sbn.getPostTime(), removed, title, body, sub, n.category);
        if (!removed && PhoneChats.app(sbn.getPackageName()) && PhoneUpload.chatsSent(this)) item = withChat(item, n);
        PhoneQueue.add(app, pairing, item,
            () -> PhoneUpload.soon(app));
    }

    /** The notification's line with its chat's messages, oldest first; as it was when it is no chat. */
    private static String withChat(String item, Notification n) {
        NotificationCompat.MessagingStyle style = style(n);
        if (style == null) return item;
        return PhoneChats.with(item, conversation(n), chatName(n, style), style.isGroupConversation(), replyAction(n) != null, messages(style));
    }

    private static List<PhoneChats.Message> messages(NotificationCompat.MessagingStyle style) {
        List<PhoneChats.Message> out = new ArrayList<>();
        for (NotificationCompat.MessagingStyle.Message m : style.getHistoricMessages()) out.add(message(m, style.getUser()));
        for (NotificationCompat.MessagingStyle.Message m : style.getMessages()) out.add(message(m, style.getUser()));
        return out;
    }

    private static NotificationCompat.MessagingStyle style(Notification n) {
        try {
            return NotificationCompat.MessagingStyle.extractMessagingStyleFromNotification(n);
        } catch (RuntimeException e) {
            return null; // an app's own odd bundle: the plain notification goes
        }
    }

    private static PhoneChats.Message message(NotificationCompat.MessagingStyle.Message m, Person me) {
        Person who = m.getPerson();
        boolean mine = who == null || (me != null && me.getKey() != null && me.getKey().equals(who.getKey()));
        return new PhoneChats.Message(m.getText() == null ? "" : m.getText().toString(), m.getTimestamp(),
            mine || who.getName() == null ? "" : who.getName().toString(), mine ? null : who.getKey() != null ? who.getKey() : who.getUri(), mine);
    }

    private static String conversation(Notification n) {
        return android.os.Build.VERSION.SDK_INT < android.os.Build.VERSION_CODES.O ? null : n.getShortcutId();
    }

    private static String chatName(Notification n, NotificationCompat.MessagingStyle style) {
        CharSequence name = style.getConversationTitle();
        return PhoneNotes.blank(name == null ? null : name.toString()) ? text(n.extras, Notification.EXTRA_TITLE) : name.toString();
    }

    /** The notification's own reply: an action that takes typed words. */
    private static Notification.Action replyAction(Notification n) {
        if (n.actions != null) for (Notification.Action a : n.actions) if (a.actionIntent != null && input(a) != null) return a;
        return null;
    }

    private static RemoteInput input(Notification.Action a) {
        if (a.getRemoteInputs() != null) for (RemoteInput i : a.getRemoteInputs()) if (i.getAllowFreeFormInput()) return i;
        return null;
    }

    /**
     * A reply the owner approved on their Machine, through the live notification of exactly that chat (PhoneChats.chatId).
     * at, sender: the message it answers, which the notification must still hold (PhoneChats.holds). ACCEPTED only once
     * Android delivered it to the chat app. Never on the main thread: it waits for that answer.
     */
    static PhoneChats.Outcome reply(Context c, String chat, String body, long at, String sender) {
        NotificationReader reader = attached;
        String device = PhoneUpload.device(c);
        if (reader == null || device == null) return PhoneChats.Outcome.AWAY; // nothing is known of what shows now
        StatusBarNotification[] shown;
        try {
            shown = reader.getActiveNotifications();
        } catch (RuntimeException e) {
            return PhoneChats.Outcome.AWAY;
        }
        boolean there = false;
        for (StatusBarNotification sbn : shown == null ? new StatusBarNotification[0] : shown) {
            Notification n = sbn.getNotification();
            if (n == null || !PhoneChats.app(sbn.getPackageName()) || (n.flags & Notification.FLAG_GROUP_SUMMARY) != 0) continue;
            NotificationCompat.MessagingStyle style = style(n);
            if (style == null || !chat.equals(PhoneChats.chatId(sbn.getPackageName(), device, sbn.getKey(), conversation(n), chatName(n, style)))) continue;
            if (!PhoneChats.holds(conversation(n), style.isGroupConversation(), sbn.getPackageName(), messages(style), at, sender)) continue;
            there = true;
            Notification.Action action = replyAction(n);
            if (action != null) return fire(c, action, body);
        }
        return PhoneChats.outcome(there, false, false, false);
    }

    private static PhoneChats.Outcome fire(Context c, Notification.Action action, String body) {
        Bundle words = new Bundle();
        words.putCharSequence(input(action).getResultKey(), body);
        Intent fill = new Intent();
        RemoteInput.addResultsToIntent(action.getRemoteInputs(), fill, words);
        CountDownLatch delivered = new CountDownLatch(1);
        try {
            action.actionIntent.send(c, 0, fill, (intent, sent, code, data, extras) -> delivered.countDown(), null);
        } catch (PendingIntent.CanceledException | RuntimeException e) { // thrown before anything went
            return PhoneChats.outcome(true, true, true, false);
        }
        boolean came = false;
        try {
            came = delivered.await(10, TimeUnit.SECONDS);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
        return PhoneChats.outcome(true, true, false, came);
    }

    private static String text(Bundle extras, String key) {
        if (extras == null) return "";
        CharSequence value = extras.getCharSequence(key);
        return value == null ? "" : value.toString();
    }

    /** An inbox-style notification's lines (EXTRA_TEXT_LINES), one per message. */
    private static List<String> lines(Bundle extras) {
        List<String> out = new ArrayList<>();
        CharSequence[] lines = extras == null ? null : extras.getCharSequenceArray(Notification.EXTRA_TEXT_LINES);
        if (lines != null) for (CharSequence line : lines) if (line != null) out.add(line.toString());
        return out;
    }
}
