package computer.themachine.app;

import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.util.List;

/**
 * Chats from a chat app's notifications (mobile/README.md, Chats from notifications): the whole message list Android's
 * MessagingStyle carries, as the upload has it, and what became of a reply through the notification's own reply action.
 * Plain Java, no Android classes, so the unit tests run it as it is.
 */
final class PhoneChats {

    private PhoneChats() {}

    /** The apps whose notifications come as chats: Messenger and Instagram. */
    static final String[] APPS = {"com.facebook.orca", "com.instagram.android"};
    /** Android keeps at most 25 messages in a notification, and as many earlier ones for context. */
    static final int MESSAGES_MAX = 50, ID_MAX = 512, NAME_MAX = 200, TEXT_MAX = 2000;
    /** All of one chat's words: a notification stays well under a batch (PhoneNotes.BATCH_BYTES), the newest kept. */
    static final int CHARS_MAX = 20_000;

    static boolean app(String pkg) {
        for (String a : APPS) if (a.equals(pkg)) return true;
        return false;
    }

    /**
     * The chat's id, as the Machine works it out (phone_threads.chat_id): from the app's own conversation id, else from
     * this phone, the notification's key and the chat's name. A reply finds its chat's notification by it, so it never
     * goes into another chat, also in an app that uses one notification for several.
     */
    static String chatId(String pkg, String device, String key, String id, String name) {
        String of = PhoneNotes.blank(id) ? device + '\n' + PhoneNotes.cut(key, PhoneNotes.KEY_MAX) + '\n' + PhoneNotes.cut(name, NAME_MAX)
            : pkg + '\n' + PhoneNotes.cut(id, ID_MAX);
        return "pn:" + hash(of);
    }

    /** A sender's id as the Machine keeps it (phone_threads.parse, sender_key): "" when the app gives none. */
    static String sender(String pkg, String key) {
        return PhoneNotes.blank(key) ? "" : hash(pkg + '\n' + PhoneNotes.cut(key, ID_MAX));
    }

    private static String hash(String of) {
        try {
            byte[] hash = MessageDigest.getInstance("SHA-256").digest(of.getBytes(StandardCharsets.UTF_8));
            StringBuilder out = new StringBuilder();
            for (int i = 0; i < 16; i++) out.append(String.format("%02x", hash[i] & 0xff));
            return out.toString();
        } catch (NoSuchAlgorithmException e) {
            throw new IllegalStateException(e); // every Android has it
        }
    }

    /**
     * Whether a notification that has the chat's id is still the chat a reply was written in. With the app's own
     * conversation id it is. Without one, someone else by the same name can have taken the notification over: it must
     * still hold the message the reply answers (at, and sender when the app says who), or, in a chat of two, a message
     * by that same sender.
     */
    static boolean holds(String conversation, boolean group, String pkg, List<Message> messages, long at, String sender) {
        if (!PhoneNotes.blank(conversation)) return true;
        for (Message m : messages) {
            if (m.mine) continue;
            String who = sender(pkg, m.senderKey);
            boolean known = !PhoneNotes.blank(sender) && !who.isEmpty();
            if (known && !who.equals(sender)) continue;
            if (at > 0 && m.at == at || known && !group) return true;
        }
        return false;
    }

    /** A queued line without its chat's messages (with), as the plain notification it also is. */
    static String without(String line) {
        int chat = line.indexOf(",\"chat\":{"); // never inside a value: quotes there are escaped
        return chat < 0 ? line : line.substring(0, chat) + '}';
    }

    /** An upload's body that also says whether replies may go out through this phone, and what came of the last ones. */
    static String said(String body, boolean on, List<String> replied) {
        StringBuilder out = new StringBuilder(body.substring(0, body.length() - 1));
        out.append(",\"replies\":\"").append(on ? "on" : "off").append('"');
        if (!replied.isEmpty()) out.append(",\"replied\":[").append(String.join(",", replied)).append(']');
        return out.append('}').toString();
    }

    /** One reply's outcome, as said() sends it. */
    static String outcomeOf(String id, Outcome outcome) {
        return "{\"id\":" + PhoneNotes.quote(id) + ",\"outcome\":\"" + outcome.name().toLowerCase(java.util.Locale.ROOT) + "\"}";
    }

    /** One message of the list. mine: the owner's own (Android gives it no sender). */
    static final class Message {
        final String text, sender, senderKey;
        final long at;
        final boolean mine;

        Message(String text, long at, String sender, String senderKey, boolean mine) {
            this.text = text;
            this.at = at;
            this.sender = sender;
            this.senderKey = senderKey;
            this.mine = mine;
        }
    }

    /**
     * A notification's line (PhoneNotes.item) with its chat: "chat": {id, name, group, can_reply, messages}, oldest
     * message first. id is the app's own conversation id (Android's shortcut id), left out when it sets none. The line
     * as it was when there is no message with words.
     */
    static String with(String item, String id, String name, boolean group, boolean canReply, List<Message> messages) {
        int first = messages.size(), kept = 0, chars = 0;
        while (first > 0 && kept < MESSAGES_MAX) {
            Message m = messages.get(first - 1);
            int size = PhoneNotes.blank(m.text) ? 0 : Math.min(m.text.length(), TEXT_MAX);
            if (kept > 0 && chars + size > CHARS_MAX) break;
            chars += size;
            if (size > 0) kept++;
            first--;
        }
        if (kept == 0) return item;
        StringBuilder out = new StringBuilder(item.length() + chars + 256);
        out.append(item, 0, item.length() - 1).append(",\"chat\":{");
        if (!PhoneNotes.blank(id)) out.append("\"id\":").append(PhoneNotes.quote(PhoneNotes.cut(id, ID_MAX))).append(',');
        out.append("\"name\":").append(PhoneNotes.quote(PhoneNotes.cut(name, NAME_MAX)))
            .append(",\"group\":").append(group)
            .append(",\"can_reply\":").append(canReply)
            .append(",\"messages\":[");
        boolean comma = false;
        for (Message m : messages.subList(first, messages.size())) {
            if (PhoneNotes.blank(m.text)) continue;
            if (comma) out.append(',');
            comma = true;
            out.append("{\"at_ms\":").append(m.at)
                .append(",\"text\":").append(PhoneNotes.quote(PhoneNotes.cut(m.text, TEXT_MAX)))
                .append(",\"mine\":").append(m.mine);
            if (!m.mine) {
                out.append(",\"sender\":").append(PhoneNotes.quote(PhoneNotes.cut(m.sender, NAME_MAX)));
                if (!PhoneNotes.blank(m.senderKey)) {
                    out.append(",\"sender_key\":").append(PhoneNotes.quote(PhoneNotes.cut(m.senderKey, ID_MAX)));
                }
            }
            out.append('}');
        }
        return out.append("]}}").toString();
    }

    /**
     * What became of a reply. ACCEPTED only once Android delivered it to the chat app's reply action. GONE (the
     * notification is no longer there), NO_REPLY (it has no reply action) and REFUSED (the app took its action back)
     * all mean nothing went out, as do OFF (the owner turned it off) and AWAY (Android let go of the listener). UNKNOWN: handed over, but no answer came back; never sent again by itself.
     */
    enum Outcome { ACCEPTED, GONE, NO_REPLY, REFUSED, OFF, AWAY, UNKNOWN }

    static Outcome outcome(boolean there, boolean replyAction, boolean canceled, boolean delivered) {
        if (!there) return Outcome.GONE;
        if (!replyAction) return Outcome.NO_REPLY;
        if (canceled) return Outcome.REFUSED;
        return delivered ? Outcome.ACCEPTED : Outcome.UNKNOWN;
    }
}
